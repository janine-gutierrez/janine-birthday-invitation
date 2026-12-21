#!/usr/bin/env python3
"""Generate the 238 polaroid memory cards HTML for the Memories section."""
import os
import random

PROJECT = "/Users/juancho/Downloads/Sidelines/Invitations/Janine"
SRC_DIR = os.path.join(PROJECT, "assets", "Photos")

IMG_EXTS = (".jpg", ".jpeg")
files = sorted(
    f for f in os.listdir(SRC_DIR)
    if f.lower().endswith(IMG_EXTS) and os.path.isfile(os.path.join(SRC_DIR, f))
)
print(f"{len(files)} photos found")


def to_roman(n):
    vals = [
        (100, "C"), (90, "XC"), (50, "L"), (40, "XL"),
        (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I"),
    ]
    out = ""
    for v, sym in vals:
        while n >= v:
            out += sym
            n -= v
    return out


rng = random.Random(20261229)  # deterministic, tied to event date
years = list(range(2008, 2027))  # 2008..2026

cards = []
for i, fname in enumerate(files, start=1):
    roman = to_roman(i)
    year = years[(i - 1) % len(years)]
    # Distribute positions across the 3D scene
    x = round(rng.uniform(-44, 44), 2)      # vw
    y = round(rng.uniform(-38, 44), 2)      # vh
    w = round(rng.uniform(70, 160), 1)      # px base for clamp
    z = int(rng.uniform(-1700, -300))       # starting depth
    rx = round(rng.uniform(-8, 8), 1)
    ry = round(rng.uniform(-14, 14), 1)
    rz = round(rng.uniform(-9, 9), 1)
    offset = round(rng.uniform(0, 0.45), 2)
    alt = f"Janine, memory {roman}"
    cards.append(
        f'          <!-- MEMORY {roman} --->\n'
        f'          <figure class="memory" style="--x:{x}vw; --y:{y}vh; --w:clamp({w}px, {round(rng.uniform(6, 12),2)}vw, {w+40}px);" '
        f'data-z="{z}" data-rx="{rx}" data-ry="{ry}" data-rz="{rz}" data-offset="{offset}">\n'
        f'            <div class="memory__inner">\n'
        f'              <img src="assets/Photos/web/{fname}" alt="{alt}" width="600" height="800" loading="lazy" decoding="async" />\n'
        f'              <figcaption class="mono">MEMORY {roman} <span>·</span> {year}</figcaption>\n'
        f'            </div>\n'
        f'          </figure>\n'
    )

html = "\n".join(cards)
out_path = os.path.join(PROJECT, "tools", "memories_cards.html")
with open(out_path, "w") as fh:
    fh.write(html)
print(f"Wrote {len(cards)} cards to {out_path}")
for c in cards[:3]:
    print(c)
