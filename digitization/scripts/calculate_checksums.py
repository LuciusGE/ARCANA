#!/usr/bin/env python3
"""Compute SHA-256 checksums for local files and emit a checksum manifest.

Standard library only. The output format is the widely used "hash  path" form
consumed by ``sha256sum -c``, so the file can be verified with standard tools
even if this script is lost.

Usage:
    python3 calculate_checksums.py <path>... [--out FILE] [--relative-to DIR]
    python3 calculate_checksums.py /tmp/arcana-work --out digitization/manifests/checksums.sha256

Notes:
  * Directories are walked recursively; hidden files are skipped.
  * The digests are of the bytes on disk, never of a re-encoded copy. If a file
    was converted, its checksum describes the converted file, not the source.
  * This script never modifies or normalises a file.
"""

from __future__ import annotations

import argparse
import hashlib
import sys
from pathlib import Path

CHUNK = 1024 * 1024


def iter_files(paths: list[Path]) -> list[Path]:
    found: list[Path] = []
    for path in paths:
        if path.is_dir():
            found.extend(
                p for p in sorted(path.rglob("*")) if p.is_file() and not p.name.startswith(".")
            )
        elif path.is_file():
            found.append(path)
        else:
            print(f"warning: {path} does not exist", file=sys.stderr)
    return found


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(CHUNK), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> int:
    parser = argparse.ArgumentParser(description="Compute SHA-256 checksums for files.")
    parser.add_argument("paths", nargs="+", type=Path, help="files or directories")
    parser.add_argument("--out", type=Path, help="write to this file instead of stdout")
    parser.add_argument(
        "--relative-to",
        type=Path,
        default=None,
        help="print paths relative to this directory (default: as given)",
    )
    args = parser.parse_args()

    files = iter_files(args.paths)
    if not files:
        print("no files found", file=sys.stderr)
        return 1

    lines: list[str] = []
    for path in files:
        label = path
        if args.relative_to:
            try:
                label = path.resolve().relative_to(args.relative_to.resolve())
            except ValueError:
                label = path
        lines.append(f"{sha256(path)}  {label}")

    text = "\n".join(lines) + "\n"
    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(text, encoding="utf-8")
        print(f"wrote {len(lines)} checksum(s) to {args.out}")
    else:
        sys.stdout.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
