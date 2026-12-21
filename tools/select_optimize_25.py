#!/usr/bin/env python3
"""Select 25 well-distributed photos from assets/Photos and optimize them
to max 800px longest side, JPEG quality 75%, in assets/Photos/web/.
Originals are never touched."""
import os
from PIL import Image, ImageOps

PROJECT = "/Users/juancho/Downloads/Sidelines/Invitations/Janine"
SRC_DIR = os.path.join(PROJECT, "assets", "Photos")
DST_DIR = os.path.join(PROJECT, "assets", "Photos", "web")
MAX_SIDE = 800
QUALITY = 75

IMG_EXTS = (".jpg", ".jpeg")
all_files = sorted(
    f for f in os.listdir(SRC_DIR)
    if f.lower().endswith(IMG_EXTS) and os.path.isfile(os.path.join(SRC_DIR, f))
)
print(f"Total source photos: {len(all_files)}")

# Pick 25 photos spread evenly across the collection for temporal variety.
# Use indices roughly every 9-10 photos so we span the whole range.
indices = [round(i * (len(all_files) - 1) / 24) for i in range(25)]
# De-duplicate while preserving order
seen = set()
picks = []
for idx in indices:
    if idx not in seen:
        seen.add(idx)
        picks.append(all_files[idx])
# Fill to exactly 25 if any dedup removed entries
while len(picks) < 25:
    for f in all_files:
        if f not in seen:
            seen.add(f)
            picks.append(f)
            if len(picks) == 25:
                break

print(f"Selected {len(picks)} photos:")
for i, p in enumerate(picks, 1):
    print(f"  MEMORY {i:02d}: {p}")

os.makedirs(DST_DIR, exist_ok=True)
written = 0
total_kb = 0
for i, name in enumerate(picks, 1):
    src = os.path.join(SRC_DIR, name)
    dst = os.path.join(DST_DIR, name)
    try:
        with Image.open(src) as im:
            im = ImageOps.exif_transpose(im)
            im = im.convert("RGB")
            w, h = im.size
            scale = MAX_SIDE / max(w, h)
            if scale < 1:
                new_size = (int(round(w * scale)), int(round(h * scale)))
                im = im.resize(new_size, Image.LANCZOS)
            im.save(dst, "JPEG", quality=QUALITY, optimize=True, progressive=True)
        kb = os.path.getsize(dst) // 1024
        total_kb += kb
        written += 1
        print(f"  OK {name} -> {im.size[0]}x{im.size[1]} {kb}KB")
    except Exception as exc:  # noqa: BLE001
        print(f"  FAIL {name}: {exc}")

print(f"\nWrote {written} photos, total ~{total_kb}KB, avg {total_kb//written}KB each")
print(f"Originals untouched in {SRC_DIR}")
