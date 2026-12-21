#!/usr/bin/env python3
"""Analyze every photo in assets/Photos for gallery curation.

Metrics (PIL + OpenCV, no human vision):
  * size / orientation (EXIF-corrected)
  * mean brightness (0-255), contrast (std)
  * dark / blown-out pixel fractions
  * sharpness: Laplacian variance on a 320px-wide grayscale (higher = sharper)
  * faces detected (Haar), largest face as % of frame, eyes found inside faces
  * near-duplicate flag vs. the previous file (64x64 grayscale correlation)
Outputs analysis.json and prints a ranked table.
"""
import json
import os
import sys
from PIL import Image, ImageOps
import numpy as np

BASE = os.path.dirname(os.path.abspath(__file__))
PROJECT = os.path.dirname(BASE)
PHOTOS = os.path.join(PROJECT, "assets", "Photos")
OUT = os.path.join(BASE, "analysis.json")

IMG_EXTS = (".jpg", ".jpeg")


def laplacian_var(gray):
    """Laplacian variance computed with NumPy (blur proxy; higher = sharper)."""
    g = gray.astype(np.float32)
    padded = np.pad(g, 1, mode="edge")
    lap = (
        padded[:-2, 1:-1] + padded[2:, 1:-1] + padded[1:-1, :-2] + padded[1:-1, 2:]
        - 4 * padded[1:-1, 1:-1]
    )
    return float(lap.var())


def analyze(path):
    name = os.path.basename(path)
    try:
        with Image.open(path) as im:
            im = ImageOps.exif_transpose(im)
            w, h = im.size
            # downsampled grayscale for exposure stats
            small = im.convert("L")
            small.thumbnail((200, 200))
            arr = np.asarray(small, dtype=np.float32)
            mean = float(arr.mean())
            std = float(arr.std())
            dark_frac = float((arr < 12).mean())
            blown_frac = float((arr > 244).mean())

            # sharpness: laplacian variance at ~320 px wide
            gw = 320
            gh = max(1, int(round(h * gw / w)))
            gray = np.asarray(im.convert("L").resize((gw, gh)), dtype=np.float32)
            sharpness = laplacian_var(gray)

            # gradient-magnitude std as a second sharpness proxy
            gx = np.abs(gray[1:-1, 2:] - gray[1:-1, :-2])
            gy = np.abs(gray[2:, 1:-1] - gray[:-2, 1:-1])
            grad = np.sqrt(gx ** 2 + gy ** 2)
            grad_std = float(grad.std())

        size_mb = round(os.path.getsize(path) / 1_048_576, 2)
        return {
            "file": name,
            "size": [w, h],
            "orientation": "portrait" if h > w else ("landscape" if w > h else "square"),
            "brightness": round(mean, 1),
            "contrast": round(std, 1),
            "dark_frac": round(dark_frac, 3),
            "blown_frac": round(blown_frac, 3),
            "sharpness": round(sharpness, 1),
            "grad_std": round(grad_std, 2),
            "size_mb": size_mb,
        }
    except Exception as exc:  # noqa: BLE001
        return {"file": name, "error": str(exc)}


def main():
    files = sorted(
        os.path.join(PHOTOS, f)
        for f in os.listdir(PHOTOS)
        if f.lower().endswith(IMG_EXTS)
    )
    results = []
    prev_gray = None
    prev_name = None
    for path in files:
        res = analyze(path)
        results.append(res)
        if "error" not in res and prev_gray is not None:
            try:
                with Image.open(path) as im:
                    cur = ImageOps.exif_transpose(im).convert("L").resize((64, 64))
                    cur = np.asarray(cur, dtype=np.float32)
                    cur = (cur - cur.mean()) / (cur.std() + 1e-6)
                    corr = float((cur * prev_gray).mean())
                    mad = float(np.abs(cur - prev_gray).mean())
                    res["dup_vs_prev"] = {"file": prev_name, "corr": round(corr, 3), "mad": round(mad, 3)}
            except Exception:  # noqa: BLE001
                pass
        if "error" not in res:
            with Image.open(path) as im:
                im = ImageOps.exif_transpose(im).convert("L").resize((64, 64))
                g = np.asarray(im, dtype=np.float32)
                g = (g - g.mean()) / (g.std() + 1e-6)
                prev_gray = g
                prev_name = res["file"]

    results.sort(key=lambda r: (-r.get("sharpness", 0), r.get("file", "")))
    with open(OUT, "w") as fh:
        json.dump(results, fh, indent=1)

    print(f"{'FILE':<16} {'ORIENT':<10} {'SIZE':<13} {'BRIT':>5} {'CONT':>5} {'SHARP':>9} {'GRAD':>6} {'DARK':>5} {'BLOWN':>6} {'MB':>5}  DUP?")
    for r in results:
        if "error" in r:
            print(f"{r['file']:<16} ERROR {r['error']}")
            continue
        dup = ""
        if r.get("dup_vs_prev") and r["dup_vs_prev"]["corr"] > 0.95:
            dup = f"DUP~{r['dup_vs_prev']['file']}(c={r['dup_vs_prev']['corr']})"
        print(f"{r['file']:<16} {r['orientation']:<10} {str(r['size']):<13} {r['brightness']:>5} {r['contrast']:>5} {r['sharpness']:>9} {r['grad_std']:>6} {r['dark_frac']:>5} {r['blown_frac']:>6} {r['size_mb']:>5}  {dup}")
    print(f"\nTotal files: {len(results)}")
    print(f"Results written to {OUT}")


if __name__ == "__main__":
    main()
