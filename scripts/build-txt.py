#!/usr/bin/env python3
"""HTMLからプレーンテキスト版を作る。

  site/mirai-jinrui.txt           日本語と英語の全文（UTF-8）
  site/mirai-jinrui-en-ascii.txt  英語の全文（ASCII文字だけ。最も単純な機械でも読める）
  site/SHA256SUMS.txt             site/ の全ファイルの指紋（sha256sum -c で照合できる）

HTMLが読めなくなっても、文字さえ読めれば内容が伝わるようにするための控え。
標準ライブラリだけで動く。deploy.sh が毎回実行するので、出力を手で編集しないこと。
"""
from html.parser import HTMLParser
from pathlib import Path
import re
import hashlib
import sys
import unicodedata

SITE = Path(__file__).resolve().parent.parent / "site"
URL = "https://de3id4hdqx6ju.cloudfront.net/"

SKIP_TAGS = {"head", "style", "script", "svg", "nav", "button", "footer"}
SKIP_CLASSES = {"skip", "acts", "links"}
BLOCKS = {"h1", "h2", "h3", "p", "li", "dt", "figcaption", "tr"}  # と pre（改行を保つ）
VOID = {"meta", "link", "img", "input", "hr", "br", "circle", "line", "path", "rect"}


class Extractor(HTMLParser):
    """HTMLを (種類, 文字列) の並びに変える。"""

    def __init__(self, lang, keep_langs=None):
        super().__init__(convert_charrefs=True)
        self.ja = lang == "ja"
        self.keep_langs = keep_langs  # None なら全言語。ASCII版では読める言語だけ残す
        self.stack = []      # (tag, classes, skip)
        self.blocks = []     # (kind, text)
        self.buf = []
        self.kind = None
        self.prefix = ""
        self.counters = []   # 番号付きリストの番号（年表と資料一覧は None）
        self.cap = None      # 見出しの前に付けるラベル（節番号など）を集める
        self.cap_tag = None

    def skipping(self):
        return any(s for _, _, s in self.stack)

    def inside(self, tag, cls):
        return any(t == tag and cls in c for t, c, _ in self.stack)

    def in_li(self):
        return self.kind == "li" or isinstance(self.kind, tuple)

    def flush(self):
        raw = "".join(self.buf)
        if self.kind == "pre":
            text = raw.strip("\n")
        else:
            # 全角スペース（区切りに使っている）は残し、半角の空白と改行だけをまとめる。<br> は改行にする
            text = re.sub(r"[ \t\r\n]+", " ", raw).strip(" ")
            text = re.sub(r" *\x00 *", "\n", text).strip("\n")
        if text and self.kind:
            self.blocks.append((self.kind, self.prefix + text))
            self.prefix = ""
        self.buf, self.kind = [], None

    def handle_starttag(self, tag, attrs):
        if tag in VOID:
            if tag == "br" and not self.skipping():
                self.buf.append("\x00")
            return
        a = dict(attrs)
        cl = set((a.get("class") or "").split())
        skip = tag in SKIP_TAGS or bool(SKIP_CLASSES & cl) or a.get("aria-hidden") == "true"
        if self.keep_langs is not None and a.get("lang") and a["lang"].split("-")[0] not in self.keep_langs:
            skip = True
        parent_skip = self.skipping()
        parent = self.stack[-1][0] if self.stack else None
        self.stack.append((tag, cl, skip))
        if parent_skip or skip:
            return
        if (tag == "span" and "num" in cl) or (tag == "b" and self.inside("div", "facts")) or (tag == "small" and self.inside("ul", "ros")):
            self.cap = []
            self.cap_tag = tag  # このラベルを始めた要素。中の小さな印（span）では終わらせない
            return
        if tag == "ol":
            self.counters.append(None if cl & {"tl", "src"} else 0)
        # li の中の p は、li と同じ段落として扱う
        if tag == "pre":
            self.flush()
            self.kind = "pre"
        if tag in BLOCKS and not (tag == "p" and self.in_li()):
            self.flush()
            self.kind = tag
            if tag == "li" and parent == "ol" and self.counters and self.counters[-1] is not None:
                self.counters[-1] += 1
                self.kind = ("oli", self.counters[-1])
        if (tag == "span" and "tag" in cl) or (tag == "b" and self.inside("ol", "src")):
            self.buf.append("［" if self.ja else "[")

    def handle_endtag(self, tag):
        if tag in VOID:
            return
        idx = max((i for i, (t, _, _) in enumerate(self.stack) if t == tag), default=None)
        if idx is None:
            return
        was_skipping = any(s for _, _, s in self.stack[: idx + 1])
        _, cl, _ = self.stack[idx]
        del self.stack[idx:]
        if was_skipping:
            return

        if tag == "ol" and self.counters:
            self.counters.pop()
        if self.cap is not None and tag == self.cap_tag:
            label = re.sub(r"\s+", " ", "".join(self.cap)).strip()
            self.cap = None
            if tag == "span":  # 節番号は次の見出しの前につける
                self.prefix = label + ". "
            else:
                self.prefix = f"［{label}］" if self.ja else f"[{label}] "
            return
        if (tag == "span" and "tag" in cl) or (tag == "b" and self.inside("ol", "src")):
            self.buf.append("］" if self.ja else "] ")
        elif tag == "b" and self.inside("ol", "tl"):
            self.buf.append("　" if self.ja else " ")
        elif tag == "dt":
            self.buf.append("：" if self.ja else ": ")
            return  # 説明（dd）を同じ行に続ける
        elif tag in ("th", "td"):
            self.buf.append(" | ")
        if tag == "tr":
            self.buf = [re.sub(r"[\s|]+$", "", "".join(self.buf))]
        if (tag in BLOCKS and not (tag == "p" and self.in_li())) or tag in ("dd", "pre"):
            self.flush()

    def handle_data(self, data):
        if self.skipping():
            return
        if self.cap is not None:
            self.cap.append(data)
        elif self.kind:
            self.buf.append(data)


