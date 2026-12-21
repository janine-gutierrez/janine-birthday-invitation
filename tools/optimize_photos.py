#!/usr/bin/env python3
"""Optimize curated photos for web.

Reads the picked photo list, resizes to ~2000 px on the longest side,
compresses to JPEG quality 80 (progressive, optimized), and writes to
assets/Photos/web. Originals are never touched.
"""
import os
from PIL import Image, ImageOps

BASE = os.path.dirname(os.path.abspath(__file__))
PROJECT = os.path.dirname(BASE)
SRC_DIR = os.path.join(PROJECT, "assets", "Photos")
DST_DIR = os.path.join(PROJECT, "assets", "Photos", "web")
LONG_SIDE = 2000
QUALITY = 80

# Curated picks (basename in assets/Photos) with the role they play in the gallery.
PICKS = [
    "IMG_3591.JPG",   # hero portrait (best portrait shot)
    "IMG_3848.JPG",   # hero landscape (sharpest)
    "IMG_3577.JPG",   # gallery portrait
    "IMG_3631.JPG",   # gallery landscape
    "IMG_3833.JPG",   # gallery landscape
    "IMG_3858.JPG",   # gallery landscape
    "IMG_3874.JPG",   # gallery landscape
    "IMG_3887.JPG",   # gallery landscape
]


def main():
    os.makedirs(DST_DIR, exist_ok=True)
    for name in PICKS:
        src = os.path.join(SRC_DIR, name)
        if not os.path.exists(src):
            print(f"MISSING (skipped): {name}")
            continue
        with Image.open(src) as im:
            im = ImageOps.exif_transpose(im)          # honor EXIF orientation
            im = im.convert("RGB")
            w, h = im.size
            scale = LONG_SIDE / max(w, h)
            if scale < 1:
                new_size = (int(round(w * scale)), int(round(h * scale)))
                im = im.resize(new_size, Image.LANCZOS)
            dst = os.path.join(DST_DIR, name)
            im.save(dst, "JPEG", quality=QUALITY, optimize=True, progressive=True)
        print(f"OK {name:14s} -> assets/Photos/web/{name}  ({os.path.getsize(dst)//1024} KB)")
    print(f"\nWrote {len([p for p in PICKS if os.path.exists(os.path.join(SRC_DIR,p))])} files to {DST_DIR}")


if __name__ == "__main__":
    main()
