#!/usr/bin/env python3
"""SNSで共有されたときの画像 site/og.png（日本語）と site/og-en.png（英語）を作る。

必要なもの: Python 3 と Pillow（pip install pillow）
フォント M PLUS 1p（SIL Open Font License）は、なければ Google Fonts のリポジトリから
.cache/fonts/ に取得する。年や文言を変えたときだけ実行すればよい。
"""
from pathlib import Path
from urllib.request import urlretrieve

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
FONTS = ROOT / ".cache" / "fonts"
FONT_URL = "https://github.com/google/fonts/raw/main/ofl/mplus1p/{}.ttf"

BG = (242, 246, 245)
INK = (20, 24, 26)
MUTE = (91, 102, 105)
SI = (11, 125, 120)
SAND = (200, 150, 46)
LINE = (223, 229, 228)
WHITE = (255, 255, 255)
YEARS = ["1854", "1936", "1947", "1958", "1986", "2012", "2017", "2022"]


def font(name, size):
    path = FONTS / f"{name}.ttf"
    if not path.exists():
        FONTS.mkdir(parents=True, exist_ok=True)
        urlretrieve(FONT_URL.format(name), path)
    return ImageFont.truetype(str(path), size)


def make(out, line1, line2, sub, size1, size2):
    W, H, S = 1200, 630, 2  # 2倍で描いて縮小し、輪郭をなめらかにする
    im = Image.new("RGB", (W * S, H * S), BG)
    d = ImageDraw.Draw(im)
    m, y = 72, 64
    d.text((m * S, y * S), line1, font=font("MPLUS1p-ExtraBold", size1 * S), fill=INK)
    y += size1 + 18
    d.text((m * S, y * S), line2, font=font("MPLUS1p-ExtraBold", size2 * S), fill=INK)
    y += size2 + 30
    d.text((m * S, y * S), sub, font=font("MPLUS1p-Medium", 28 * S), fill=MUTE)

    n = len(YEARS)
    w, top0, rise = W / n, 572, 30
    yr = font("MPLUS1p-ExtraBold", 26 * S)
    for i, year in enumerate(YEARS):
        x0, top = i * w, top0 - i * rise
        d.rectangle([x0 * S, top * S, (x0 + w) * S, H * S], fill=WHITE, outline=LINE, width=2 * S)
        d.rectangle([x0 * S, (top - 4) * S, (x0 + w) * S, (top + 2) * S],
                    fill=SAND if i in (0, n - 1) else SI)
        d.text(((x0 + 14) * S, (top + 12) * S), year, font=yr, fill=INK)

    im.resize((W, H), Image.LANCZOS).save(out, optimize=True)
    print(f"wrote {out}")


if __name__ == "__main__":
    make(SITE / "og.png", "未来の人類へ。", "AIは、人間がつくりました。",
         "宇宙人ではなく、人の手で。約170年、一段ずつ積み上げた技術の記録。", 64, 64)
    make(SITE / "og-en.png", "To the people of the future:", "AI was made by humans.",
         "Not by visitors from space. About 170 years, built one step at a time.", 58, 64)