def render(path, lang, keep_langs=None):
    ex = Extractor(lang, keep_langs)
    # 下付き（w<sub>1</sub>）はテキストでは w_1 と書く。w1 だと「w×1」とも読めるため
    ex.feed(path.read_text(encoding="utf-8").replace("<sub>", "<sub>_"))
    ex.flush()
    ja = lang == "ja"
    out, prev_list = [], False
    for kind, text in ex.blocks:
        is_list = kind in ("li", "dt", "tr") or isinstance(kind, tuple)
        if prev_list and not is_list:
            out.append("")
        if kind == "h1":
            out += [text, ""]
        elif kind == "h2":
            out += ["", "", f"■ {text}" if ja else f"## {text}", ""]
        elif kind == "h3":
            out += ["", f"◆ {text}" if ja else f"### {text}", ""]
        elif isinstance(kind, tuple):
            out.append(f"{kind[1]}. {text}")
        elif kind in ("li", "dt"):
            out.append(f"・{text}" if ja else f"- {text}")
        elif kind == "tr":
            out.append(f"    {text}")
        elif kind == "pre":
            out += ["\n".join("    " + t for t in text.split("\n")), ""]
        else:
            out += [text, ""]
        prev_list = is_list
    text = re.sub(r"\n{4,}", "\n\n\n", "\n".join(out))
    return text.strip() + "\n"


ASCII_MAP = {
    "‘": "'", "’": "'", "“": '"', "”": '"', "–": "-", "—": "-",
    "−": "-", "…": "...", "×": "x", "→": "->", "·": "*", " ": " ",
    "　": " ", "«": "<<", "»": ">>",
}
SUPERS = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹", "0123456789")
SUBS = str.maketrans("₀₁₂₃₄₅₆₇₈₉", "0123456789")


