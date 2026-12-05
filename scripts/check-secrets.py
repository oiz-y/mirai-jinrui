#!/usr/bin/env python3
"""プッシュの前に、送るコミットに機密情報が入っていないかを調べる。見つかったらプッシュを止める。

git の pre-push フックから呼ぶ（入れ方は scripts/install-hooks.sh）。
  標準入力: git が渡す "<local ref> <local sha> <remote ref> <remote sha>" の行
  終了コード: 0 なら送ってよい、1 なら止める

調べること
  1. コミットの作者・記録者のメールアドレスが noreply か
  2. 送るコミットに含まれる全ファイルの文字（鍵、トークン、個人のパス、メール、12桁のID）
  3. PDF の情報欄と圧縮された中身、PNG の文字の情報
  4. 個人ごとの語（名前、アカウントIDなど）。.git/info/secret-patterns に1行1つの正規表現で書く。
     このファイルは git が送らないので、ここに書いた語は公開されない。

標準ライブラリだけで動く。誤検出で止まったときは、パターンを直す。--no-verify で迂回しないこと。
"""
import re
import struct
import subprocess
import sys
import zlib
from pathlib import Path

ZERO = "0" * 40

# 誰の環境でも機密になりうる形（[_] や [/] は、このファイル自身に一致しないための書き方）
GENERIC = {
    "AWSアクセスキー": r"\b(?:AKIA|ASIA)[0-9A-Z]{16}\b",
    "AWSシークレット": r"(?i)aws[_]secret[_]access[_]key|secret[_]access[_]key\s*[=:]",
    "GitHubトークン": r"\bgh[pousr]_[A-Za-z0-9]{30,}\b|\bgithub_pat_[A-Za-z0-9_]{30,}",
    "Anthropicの鍵": r"\bsk-ant-[A-Za-z0-9_-]{20,}",
    "APIの鍵": r"\bsk-[A-Za-z0-9]{32,}\b",
    "Slackトークン": r"\bxox[abpr]-[A-Za-z0-9-]{10,}",
    "秘密鍵": r"-----BEGIN [A-Z ]*PRIVATE KEY-----",
    "パスワードの代入": r"(?i)\b(?:password|passwd|pwd)\s*[=:]\s*['\"][^'\"]{4,}",
    "手元のパス": r"[/]home[/][a-z_][a-z0-9_-]*[/]|[/]Users[/][A-Za-z][^/\s<>]*[/]|[/]mnt[/]c[/]Users[/][^<\s\[]|C:\\Users\\[^<\s\[]|[/]tmp[/]claude",
    "12桁の数字（AWSアカウントIDの形）": r"(?<![0-9A-Za-z_])[0-9]{12}(?![0-9A-Za-z_])",
    "AWSのARN（アカウントID入り）": r"arn:aws:[a-z0-9-]+:[a-z0-9-]*:[0-9]{12}:",
}
# メールアドレスは、公開してよいものだけ許す
EMAIL = r"[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}"
EMAIL_OK = re.compile(r"(?i)^[^@]+@(?:users\.noreply\.github\.com|anthropic\.com|example\.(?:com|org|net))$")
COMMIT_EMAIL_OK = re.compile(r"(?i)^[0-9]+\+[A-Za-z0-9-]+@users\.noreply\.github\.com$|^noreply@anthropic\.com$")


def git(*args, binary=False):
    out = subprocess.run(["git", *args], check=True, capture_output=True).stdout
    return out if binary else out.decode("utf-8", "replace")


def load_patterns():
    pats = {k: re.compile(v) for k, v in GENERIC.items()}
    local = Path(git("rev-parse", "--git-common-dir").strip()) / "info" / "secret-patterns"
    if local.exists():
        for i, line in enumerate(local.read_text(encoding="utf-8").splitlines(), 1):
            line = line.strip()
            if line and not line.startswith("#"):
                # 個人の語そのものは表示しない（端末の画面やログにも残さない）
                pats[f"個人の語（secret-patterns の{i}行目）"] = re.compile(line, re.I)
    else:
        print(f"check-secrets: 注意: {local} がありません。個人の語は調べていません。", file=sys.stderr)
    return pats


