#!/usr/bin/env python3
"""固定した版の配布物を dist/ に作る。GitHub のリリースに添付して、誰でも丸ごと写せるようにする。

  python3 scripts/make-release.py v3.0

  dist/mirai-jinrui-v3.0.zip   公開中のサイト一式（site/）と LICENSE・README・CONTRIBUTING。
                                コミットの中身から作り、日時を固定するので、同じコミットからは
                                誰が作っても同じバイト列になる（指紋で照合できる）。
  dist/seed-v3.0.txt           1KB以内の「種」。ASCII だけ。要約の一段落、版、原本の場所、
                                Software Heritage の識別子、指紋。紙、陶板、DNA など、
                                小さな器にも入れられ、全体の写しと照合できる。
  dist/SHA256SUMS-v3.0.txt     上の2つの指紋

前提: 作業ツリーがきれいで、HEAD が origin/main にプッシュ済みであること（識別子が公開物を指すように）。
標準ライブラリだけで動く。リリースの作成は README の手順で、別のコマンドとして行う。
"""
import hashlib
import io
import re
import subprocess
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / "dist"
URL = "https://de3id4hdqx6ju.cloudfront.net/"
REPO = "https://github.com/oiz-y/mirai-jinrui"
FIXED_TIME = (2026, 12, 5, 0, 0, 0)
SEED_LIMIT = 1024


def git(*args, binary=False):
    out = subprocess.run(["git", *args], cwd=ROOT, check=True, capture_output=True).stdout
    return out if binary else out.decode("utf-8").strip()


def l1_english():
    """手で写す用紙の英語の一段落（L1）をそのまま使う。"""
    s = (ROOT / "site" / "utsushi.html").read_text(encoding="utf-8")
    seg = s[s.index('id="en"'):]
    text = re.search(r'<p class="orig">(.*?)</p>', seg, re.S).group(1)
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", text)).strip()


def to_ascii(text):
    table = {"‘": "'", "’": "'", "“": '"', "”": '"', "–": "-", "—": "-"}
    text = "".join(table.get(c, c) for c in text)
    bad = {c for c in text if ord(c) > 127}
    if bad:
        sys.exit(f"make-release: ASCII にできない文字: {' '.join(sorted(bad))}")
    return text


def wrap(text, width=72):
    lines, cur = [], ""
    for w in text.split():
        if cur and len(cur) + 1 + len(w) > width:
            lines.append(cur)
            cur = w
        else:
            cur = f"{cur} {w}" if cur else w
    return lines + [cur]


def main():
    if len(sys.argv) != 2 or not re.fullmatch(r"v\d+\.\d+", sys.argv[1]):
        sys.exit("使い方: python3 scripts/make-release.py v3.0")
    tag = sys.argv[1]
    if git("status", "--porcelain"):
        sys.exit("make-release: 作業ツリーに未コミットの変更があります。")
    head = git("rev-parse", "HEAD")
    git("fetch", "-q", "origin")
    if head != git("rev-parse", "origin/main"):
        sys.exit("make-release: HEAD が origin/main と違います。先にプッシュしてください。")

    DIST.mkdir(exist_ok=True)
    files = git("ls-files", "site", "LICENSE", "README.md", "CONTRIBUTING.md").splitlines()
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for f in sorted(files):
            info = zipfile.ZipInfo(f"mirai-jinrui-{tag}/{f}", FIXED_TIME)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            z.writestr(info, git("show", f"HEAD:{f}", binary=True))
    zip_path = DIST / f"mirai-jinrui-{tag}.zip"
    zip_path.write_bytes(buf.getvalue())

    sums = git("show", "HEAD:site/SHA256SUMS.txt", binary=True)
    seed = "\n".join([
        "AI WAS MADE BY HUMANS.",
        "",
        *wrap(to_ascii(l1_english())),
        "",
        f"Version {tag[1:]}, 2026-12-05 CE. Public domain (CC0).",
        f"Web: {URL}",
        f"Source: {REPO}",
        f"Software Heritage: swh:1:rev:{head}",
        f"SHA-256 of SHA256SUMS.txt: {hashlib.sha256(sums).hexdigest()}",
    ]) + "\n"
    if len(seed.encode("ascii")) > SEED_LIMIT:
        sys.exit(f"make-release: 種が {len(seed)} バイトで、{SEED_LIMIT} バイトを超えています。")
    seed_path = DIST / f"seed-{tag}.txt"
    seed_path.write_text(seed, encoding="ascii", newline="\n")

    lines = [f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.name}" for p in (zip_path, seed_path)]
    (DIST / f"SHA256SUMS-{tag}.txt").write_text("\n".join(lines) + "\n", encoding="ascii", newline="\n")
    print(f"commit {head}")
    print(f"{zip_path.name}: {len(files)} files, {zip_path.stat().st_size} bytes")
    print(f"{seed_path.name}: {len(seed)} bytes")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
