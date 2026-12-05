#!/usr/bin/env python3
"""SNSで共有されたときの画像 site/og.png（日本語）と site/og-en.png（英語）を作る。

必要なもの: Python 3 と Pillow（pip install pillow）
フォント M PLUS 1p（SIL Open Font License）は、なければ Google Fonts のリポジトリから
.cache/fonts/ に取得する。見出しや図を変えたときだけ実行すればよい。
図はページ冒頭の「四つの流れ」と同じ形（index.html の SVG を 1.2 倍したもの）。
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
MUTE = (86, 97, 95)
SI = (11, 125, 120)
SAND = (200, 150, 46)
WHITE = (255, 255, 255)

# index.html の図と同じ座標（viewBox 1000×330）
END = (880, 160)
STREAMS = [  # (y, 始点x, 曲がり始めx)
    (60, 45), (120, 184), (180, 432), (240, 328),
]
COLD = [(472, 520), (576, 624)]  # 人とお金の流れの「冬」（1974–80、1987–93）
DOTS = {60: [45, 62, 168, 224, 264, 344, 568, 656], 120: [184, 248, 256, 352, 448, 736],
        180: [432, 608, 688, 752], 240: [328, 776]}


def font(name, size):
    path = FONTS / f"{name}.ttf"
    if not path.exists():
        FONTS.mkdir(parents=True, exist_ok=True)
        urlretrieve(FONT_URL.format(name), path)
    return ImageFont.truetype(str(path), size)


def bezier(p0, p1, p2, p3, n=40):
    pts = []
    for i in range(n + 1):
        t = i / n
        x = (1 - t) ** 3 * p0[0] + 3 * (1 - t) ** 2 * t * p1[0] + 3 * (1 - t) * t ** 2 * p2[0] + t ** 3 * p3[0]
        y = (1 - t) ** 3 * p0[1] + 3 * (1 - t) ** 2 * t * p1[1] + 3 * (1 - t) * t ** 2 * p2[1] + t ** 3 * p3[1]
        pts.append((x, y))
    return pts


def make(out, title, sub, labels):
    W, H, S = 1200, 630, 2  # 2倍で描いて縮小し、輪郭をなめらかにする
    im = Image.new("RGB", (W * S, H * S), BG)
    d = ImageDraw.Draw(im)
    m = 72
    d.text((m * S, 58 * S), title, font=font("MPLUS1p-ExtraBold", 76 * S), fill=INK)
    d.text((m * S, 160 * S), sub, font=font("MPLUS1p-Medium", 28 * S), fill=MUTE)

    # 図: viewBox(1000×330) → 画像の (ox, oy) から scale 倍
    scale, ox, oy = 1.15, 20, 262
    P = lambda x, y: ((ox + x * scale) * S, (oy + y * scale) * S)
    lw = int(4 * S)
    for (y, x0), lab in zip(STREAMS, labels):
        segs = [(x0, 776)]
        if y == 240:
            segs = [(328, 472), (520, 576), (624, 776)]
        for a, b in segs:
            d.line([P(a, y), P(b, y)], fill=SI, width=lw)
        c1, c2 = ((830, y), (840, END[1])) if y in (60, 240) else ((826, y), (846, END[1]))
        d.line([P(*p) for p in bezier((776, y), c1, c2, END)], fill=SI, width=lw, joint="curve")
        d.text(P(x0, y - 30), lab, font=font("MPLUS1p-ExtraBold", 22 * S), fill=INK)
    for a, b in COLD:
        for x in range(a, b, 9):
            d.ellipse([P(x - 1.5, 240 - 1.5), P(x + 1.5, 240 + 1.5)], fill=MUTE)
    for y, xs in DOTS.items():
        for x in xs:
            cx, cy = P(x, y)
            r = 7 * S
            d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=BG, outline=SI, width=int(3 * S))
    cx, cy = P(*END)
    r = 16 * S
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=SAND)
    d.text((cx, cy - 26 * S), "AI", font=font("MPLUS1p-ExtraBold", 26 * S), fill=INK, anchor="ms")

    im.resize((W, H), Image.LANCZOS).save(out, optimize=True)
    print(f"wrote {out}")


if __name__ == "__main__":
    make(SITE / "og.png", "AIは、人間がつくりました。",
         "世界各地の数学の上に、多くの国の人々が一段ずつ積み上げた技術の記録",
         ["理論", "機械", "データ", "人とお金"])
    make(SITE / "og-en.png", "AI was made by humans.",
         "Built step by step by people in many countries, on the world’s mathematics",
         ["Theory", "Machines", "Data", "People & money"])
