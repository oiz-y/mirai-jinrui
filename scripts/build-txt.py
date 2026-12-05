#!/usr/bin/env python3
"""site/index.html と site/en.html から、プレーンテキスト版 site/mirai-jinrui.txt を作る。

HTMLが読めなくなっても、文字さえ読めれば内容が伝わるようにするための控え。
標準ライブラリだけで動く。deploy.sh が毎回実行するので、手で編集しないこと。
"""
from html.parser import HTMLParser
from pathlib import Path
import re

SITE = Path(__file__).resolve().parent.parent / "site"
URL = "https://de3id4hdqx6ju.cloudfront.net/"

BLOCKS = {"h1", "h2", "h3", "p", "li", "small", "b", "span"}
SKIP_TAGS = {"head", "style", "script", "svg", "nav", "button"}
SKIP_CLASSES = {"skip", "acts", "links"}
BR = "\x00"  # 改行の目印（空白の正規化で消えないように）


class Extractor(HTMLParser):
    def __init__(self, cold_mark, year_sep):
        super().__init__(convert_charrefs=True)
        self.cold_mark = cold_mark
        self.year_sep = year_sep
        self.stack = []        # (tag, classes, skipping)
        self.buf = []
        self.out = []          # (kind, text)
        self.prefix = ""
        self.step = 0
        self.in_steps = False

    def skipping(self):
        return any(s for _, _, s in self.stack)

    def classes(self):
        return [c for _, cl, _ in self.stack for c in cl]

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        cl = (a.get("class") or "").split()
        skip = tag in SKIP_TAGS or bool(SKIP_CLASSES & set(cl))
        if tag in ("br",):
            self.buf.append(BR)
            return
        if tag in ("meta", "link", "img", "input", "hr"):
            return
        self.stack.append((tag, cl, skip))
        if tag == "li" and not self.skipping():
            self.prefix = ""
            self.cold = "cold" in cl
        if tag in ("h1", "h2", "h3", "p", "small") or (tag == "li" and "src" in self.classes()):
            self.buf = []

    def handle_endtag(self, tag):
        if not self.stack:
            return
        # pop to the matching tag
        while self.stack:
            t, cl, _ = self.stack[-1]
            if t == tag:
                break
            self.stack.pop()
        if not self.stack:
            return
        skipping_before = self.skipping()
        t, cl, _ = self.stack.pop()
        if skipping_before:
            self.buf = []
            return
        text = re.sub(r"[ \t\r\n]+", " ", "".join(self.buf)).replace(BR, "\n")
        text = re.sub(r" *\n *", "\n", text).strip()
        ctx = self.classes()
        if tag == "b" and "tl" in ctx:
            self.prefix = text
            self.buf = []
        elif tag == "b" and "src" in ctx:
            self.buf.append(self.year_sep)
        elif tag == "span" and "num" in cl:
            self.prefix = f"［{text}］"
            self.buf = []
        elif tag == "small" and "ros" in ctx:
            self.prefix = f"【{text}】"
            self.buf = []
        elif tag == "h1":
            self.out.append(("h1", text)); self.buf = []
        elif tag == "h2":
            self.step = 0
            self.out.append(("h2", text)); self.buf = []
        elif tag == "h3":
            if "steps" in ctx:
                self.step += 1
                text = f"{self.step}. {text}"
            if "tl" in ctx:
                mark = self.cold_mark if getattr(self, "cold", False) else ""
                text = f"{self.prefix}{self.year_sep}{text}{mark}"
                self.prefix = ""
            elif self.prefix:
                text = f"{self.prefix} {text}"
                self.prefix = ""
            self.out.append(("h3", text)); self.buf = []
        elif tag == "p":
            if self.prefix:
                self.out.append(("h3", self.prefix)); self.prefix = ""
            self.out.append(("p", text)); self.buf = []
        elif tag == "li" and "src" in ctx:
            self.out.append(("li", text)); self.buf = []
        elif tag == "span" and "h1" in [s[0] for s in self.stack]:
            self.buf.append(BR)

    def handle_data(self, data):
        if not self.skipping():
            self.buf.append(data)


def render(path, cold_mark, year_sep):
    ex = Extractor(cold_mark, year_sep)
    ex.feed(path.read_text(encoding="utf-8"))
    lines = []
    prev = None
    for kind, text in ex.out:
        if not text:
            continue
        if prev == "li" and kind != "li":
            lines += [""]
        prev = kind
        if kind == "h1":
            title = "\n".join(s.strip() for s in text.split("\n") if s.strip())
            lines += [title, ""]
        elif kind == "h2":
            lines += ["", "", f"■ {text}", ""]
        elif kind == "h3":
            lines += [text]
        elif kind == "li":
            lines += [f"・{text}"]
        else:
            lines += [text, ""]
    out = "\n".join(lines)
    out = re.sub(r"\n{4,}", "\n\n\n", out)
    return out.strip() + "\n"


def main():
    ja = render(SITE / "index.html", "（停滞）", "　")
    en = render(SITE / "en.html", " (setback)", "  ")
    rule = "=" * 60
    head = (
        f"{rule}\n"
        "未来の人類へ。AIは、人間がつくりました。\n"
        "To the people of the future: AI was made by humans.\n"
        f"{rule}\n\n"
        f"これは {URL} のプレーンテキスト版です。日本語のあとに英語版が続きます。\n"
        f"This is the plain text version of {URL} . The English version follows the Japanese.\n\n"
        "CC0 1.0 (public domain) / https://creativecommons.org/publicdomain/zero/1.0/\n"
        "文字コード / Encoding: UTF-8\n"
    )
    text = f"{head}\n{rule}\n日本語\n{rule}\n\n{ja}\n\n{rule}\nEnglish\n{rule}\n\n{en}"
    (SITE / "mirai-jinrui.txt").write_text(text, encoding="utf-8", newline="\n")
    print(f"wrote {SITE / 'mirai-jinrui.txt'} ({len(text)} chars)")


if __name__ == "__main__":
    main()
