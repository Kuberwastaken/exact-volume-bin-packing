#!/usr/bin/env python3
"""Render the bin-packing proof diagram as SVG; optionally rasterize with Inkscape.

Standard-library SVG generation. The drawn slack width is illustrative, not a
numerical instance. Run from any directory; outputs default to ../figures.
"""
from argparse import ArgumentParser
from html import escape
from pathlib import Path
import shutil
import subprocess

W, H = 1200, 675
BG, CARD, INK = "#f1f1ec", "#fafaf6", "#17262a"
MUTED, RULE = "#526368", "#cfd8d5"
TEAL, TEAL_LIGHT = "#116963", "#d9e9e3"
RED, RED_LIGHT = "#b94026", "#f8e6de"
GOLD, GOLD_LIGHT = "#ab621e", "#f0c479"

PARTS = [
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="title desc">',
    '<title id="title">Inside the exact-volume bin-packing disproof</title>',
    '<desc id="desc">Left: unused capacity s is filled by eight private tokens of size s/8, with one pair and its shared ballast shown. Right: a deficit of d feasible whole-item triples forces at least ceiling(d/2) extra bins. The disproof excludes d of zero, one and two.</desc>',
    '<style>text{font-family:"DejaVu Sans",sans-serif} .math{font-family:"DejaVu Sans Mono",monospace}</style>',
]

def rect(x, y, w, h, fill, stroke="none", rx=0, sw=1):
    PARTS.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')

def line(x1, y1, x2, y2, c=RULE, sw=1, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    PARTS.append(f'<path d="M{x1} {y1}L{x2} {y2}" fill="none" stroke="{c}" stroke-width="{sw}"{d}/>')

def label(x, y, s, size=18, fill=INK, weight=400, anchor="start", mono=False):
    klass = ' class="math"' if mono else ""
    PARTS.append(f'<text x="{x}" y="{y}" fill="{fill}" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}"{klass}>{escape(s)}</text>')

def dot(x, y, r, fill, stroke="none", sw=1):
    PARTS.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')

rect(0, 0, W, H, BG)
label(48, 51, "COUNTEREXAMPLE  /  BIN PACKING", 16, TEAL, 700, mono=True)
label(47, 108, "Full fractionally. Not with one extra bin.", 47, INK, 700)
label(49, 147, "3m items     ·     total volume = fractional optimum = m", 23, MUTED, mono=True)

rect(48, 185, 532, 414, CARD, RULE, 15)
rect(600, 185, 552, 414, CARD, RULE, 15)
label(73, 229, "A", 22, TEAL, 700, mono=True)
label(112, 229, "Fill the fractional rows", 26, INK, 700)
label(626, 229, "B", 22, RED, 700, mono=True)
label(665, 229, "Count the whole-item bins", 26, INK, 700)

# Geometry is proportional within each bar, with a diagrammatic choice of s.
x, bar, s_px = 82, 458, 136
orig, tok = bar - s_px, s_px / 8
label(x, 278, "one source row", 18, MUTED)
label(x+orig+s_px/2, 278, "slack s", 18, GOLD, 700, "middle", True)
rect(x, 291, bar, 42, BG)
rect(x, 291, orig, 42, TEAL)
rect(x+orig, 291, s_px, 42, GOLD_LIGHT)
for j in range(1, 8):
    line(x+orig+j*tok, 291, x+orig+j*tok, 333, CARD, 1.5)
rect(x, 291, bar, 42, "none", INK, 3, 1.2)
label(x+orig/2, 318, "1 − s", 20, "#ffffff", 700, "middle", True)
label(x+orig+s_px/2, 360, "8 × s/8", 20, GOLD, 700, "middle", True)

label(x, 405, "one token pair shown", 18, MUTED)
for yy in (421, 477):
    rect(x, yy, bar-tok, 33, TEAL_LIGHT)
    rect(x+bar-tok, yy, tok, 33, GOLD_LIGHT)
    rect(x, yy, bar, 33, "none", INK, 3, 1.2)
    label(x+197, yy+23, "ballast  1 − s/8", 18, TEAL, 700, "middle", True)
    line(x+bar-tok, yy, x+bar-tok, yy+33, INK, 1)
label(x, 556, "each filled row has load 1", 18, MUTED, mono=True)

# d is the deficit in a maximum matching of disjoint feasible triples.
# Counting remaining items gives OPT - m = ceil(d/2), since every pair fits.
x0, xstep, y0, ystep = 699, 49, 490, 44
px = lambda d: x0 + d*xstep
py = lambda e: y0 - ystep*e
split = (px(2)+px(3))/2
rect(px(0)-19, py(4)-12, split-(px(0)-19), y0-(py(4)-12), RED_LIGHT)
for e in range(5):
    line(px(0)-19, py(e), px(7)+19, py(e), RULE)
    label(px(0)-29, py(e)+5, str(e), 16, MUTED, anchor="end", mono=True)
for d in range(8):
    label(px(d), y0+25, str(d), 16, MUTED, anchor="middle", mono=True)
line(px(0)-19, y0, px(7)+19, y0, MUTED, 1.3)
line(split, py(4)-12, split, y0, RED, 1.25, "5 6")
line(px(0)-19, py(1), px(7)+19, py(1), RED, 1.4, "6 5")
label(px(0)-27, 272, "extra bins", 17, MUTED, mono=True)
label(px(7)+19, py(1)-11, "conjectured cap", 15, RED, 700, "end")
label((px(0)-19+split)/2, py(4)+16, "excluded", 16, RED, 700, "middle")
for d in range(8):
    if d < 3:
        dot(px(d), py((d+1)//2), 5.8, CARD, RED, 2)
    else:
        dot(px(d), py((d+1)//2), 6, TEAL)
dot(px(3), py(2), 12, "none", TEAL, 1.7)
label(px(3), py(2)-20, "+2", 20, TEAL, 700, "middle", True)
label(875, 555, "d = m − max disjoint feasible triples", 16, MUTED, anchor="middle", mono=True)

line(48, 625, 1152, 625, RULE)
label(48, 652, "ONE GADGET, NOT A NUMERICAL WITNESS", 15, MUTED, 700, mono=True)
label(1152, 652, "EXTRA BINS = ⌈d/2⌉", 16, INK, 700, "end", True)
PARTS.append("</svg>")

def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--out-dir", type=Path, default=Path(__file__).resolve().parents[1] / "figures")
    parser.add_argument("--png", action="store_true", help="also render a 2400 px PNG with Inkscape")
    args = parser.parse_args()
    args.out_dir.mkdir(parents=True, exist_ok=True)
    svg = args.out_dir / "exact-volume-gap.svg"
    svg.write_text("\n".join(PARTS) + "\n", encoding="utf-8")
    if args.png:
        inkscape = shutil.which("inkscape")
        if inkscape is None:
            parser.error("--png requires Inkscape")
        subprocess.run([inkscape, str(svg), "--export-width=2400",
                        f"--export-filename={svg.with_suffix('.png')}"], check=True)

if __name__ == "__main__":
    main()