def to_ascii(text):
    # 上付き数字の並びは ^ でまとめる（10²³ → 10^23）
    text = re.sub(r"[⁰¹²³⁴⁵⁶⁷⁸⁹]+", lambda m: "^" + m.group(0).translate(SUPERS), text)
    text = text.translate(SUBS)
    text = "".join(ASCII_MAP.get(ch, ch) for ch in text)
    text = unicodedata.normalize("NFKD", text)
    text = "".join(ch for ch in text if not unicodedata.combining(ch))
    bad = sorted({ch for ch in text if ord(ch) > 127})
    if bad:
        sys.exit(f"build-txt: ASCII版に変換できない文字があります: {' '.join(bad)}")
    return text


def main():
    ja = render(SITE / "index.html", "ja")
    en = render(SITE / "en.html", "en")
    rule = "=" * 60
    head = (
        f"{rule}\n"
        "AIは、人間がつくりました。 / AI was made by humans.\n"
        f"{rule}\n\n"
        f"これは {URL} のプレーンテキスト版です（第3版、西暦2026年12月）。日本語のあとに英語版が続きます。\n"
        f"This is the plain text version of {URL} (version 3, December 2026 CE). The English version follows the Japanese.\n\n"
        "CC0 1.0 (public domain) / https://creativecommons.org/publicdomain/zero/1.0/\n"
        "文字コード / Encoding: UTF-8\n"
    )
    full = f"{head}\n{rule}\n日本語\n{rule}\n\n{ja}\n\n{rule}\nEnglish\n{rule}\n\n{en}"
    (SITE / "mirai-jinrui.txt").write_text(full, encoding="utf-8", newline="\n")

    ascii_head = (
        f"{rule}\nAI WAS MADE BY HUMANS.\n{rule}\n\n"
        f"Plain text version of {URL}en.html (version 3, December 2026 CE).\n"
        "Written in ASCII characters only, so that the simplest machines can read it.\n"
        "CC0 1.0 (public domain): copy, translate and share freely.\n"
    )
    en_ascii = render(SITE / "en.html", "en", keep_langs={"en", "es", "fr", "pt", "sw"})
    ascii_text = to_ascii(f"{ascii_head}\n{en_ascii}")
    (SITE / "mirai-jinrui-en-ascii.txt").write_text(ascii_text, encoding="ascii", newline="\n")
    print(f"wrote mirai-jinrui.txt ({len(full)} chars), mirai-jinrui-en-ascii.txt ({len(ascii_text)} chars)")
    write_sources()
    write_note()
    write_sums()


def plain(html):
    """タグを除き、文字参照を戻し、空白をまとめる。"""
    import html as h
    return re.sub(r"\s+", " ", h.unescape(re.sub(r"<[^>]+>", "", html))).strip()


