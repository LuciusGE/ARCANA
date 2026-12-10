#!/usr/bin/env python3
"""Inspect image files: dimensions, mode, format, DPI, byte size, checksum, and duplicates.

Requires Pillow (``pip install Pillow``). Without Pillow the script exits with a
clear message rather than a traceback, because a missing dependency is not the
same as a corrupt file and must not be recorded as one.

What it measures, and why each matters:

  width/height      the delivered pixels, which may be smaller than the canvas
                    advertised in a IIIF manifest if a size-restricted request
                    was made
  mode/format       RGB JPEG vs 1-bit TIFF changes what a later step can see;
                    a binarised copy has already lost ink differentiation
  dpi               only when the file declares it; absence is recorded as null
                    rather than assumed from the pixel count
  sha256            of the bytes as received
  average hash      an 8x8 perceptual hash, for duplicate detection across
                    pages (front matter photographed twice is common)

Quality is *not* assigned from these numbers. They describe the file; whether a
page is legible is a human judgement recorded in the page manifest.

Usage:
    python3 inspect_images.py <path>... [--json OUT] [--thumb-max 1200]

Input:  one or more image files or directories
Output: a JSON list on stdout (or to --json), one record per file
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

SUFFIXES = {".jpg", ".jpeg", ".png", ".tif", ".tiff", ".jp2", ".bmp", ".webp", ".gif"}


def average_hash(image) -> str:
    """64-bit perceptual hash as hex; Hamming distance 0 means visually identical."""
    small = image.convert("L").resize((8, 8))
    pixels = list(small.tobytes())  # L mode yields one byte per pixel
    mean = sum(pixels) / len(pixels)
    bits = "".join("1" if p > mean else "0" for p in pixels)
    return f"{int(bits, 2):016x}"


def collect(paths: list[Path]) -> list[Path]:
    files: list[Path] = []
    for path in paths:
        if path.is_dir():
            files.extend(
                p for p in sorted(path.rglob("*")) if p.suffix.lower() in SUFFIXES and p.is_file()
            )
        elif path.suffix.lower() in SUFFIXES and path.is_file():
            files.append(path)
    return files


def main() -> int:
    parser = argparse.ArgumentParser(description="Inspect image files.")
    parser.add_argument("paths", nargs="+", type=Path)
    parser.add_argument("--json", type=Path, help="write JSON here instead of stdout")
    args = parser.parse_args()

    try:
        from PIL import Image, UnidentifiedImageError  # noqa: PLC0415
    except ImportError:
        print(
            "Pillow is required: pip install Pillow\n"
            "No file was inspected. This is a missing dependency, not a file defect.",
            file=sys.stderr,
        )
        return 2

    files = collect(args.paths)
    if not files:
        print("no image files found", file=sys.stderr)
        return 1

    records = []
    for path in files:
        record = {"file": str(path), "name": path.name}
        try:
            data = path.read_bytes()
            record["bytes"] = len(data)
            record["sha256"] = hashlib.sha256(data).hexdigest()
            with Image.open(path) as image:
                image.load()
                record.update(
                    {
                        "readable": True,
                        "width": image.width,
                        "height": image.height,
                        "mode": image.mode,
                        "format": image.format,
                        "dpi": list(image.info["dpi"]) if "dpi" in image.info else None,
                        "average_hash": average_hash(image),
                    }
                )
        except UnidentifiedImageError:
            record.update({"readable": False, "error": "not a recognised image format"})
        except Exception as exc:  # noqa: BLE001 - every defect must be reported, not raised
            record.update({"readable": False, "error": f"{type(exc).__name__}: {exc}"})
        records.append(record)

    # Duplicate detection: identical perceptual hashes.
    by_hash: dict[str, list[str]] = {}
    for record in records:
        if record.get("average_hash"):
            by_hash.setdefault(record["average_hash"], []).append(record["name"])
    duplicates = [names for names in by_hash.values() if len(names) > 1]
    for record in records:
        record["duplicate_of"] = next(
            (sorted(names)[0] for names in duplicates if record["name"] in names and sorted(names)[0] != record["name"]),
            None,
        )

    payload = {
        "checked": len(records),
        "unreadable": sum(1 for r in records if not r.get("readable")),
        "duplicate_groups": duplicates,
        "files": records,
    }
    text = json.dumps(payload, indent=2, ensure_ascii=False)
    if args.json:
        args.json.parent.mkdir(parents=True, exist_ok=True)
        args.json.write_text(text + "\n", encoding="utf-8")
        print(
            f"inspected {len(records)} file(s): {payload['unreadable']} unreadable, "
            f"{len(duplicates)} duplicate group(s) -> {args.json}"
        )
    else:
        print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
