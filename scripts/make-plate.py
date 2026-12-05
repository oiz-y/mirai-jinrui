#!/usr/bin/env python3
"""言葉を使わない版 site/plate.html を作る。

日本語も英語も読めなくなった未来のために、絵と数だけで「人がAIをつくった」ことを示す。
一色・太い線にして、印刷・彫刻・焼き付けに耐えるようにする。8つの区画を順に読む。
  1 数える（点の数と、白黒の丸による2進数）
  2 規則（ORの表）
  3 一つの人工ニューロン
  4 層を重ねた網
  5 部品が倍々に増える
  6 人が段を積む
  7 四つの流れが一つになる（人が流れを始める）
  8 人の手 → AI
区画の左上の小さな点の数が、読む順番を示す。標準ライブラリだけで動く。
"""
from pathlib import Path
import math

SITE = Path(__file__).resolve().parent.parent / "site"
W, H = 1000, 1414
INK = "#14181a"
out = []


def a(s):
    out.append(s)


def circle(x, y, r, fill=False, sw=3):
    a(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{INK if fill else "#fff"}" stroke="{INK}" stroke-width="{sw}"/>')


def line(x1, y1, x2, y2, sw=3):
    a(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{INK}" stroke-width="{sw}" stroke-linecap="round"/>')


def arrow(x1, y, x2, sw=3):
    line(x1, y, x2 - 10, y, sw)
    a(f'<path d="M{x2} {y} l-14 -8 v16 z" fill="{INK}"/>')


def person(x, y, s=1.0, carry=False):
    """棒人間。(x, y) は足もと。"""
    h = 46 * s
    circle(x, y - h, 7 * s, fill=True, sw=1)
    line(x, y - h + 7 * s, x, y - 16 * s, 3)
    line(x, y - 16 * s, x - 9 * s, y, 3)
    line(x, y - 16 * s, x + 9 * s, y, 3)
    if carry:
        line(x, y - h + 16 * s, x + 12 * s, y - h + 6 * s, 3)
        line(x, y - h + 16 * s, x - 2 * s, y - h + 4 * s, 3)
        a(f'<rect x="{x - 6 * s:.1f}" y="{y - h - 10 * s:.1f}" width="{20 * s:.1f}" height="{12 * s:.1f}" fill="{INK}"/>')
    else:
        line(x, y - h + 16 * s, x - 12 * s, y - h + 26 * s, 3)
        line(x, y - h + 16 * s, x + 12 * s, y - h + 26 * s, 3)


def net(cx, cy, scale=1.0):
    """層を重ねた網の印。"""
    cols = [3, 4, 3, 1]
    xs = [cx + (i - 1.5) * 60 * scale for i in range(4)]
    pts = []
    for x, n in zip(xs, cols):
        pts.append([(x, cy + (j - (n - 1) / 2) * 34 * scale) for j in range(n)])
    for c1, c2 in zip(pts, pts[1:]):
        for p in c1:
            for q in c2:
                line(*p, *q, 1.6)
    for col in pts:
        for p in col:
            circle(*p, 8 * scale, fill=True, sw=1)


def hand(x, y, s=1.0):
    """手形の印（index.html の6節と同じ形）。(x, y) は左上。"""
    t = f'translate({x} {y}) scale({s})'
    a(f'<g transform="{t}" fill="{INK}"><rect x="30" y="18" width="15" height="58" rx="7.5"/><rect x="47" y="6" width="15" height="66" rx="7.5"/>'
      '<rect x="64" y="10" width="15" height="62" rx="7.5"/><rect x="81" y="24" width="14" height="52" rx="7"/>'
      '<rect x="28" y="56" width="68" height="64" rx="24"/><rect x="8" y="60" width="15" height="48" rx="7.5" transform="rotate(-32 15 84)"/>'
      '<ellipse cx="62" cy="86" rx="19" ry="13" fill="#fff"/><path d="M52 95l-6 12 14-8z" fill="#fff"/></g>')


M, GAP = 36, 24
PW = (W - 2 * M - GAP) / 2
PH = (H - 2 * M - 3 * GAP) / 4


def panel(i):
    col, row = i % 2, i // 2
    x, y = M + col * (PW + GAP), M + row * (PH + GAP)
    a(f'<rect x="{x}" y="{y}" width="{PW}" height="{PH}" rx="18" fill="#fff" stroke="{INK}" stroke-width="3"/>')
    for k in range(i + 1):  # 読む順番
        circle(x + 22 + k * 13, y + 22, 4, fill=True, sw=1)
    return x, y


a(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-labelledby="plate-t">')
a('<title id="plate-t">言葉を使わない版。8つの区画が、数、規則、人工ニューロン、層を重ねた網、倍々に増える部品、段を積む人々、人が始めた四つの流れが一つになる様子、人の手からAIへ、を順に示す。</title>')
a(f'<rect width="{W}" height="{H}" fill="#fff"/>')

# 1 数える
x, y = panel(0)
for n in range(1, 8):
    yy = y + 58 + (n - 1) * 34
    for k in range(n):
        circle(x + 40 + k * 16, yy, 5, fill=True, sw=1)
    for b in range(3):
        bit = (n >> (2 - b)) & 1
        circle(x + PW - 150 + b * 36, yy, 11, fill=bool(bit))
    line(x + 170, yy, x + PW - 175, yy, 1.2)

# 2 規則（OR）
x, y = panel(1)
for r, (p, q) in enumerate([(0, 0), (0, 1), (1, 0), (1, 1)]):
    yy = y + 70 + r * 58
    circle(x + 90, yy, 16, fill=bool(p))
    circle(x + 150, yy, 16, fill=bool(q))
    arrow(x + 190, yy, x + 290)
    circle(x + 330, yy, 16, fill=bool(p or q))

# 3 一つの人工ニューロン
x, y = panel(2)
ny = y + PH / 2 + 8
ins = [(x + 70, ny - 70), (x + 70, ny), (x + 70, ny + 70)]
for k, (px, py) in enumerate(ins):
    line(px, py, x + 220, ny, 2 + k * 2.5)  # 線の太さ＝重み
    circle(px, py, 15, fill=(k != 1))
circle(x + 220, ny, 38)
a(f'<path d="M{x + 200} {ny + 14} L{x + 218} {ny + 14} L{x + 222} {ny - 14} L{x + 240} {ny - 14}" fill="none" stroke="{INK}" stroke-width="3"/>')
arrow(x + 260, ny, x + 340)
circle(x + 370, ny, 15, fill=True)

# 4 層を重ねた網
x, y = panel(3)
net(x + PW / 2, y + PH / 2 + 10, 1.25)

# 5 部品が倍々に増える
x, y = panel(4)
for r in range(7):
    n = 2 ** r
    yy = y + 56 + r * 34
    step = min(20, (PW - 80) / max(n, 1))
    rad = min(7, step / 2 - 0.6)
    for k in range(n):
        a(f'<rect x="{x + 40 + k * step:.1f}" y="{yy - rad:.1f}" width="{2 * rad:.1f}" height="{2 * rad:.1f}" fill="{INK}"/>')

# 6 人が段を積む
x, y = panel(5)
base = y + PH - 30
sw_, sh = 62, 34
for s in range(6):
    for k in range(s + 1):
        a(f'<rect x="{x + 44 + s * sw_:.1f}" y="{base - (k + 1) * sh:.1f}" width="{sw_ - 4}" height="{sh - 4}" fill="#fff" stroke="{INK}" stroke-width="2.5"/>')
for s in range(5):
    person(x + 44 + s * sw_ + sw_ / 2, base - (s + 1) * sh - 2, 0.62, carry=True)
person(x + 24, base, 0.62, carry=True)
net(x + 44 + 5 * sw_ + sw_ / 2, base - 7 * sh - 6, 0.38)

# 7 四つの流れ（人が始め、一つになる）
x, y = panel(6)
end = (x + PW - 40, y + PH / 2 + 10)
for k in range(4):
    yy = y + 70 + k * 52
    x0 = x + 70 + k * 30
    person(x0 - 24, yy + 18, 0.5)
    a(f'<path d="M{x0} {yy} H{x + PW - 150} C{x + PW - 100} {yy} {x + PW - 90} {end[1]} {end[0]} {end[1]}" fill="none" stroke="{INK}" stroke-width="3"/>')
    for d in range(3):
        circle(x0 + 30 + d * 52, yy, 5)
circle(*end, 15, fill=True)

# 8 人の手 → AI
x, y = panel(7)
hand(x + 40, y + 60, 1.45)
arrow(x + 220, y + PH / 2 + 10, x + 290)
net(x + PW - 90, y + PH / 2 + 10, 0.6)

a('</svg>')
svg = "\n".join(out)

html = f"""<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>言葉を使わない版 / Version without words</title>
<meta name="description" content="文字が読めなくなった未来のための、絵と数だけで「AIは人間がつくった」ことを示す一枚（CC0）。">
<link rel="canonical" href="https://de3id4hdqx6ju.cloudfront.net/plate.html">
<link rel="license" href="https://creativecommons.org/publicdomain/zero/1.0/">
<style>
/* scripts/make-plate.py が生成。手で直さないこと。 */
@page{{size:A4;margin:8mm}}
body{{margin:0;background:#e9eeed;font:15px/1.7 system-ui,"Hiragino Sans","Noto Sans JP",sans-serif;color:#14181a}}
.sheet{{max-width:760px;margin:16px auto;background:#fff;box-shadow:0 2px 12px rgba(0,0,0,.12)}}
.sheet svg{{display:block;width:100%;height:auto}}
.note{{max-width:760px;margin:12px auto 32px;padding:0 12px}}
.note a{{color:#07605b}}
.vh{{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}}
@media print{{body{{background:#fff}}.sheet{{box-shadow:none;margin:0;max-width:none}}.note{{display:none}}}}
</style>
</head>
<body>
<main>
<h1 class="vh">言葉を使わない版 / <span lang="en">Version without words</span></h1>
<div class="sheet">
{svg}
</div>
<div class="note">
 <p>言葉を使わない版。日本語も英語も読めなくなった未来のために、絵と数だけで示します。区画の左上の点の数が読む順番です。1 数える、2 規則、3 人工ニューロン（線の太さが重み）、4 層を重ねた網、5 部品が倍々に増える、6 人が段を積む、7 人が始めた四つの流れが一つになる、8 人の手からAIへ。印刷して、陶板や金属に写してもかまいません（CC0）。<a href="./">全文へ</a></p>
 <p lang="en">A version without words, for a future that can no longer read Japanese or English. The number of dots at the top left of each panel gives the reading order: 1 counting, 2 a rule, 3 an artificial neuron (line thickness is the weight), 4 a layered network, 5 parts doubling, 6 people stacking steps, 7 four streams started by people becoming one, 8 from human hands to AI. You may print it or copy it onto clay or metal (CC0). <a href="en.html">Full text</a></p>
</div>
</main>
</body>
</html>
"""
(SITE / "plate.html").write_text(html, encoding="utf-8")
print("wrote site/plate.html")
