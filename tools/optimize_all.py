#!/usr/bin/env python3
"""Optimize ALL photos in assets/Photos to assets/Photos/web (2000px longest side, 80% JPEG).
Originals are never touched."""
import os
from PIL import Image, ImageOps

PROJECT = "/Users/juancho/Downloads/Sidelines/Invitations/Janine"
SRC_DIR = os.path.join(PROJECT, "assets", "Photos")
DST_DIR = os.path.join(PROJECT, "assets", "Photos", "web")
LONG_SIDE = 2000
QUALITY = 80

IMG_EXTS = (".jpg", ".jpeg")


def main():
    os.makedirs(DST_DIR, exist_ok=True)
    files = sorted(
        f for f in os.listdir(SRC_DIR)
        if f.lower().endswith(IMG_EXTS) and os.path.isfile(os.path.join(SRC_DIR, f))
    )
    written = 0
    skipped = 0
    for name in files:
        src = os.path.join(SRC_DIR, name)
        dst = os.path.join(DST_DIR, name)
        # skip if already optimized and newer than source
        if os.path.exists(dst) and os.path.getmtime(dst) >= os.path.getmtime(src):
            skipped += 1
            continue
        try:
            with Image.open(src) as im:
                im = ImageOps.exif_transpose(im)
                im = im.convert("RGB")
                w, h = im.size
                scale = LONG_SIDE / max(w, h)
                if scale < 1:
                    new_size = (int(round(w * scale)), int(round(h * scale)))
                    im = im.resize(new_size, Image.LANCZOS)
                im.save(dst, "JPEG", quality=QUALITY, optimize=True, progressive=True)
            written += 1
        except Exception as exc:  # noqa: BLE001
            print(f"FAIL {name}: {exc}")
            skipped += 1
    print(f"Optimized {written} photos -> {DST_DIR}  (skipped {skipped})")
    return files


if __name__ == "__main__":
    main()
