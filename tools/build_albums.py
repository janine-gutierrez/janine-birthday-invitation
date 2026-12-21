#!/usr/bin/env python3
"""Build the Janine albums gallery data and optimized image derivatives.

Scans the top level of assets/Photos for IMG_*.jpg/.jpeg/.png files only.
Subfolders (such as assets/Photos/web) are intentionally not scanned.
Originals are never modified.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parents[1]
PHOTOS_DIR = ROOT / "assets" / "Photos"
THUMBS_DIR = ROOT / "assets" / "albums-thumbs"
LARGE_DIR = ROOT / "assets" / "albums-large"
DATA_FILE = ROOT / "assets" / "albums-data.js"

EXCLUDED_NAMES = {
    "Subject.png",
    "Janine-2.png",
    "Janine-3.png",
    "section1.jpeg",
    "section2.jpeg",
    "flower-png-24.png",
    "flower-vintage.png",
}
PHOTO_SUFFIXES = {".jpg", ".jpeg", ".png"}


def folder_size(path: Path) -> int:
    return sum(item.stat().st_size for item in path.rglob("*") if item.is_file())


def human_size(num_bytes: int) -> str:
    value = float(num_bytes)
    for unit in ("B", "KB", "MB", "GB"):
        if value < 1024 or unit == "GB":
            return f"{value:.2f} {unit}"
        value /= 1024
    return f"{value:.2f} GB"


def main() -> int:
    THUMBS_DIR.mkdir(parents=True, exist_ok=True)
    LARGE_DIR.mkdir(parents=True, exist_ok=True)

    photos: list[Path] = []
    skipped: list[tuple[str, str]] = []

    # Non-recursive scan: anything inside a subfolder is excluded by design.
    for path in sorted(PHOTOS_DIR.iterdir()):
        if path.is_dir():
            skipped.append((path.name + "/", "subfolder (excluded by design)"))
            continue
        if path.name in EXCLUDED_NAMES:
            skipped.append((path.name, "excluded by the brief (background/decoration)"))
            continue
        if "-trim" in path.name:
            skipped.append((path.name, "contains '-trim' (excluded by the brief)"))
            continue
        if path.suffix.lower() not in PHOTO_SUFFIXES:
            skipped.append((path.name, f"not .jpg/.jpeg/.png (suffix {path.suffix or 'none'})"))
            continue
        if not path.name.startswith("IMG_"):
            skipped.append((path.name, "does not start with IMG_ (not a personal photo)"))
            continue
        photos.append(path)

    print(f"Found {len(photos)} album candidates in {PHOTOS_DIR}")
    print(f"Skips: {len(skipped)}")
    for name, reason in skipped:
        print(f"  SKIP  {name} — {reason}")

    entries: list[dict[str, object]] = []
    processed = 0
    for path in photos:
        try:
            with Image.open(path) as opened:
                image = ImageOps.exif_transpose(opened)
                if image.mode not in ("RGB", "L"):
                    image = image.convert("RGB")
                width, height = image.size

                thumb = image.copy()
                thumb.thumbnail((900, 900), Image.Resampling.LANCZOS)
                thumb_name = f"{path.stem}.jpg"
                thumb.save(
                    THUMBS_DIR / thumb_name,
                    "JPEG",
                    quality=82,
                    optimize=True,
                    progressive=True,
                )

                large = image.copy()
                large.thumbnail((2000, 2000), Image.Resampling.LANCZOS)
                large_name = f"{path.stem}.jpg"
                large.save(
                    LARGE_DIR / large_name,
                    "JPEG",
                    quality=85,
                    optimize=True,
                    progressive=True,
                )

                entries.append(
                    {
                        "src": f"assets/Photos/{path.name}",
                        "thumb": f"assets/albums-thumbs/{thumb_name}",
                        "large": f"assets/albums-large/{large_name}",
                        "w": width,
                        "h": height,
                    }
                )
                processed += 1
        except Exception as exc:  # keep going; report the bad file
            skipped.append((path.name, f"could not process: {exc}"))

    DATA_FILE.write_text(
        "window.ALBUM_PHOTOS = " + json.dumps(entries, ensure_ascii=False, indent=2) + ";\n",
        encoding="utf-8",
    )

    thumb_bytes = folder_size(THUMBS_DIR)
    large_bytes = folder_size(LARGE_DIR)
    total_bytes = thumb_bytes + large_bytes

    print(f"Processed: {processed}")
    print(f"Data entries: {len(entries)}")
    print(f"Wrote {DATA_FILE.relative_to(ROOT)}")
    print(f"Thumbnails: {len(list(THUMBS_DIR.glob('*.jpg')))} files — {human_size(thumb_bytes)}")
    print(f"Large:      {len(list(LARGE_DIR.glob('*.jpg')))} files — {human_size(large_bytes)}")
    print(f"Total album media: {human_size(total_bytes)}")

    if total_bytes > 200 * 1024 * 1024:
        print(
            "WARNING: the albums media folders are over 200 MB. "
            "The originals are untouched, but the project is getting heavy; "
            "consider serving the large files lazily or pruning this build."
        )

    if skipped:
        print("Skipped details:")
        for name, reason in skipped:
            print(f"  {name} — {reason}")

    return 0 if processed == len(photos) else 1


if __name__ == "__main__":
    sys.exit(main())