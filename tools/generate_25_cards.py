#!/usr/bin/env python3
"""Generate HTML for 25 polaroid memory cards in a clean staggered grid.
No overlaps, no absolute-position clipping. Title stays above photos."""
import os
from PIL import Image

PROJECT = "/Users/juancho/Downloads/Sidelines/Invitations/Janine"
WEB_DIR = os.path.join(PROJECT, "assets", "Photos", "web")

# 25 picks matching select_optimize_25.py
picks = [
    "IMG_3485.JPG", "IMG_3503.JPG", "IMG_3550.JPG", "IMG_3561.JPG", "IMG_3572.JPG",
    "IMG_3600.JPG", "IMG_3610.JPG", "IMG_3635.JPG", "IMG_3644.JPG", "IMG_3670.JPG",
    "IMG_3688.JPG", "IMG_3793.JPG", "IMG_3803.JPG", "IMG_3821.JPG", "IMG_3835.JPG",
    "IMG_3853.JPG", "IMG_3874.JPG", "IMG_3887.JPG", "IMG_3902.JPG", "IMG_3929.JPG",
    "IMG_3939.JPG", "IMG_3948.JPG", "IMG_4016.JPG", "IMG_4026.JPG", "IMG_4045.JPG",
]

years = [2008, 2009, 2010, 2011, 2012, 2013, 2014, 2015, 2016, 2017,
         2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025, 2026]
# Cycle years if more cards than years
if len(picks) > len(years):
    years = (years * ((len(picks) // len(years)) + 1))[:len(picks)]

# Get actual dimensions
dims = {}
for f in picks:
    with Image.open(os.path.join(WEB_DIR, f)) as im:
        dims[f] = im.size

cards = []
for i, fname in enumerate(picks, start=1):
    roman = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X",
             "XI", "XII", "XIII", "XIV", "XV", "XVI", "XVII", "XVIII", "XIX",
             "XX", "XXI", "XXII", "XXIII", "XXIV", "XXV"][i - 1]
    year = years[i - 1]
    alt = f"Janine, memory {roman}"
    w, h = dims[fname]
    # Staggered grid: 3 columns, row offset for visual interest
    col = (i - 1) % 3
    row = (i - 1) // 3
    # Alternate slight rotations for polaroid feel
    rot = -3 if i % 3 == 0 else (3 if i % 3 == 1 else 0)
    cards.append(
        f'          <figure class="memory" data-memory="{i}" style="--rot:{rot}deg;">\n'
        f'            <div class="memory__inner">\n'
        f'              <img src="assets/Photos/web/{fname}" alt="{alt}" width="{w}" height="{h}" loading="lazy" decoding="async" />\n'
        f'              <figcaption class="mono">MEMORY {roman} <span>·</span> {year}</figcaption>\n'
        f'            </div>\n'
        f'          </figure>\n'
    )

html = "\n".join(cards)
out_path = os.path.join(PROJECT, "tools", "memories_25_cards.html")
with open(out_path, "w") as fh:
    fh.write(html)
print(f"Wrote {len(cards)} cards to {out_path}")
for c in cards[:3]:
    print(c)
print("...")
for c in cards[-2:]:
    print(c)