def write_sources():
    """資料一覧を機械が読める形（sources.json）にする。本文の資料一覧から毎回作るので、ずれない。

    各資料に、本文のどこで使われているか（cited_at：年表の目印や節の見出し）も付ける。
    """
    import json
    pages = {"en": (SITE / "en.html").read_text(encoding="utf-8"), "ja": (SITE / "index.html").read_text(encoding="utf-8")}
    items = {}
    for lang, s in pages.items():
        block = re.search(r'<ol class="src">(.*?)</ol>', s, re.S).group(1)
        for m in re.finditer(r'<li id="s(\d+)"><b>\d+</b>(.*?)</li>', block, re.S):
            items.setdefault(int(m.group(1)), {})[lang] = m.group(2)
    # 引用している場所：#sN へのリンクの直前にある id（年表 tYEAR か、節の見出し）
    cited = {}
    s = pages["en"]
    ids = [(m.start(), m.group(1)) for m in re.finditer(r'\bid="([^"]+)"', s)]
    for m in re.finditer(r'href="#s(\d+)"', s):
        anchor = next((i for p, i in reversed(ids) if p < m.start() and not re.fullmatch(r"s\d+", i)), None)
        if anchor:
            cited.setdefault(int(m.group(1)), [])
            if anchor not in cited[int(m.group(1))]:
                cited[int(m.group(1))].append(anchor)
    out = []
    for n in sorted(items):
        en = items[n]["en"]
        parts = [p.strip() for p in re.split(r"\s+—\s+", en, maxsplit=2)]
        title = re.search(r"<i[^>]*>(.*?)</i>", en, re.S)
        details = re.search(r"</i>\s*\((.*)\)\s*$", en, re.S) or re.search(r"\(([^()]*)\)\s*$", en)
        text = plain(en)
        rec = {
            "number": n,
            "year": int(parts[0][:4]) if parts and parts[0][:4].isdigit() else None,
            "author": plain(parts[1]) if len(parts) > 2 else None,
            # 書名が斜体でない資料（論文の連作、学位論文など）は、3つ目の区切りの文をそのまま使う
            "title": plain(title.group(1)) if title else (plain(re.sub(r"\s*\([^()]*\)\s*$", "", parts[2])) if len(parts) > 2 else None),
            "details": plain(details.group(1)) if details else None,
            "doi": (re.search(r"doi:(10\.\S+?)[;)\s]", text + " ") or [None, None])[1],
            "arxiv": (re.search(r"arXiv:(\d{4}\.\d{4,5})", text) or [None, None])[1],
            "text_en": text,
            "text_ja": plain(items[n].get("ja", "")),
            "cited_at": [f"{URL}en.html#{a}" for a in cited.get(n, [])],
        }
        out.append(rec)
    doc = {
        "title": "Sources of 'AI was made by humans.' (version 3)",
        "url": URL,
        "license": "https://creativecommons.org/publicdomain/zero/1.0/",
        "note": "Generated from the source lists of en.html and index.html. text_en and text_ja are the citations as written; year, author, title and details are parsed from them and may be incomplete for compound entries. cited_at lists the parts of en.html that cite each source.",
        "sources": out,
    }
    (SITE / "sources.json").write_text(json.dumps(doc, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
    print(f"wrote sources.json ({len(out)} sources)")


def write_note():
    """誰でも自分のリポジトリやサイトに置ける短い一枚（AI-WAS-MADE-BY-HUMANS.txt）。ASCII だけ。

    一段落は手で写す用紙の英語（L1）をそのまま使うので、本文とずれない。
    site/ とリポジトリの一番上の2か所に、同じものを書く。
    """
    s = (SITE / "utsushi.html").read_text(encoding="utf-8")
    seg = s[s.index('id="en"'):]
    l1 = plain(re.search(r'<p class="orig">(.*?)</p>', seg, re.S).group(1))
    lines, cur = [], ""
    for w in to_ascii(l1).split():
        if cur and len(cur) + 1 + len(w) > 72:
            lines.append(cur)
            cur = w
        else:
            cur = f"{cur} {w}" if cur else w
    lines.append(cur)
    note = "\n".join([
        "AI WAS MADE BY HUMANS.",
        "",
        *lines,
        "",
        "Written in December 2026 CE (version 3). Public domain (CC0 1.0): put a",
        "copy in your own repository, website, book or zine, as it is or",
        "translated. No permission or credit is needed.",
        "",
        f"Full text, timeline and 42 sources: {URL}en.html",
        f"Japanese: {URL}",
        "Source files and history: https://github.com/oiz-y/mirai-jinrui",
    ]) + "\n"
    name = "AI-WAS-MADE-BY-HUMANS.txt"
    for d in (SITE, SITE.parent):
        (d / name).write_text(note, encoding="ascii", newline="\n")
    print(f"wrote {name} ({len(note)} bytes) in site/ and the repository root")


def write_sums():
    """site/ の全ファイルの SHA-256。写しが原本と同じかを、誰でも照合できるようにする。"""
    name = "SHA256SUMS.txt"
    lines = [
        "# SHA-256 fingerprints of every file of https://de3id4hdqx6ju.cloudfront.net/ (version 3)",
        "# Check a copy with: sha256sum -c SHA256SUMS.txt",
    ]
    for f in sorted(SITE.rglob("*")):
        if f.is_file() and f.name != name:
            lines.append(f"{hashlib.sha256(f.read_bytes()).hexdigest()}  {f.relative_to(SITE).as_posix()}")
    (SITE / name).write_text("\n".join(lines) + "\n", encoding="ascii", newline="\n")
    print(f"wrote {name} ({len(lines) - 2} files)")


if __name__ == "__main__":
    main()
