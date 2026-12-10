#!/usr/bin/env python3
"""Validate annotation records.

The rule this enforces hardest: a historical claim without a source is a defect, and a
'disputed' certainty must show both positions.
"""

from __future__ import annotations

import argparse
import sys

import _lib


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--strict", action="store_true")
    args = ap.parse_args()
    r = _lib.Report("validate_annotations")

    doc = _lib.load(_lib.ED / "annotations" / "annotations.json", r)
    if not isinstance(doc, dict):
        return r.finish()
    # The schema describes one annotation; the file is a set, so each record is checked.
    for item in doc.get("annotations", []):
        _lib.schema_check(item, _lib.ED / "annotations" / "annotation-schema.json", "annotation", r, args.strict)

    bib = _lib.bibliography_ids()
    pages = _lib.page_index()
    seen: set[str] = set()

    for a in doc.get("annotations", []):
        aid = a.get("annotation_id")
        r.c()
        if aid in seen:
            r.err(f"duplicate annotation_id {aid}")
        seen.add(aid)
        obj = a.get("object_id")
        r.c()
        if pages and a.get("page_id") not in pages.get(obj, set()):
            r.err(f"{aid}: page_id {a.get('page_id')!r} not in the page manifest for {obj}")
        r.c()
        if not a.get("source_references"):
            r.err(f"{aid}: no source_references (annotation-policy.md §3)")
        for ref in a.get("source_references", []):
            r.c()
            if ref not in bib:
                r.err(f"{aid}: source {ref} does not exist in the bibliography")
        r.c()
        if a.get("certainty") == "verified" and a.get("category") == "historical":
            r.warn(f"{aid}: 'verified' on a historical claim — confirm it is about something inspectable")
        r.c()
        if a.get("certainty") == "disputed" and not a.get("disputed_positions"):
            r.err(f"{aid}: certainty 'disputed' without disputed_positions")
        r.c()
        if a.get("review_status") == "reviewed" and not a.get("author"):
            r.err(f"{aid}: reviewed without an author")
        r.c()
        claims = a.get("historical_claims") or []
        if claims and a.get("certainty") in {"conjectural", "unknown"}:
            r.warn(f"{aid}: {len(claims)} historical claim(s) at certainty {a['certainty']!r}")

    return r.finish()


if __name__ == "__main__":
    sys.exit(main())
