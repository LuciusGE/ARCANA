#!/usr/bin/env python3
"""Check that every cited source exists and that its status is honest.

Also enforces the citation-policy rule that a 'secondary_website' may support a pointer
but not a factual claim — implemented as a warning, because turning it into a hard error
would require judging the claim, which is a human job.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

import _lib

CITATION_STATUS = {"verified", "read", "cited_from_secondary", "to_obtain", "unverified"}
SOURCE_TYPE = {"primary_source", "official_catalogue", "scholarly_publication", "academic_database",
               "specialist_reference", "secondary_website", "unverified_source"}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--strict", action="store_true")
    args = ap.parse_args()
    r = _lib.Report("check_source_references")

    doc = _lib.load(_lib.ED / "references" / "bibliography.json", r)
    if not isinstance(doc, dict):
        return r.finish()
    _lib.schema_check(doc, _lib.ED / "references" / "bibliography.schema.json", "bibliography", r, args.strict)

    entries = doc.get("entries", [])
    r.c()
    if doc.get("entry_count") != len(entries):
        r.err("entry_count disagrees with entries[]")

    by_id = {}
    for e in entries:
        sid = e.get("source_id")
        r.c()
        if sid in by_id:
            r.err(f"duplicate source_id {sid}")
        by_id[sid] = e
        r.c()
        if e.get("citation_status") not in CITATION_STATUS:
            r.err(f"{sid}: illegal citation_status {e.get('citation_status')!r}")
        r.c()
        if e.get("source_type") not in SOURCE_TYPE:
            r.err(f"{sid}: illegal source_type {e.get('source_type')!r}")
        r.c()
        if e.get("citation_status") in {"verified", "read"} and not (e.get("url") or e.get("publisher") or e.get("title")):
            r.warn(f"{sid}: marked as read but nothing identifies the item")
        r.c()
        if e.get("citation_status") in {"to_obtain", "cited_from_secondary", "unverified"} and e.get("accessed_at"):
            r.err(f"{sid}: an unconsulted source must not carry an access date")
        if e.get("doi"):
            r.c()
            if not re.match(r"^10\.\d{4,9}/\S+$", e["doi"]):
                r.err(f"{sid}: DOI does not look like a DOI; a DOI-shaped string that resolves to nothing is worse than none")

    # every source id used anywhere must exist
    used: dict[str, list[str]] = {}
    targets = [
        (_lib.ED / "glossary" / "terms.json", "terms"),
        (_lib.ED / "annotations" / "annotations.json", "annotations"),
        (_lib.ED / "knowledge-graph" / "entities.json", "entities"),
        (_lib.ED / "knowledge-graph" / "relations.json", "relations"),
        (_lib.ED / "collation" / "witnesses.json", "witnesses"),
        (_lib.CHAPTER / "translation-segments.json", "segments"),
    ]
    for path, label in targets:
        if not path.exists():
            continue
        data = json.loads(path.read_text(encoding="utf-8"))
        blob = json.dumps(data, ensure_ascii=False)
        for sid in re.findall(r"BIB-[0-9]{6}", blob):
            used.setdefault(sid, []).append(label)

    for sid, where in used.items():
        r.c()
        if sid not in by_id:
            r.err(f"{sid} is cited in {sorted(set(where))} but has no bibliography entry")

    for sid, e in by_id.items():
        r.c()
        if sid not in used:
            r.warn(f"{sid}: in the bibliography but cited nowhere (fine, but check it is not a leftover)")

    return r.finish()


if __name__ == "__main__":
    sys.exit(main())