def commits_to_push(lines):
    commits = []
    for line in lines:
        parts = line.split()
        if len(parts) != 4:
            continue
        _, local_sha, _, remote_sha = parts
        if local_sha == ZERO:  # 削除のプッシュ
            continue
        rng = [local_sha, "--not", "--remotes"] if remote_sha == ZERO else [f"{remote_sha}..{local_sha}"]
        try:
            commits += git("rev-list", *rng).split()
        except subprocess.CalledProcessError:  # 手元にない remote_sha など
            commits += git("rev-list", local_sha, "--not", "--remotes").split()
    return list(dict.fromkeys(commits))


def texts_of_binary(name, data):
    """PDF と PNG から、人が読める文字の部分を取り出す。"""
    out = [data]
    if name.endswith(".pdf"):
        for m in re.finditer(rb"stream\r?\n(.*?)endstream", data, re.S):
            try:
                out.append(zlib.decompress(m.group(1)))
            except zlib.error:
                pass
    elif name.endswith(".png") and data[:8] == b"\x89PNG\r\n\x1a\n":
        i = 8
        while i + 8 <= len(data):
            n, t = struct.unpack(">I4s", data[i:i + 8])
            body = data[i + 8:i + 8 + n]
            if t in (b"tEXt", b"iTXt", b"eXIf"):
                out.append(body)
            elif t == b"zTXt":
                try:
                    out.append(zlib.decompress(body.split(b"\0", 1)[1][1:]))
                except (zlib.error, IndexError):
                    pass
            i += 12 + n
    return [b.decode("latin-1") if name.endswith((".pdf", ".png")) else b.decode("utf-8", "replace") for b in out]


def main():
    commits = commits_to_push(sys.stdin.read().splitlines())
    if not commits:
        return 0
    pats = load_patterns()
    problems = []

    for c in commits:
        meta = git("show", "-s", "--format=%ae%n%ce%n%an%n%cn%n%B", c)
        ae, ce = meta.splitlines()[:2]
        for e in (ae, ce):
            if not COMMIT_EMAIL_OK.match(e):
                problems.append(f"{c[:7]} コミットのメールアドレスが noreply ではない")
        for label, p in pats.items():
            if p.search(meta):
                problems.append(f"{c[:7]} コミットの名前かメッセージ: {label}")

    seen = set()
    for c in commits:
        # そのコミットで追加・変更されたファイルだけを見る（それ以前は送信済み）
        changed = git("diff-tree", "-r", "--root", "--no-commit-id", "--diff-filter=AMRC", "-z", "--name-only", c).split("\0")
        for path in filter(None, changed):
            blob = git("rev-parse", f"{c}:{path}").strip()
            if blob in seen:
                continue
            seen.add(blob)
            data = git("cat-file", "-p", blob, binary=True)
            for text in texts_of_binary(path, data):
                for label, p in pats.items():
                    if p.search(text):
                        problems.append(f"{c[:7]} {path}: {label}")
                for m in re.finditer(EMAIL, text):
                    if not EMAIL_OK.match(m.group(0)):
                        problems.append(f"{c[:7]} {path}: メールアドレス")
                        break

    if problems:
        print("check-secrets: 機密情報の疑いがあるため、プッシュを止めました。", file=sys.stderr)
        for p in dict.fromkeys(problems):
            print(f"  - {p}", file=sys.stderr)
        print("直してからコミットし直してください（履歴に残っているなら、履歴から消す必要があります）。", file=sys.stderr)
        return 1
    print(f"check-secrets: {len(commits)} 件のコミット、{len(seen)} 個のファイルを調べました。問題なし。", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
