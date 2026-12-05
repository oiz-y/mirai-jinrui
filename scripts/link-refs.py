#!/usr/bin/env python3
"""本文の資料番号［n］／[n] を資料一覧へのリンクにし、資料と年表の項目に id を付ける。

  - <span class="ref">［3］［5］</span> → <span class="ref"><a href="#s3">［3］</a><a href="#s5">［5］</a></span>
  - 資料一覧 <ol class="src"> の <li><b>n</b>… → <li id="sn"><b>n</b>…
  - 年表 <ol class="tl"> の <li><b>1958–59</b>… → <li id="t1958-59"><b>…（引用できる単位にする）

何度実行しても同じ結果になる。deploy.sh が毎回実行する。標準ライブラリだけで動く。
"""
from pathlib import Path
import re

SITE = Path(__file__).resolve().parent.parent / "site"
PAGES = ["index.html", "en.html"]


def link_refs(html):
    def repl(m):
        inner = m.group(1)
        if "<a " in inner:
            return m.group(0)
        inner = re.sub(r"(［|\[)(\d+)(］|\])", lambda n: f'<a href="#s{n.group(2)}">{n.group(0)}</a>', inner)
        return f'<span class="ref">{inner}</span>'
    return re.sub(r'<span class="ref">(.*?)</span>', repl, html)


def id_sources(html):
    def block(m):
        return re.sub(r'<li>(<b>(\d+)</b>)', lambda n: f'<li id="s{n.group(2)}">{n.group(1)}', m.group(0))
    return re.sub(r'<ol class="src">.*?</ol>', block, html, flags=re.S)


def id_timeline(html):
    def block(m):
        seen = {}

        def li(n):
            attrs, year = n.group(1), n.group(2)
            if "id=" in attrs:
                return n.group(0)
            key = "t" + re.sub(r"[^0-9]+", "-", year).strip("-")
            seen[key] = seen.get(key, 0) + 1
            if seen[key] > 1:
                key += f"-{seen[key]}"
            return f'<li{attrs} id="{key}"><b>{year}</b>'
        return re.sub(r'<li([^>]*)><b>([^<]+)</b>', li, m.group(0))
    return re.sub(r'<ol class="tl">.*?</ol>', block, html, flags=re.S)


def main():
    for name in PAGES:
        path = SITE / name
        html = path.read_text(encoding="utf-8")
        new = id_timeline(id_sources(link_refs(html)))
        if new != html:
            path.write_text(new, encoding="utf-8")
            print(f"link-refs: updated {name}")


if __name__ == "__main__":
    main()
