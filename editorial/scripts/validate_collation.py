#!/usr/bin/env python3
"""Validate the witness registry and variant records.

The decisive rule: a variant requires two witnesses transcribed at human_corrected or
better. A registry of twenty witnesses and zero transcriptions must produce zero
variants, and this script fails if it does not.
"""

from __future__ import annotations

import argparse
import sys

import _lib


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--strict", action="store_true")
    args = ap.parse_args()
    r = _lib.Report("validate_collation")

    wit_doc = _lib.load(_lib.ED / "collation" / "witnesses.json", r)
    var_doc = _lib.load(_lib.ED / "collation" / "variants.json", r)
    if not isinstance(wit_doc, dict) or not isinstance(var_doc, dict):
        return r.finish()
    _lib.schema_check(wit_doc, _lib.ED / "collation" / "witness-schema.json", "witnesses", r, args.strict)
    _lib.schema_check(var_doc, _lib.ED / "collation" / "variant-schema.json", "variants", r, args.strict)

    witnesses = wit_doc.get("witnesses", [])
    r.c()
    if wit_doc.get("witness_count") != len(witnesses):
        r.err("witness_count disagrees with witnesses[]")

    ids: set[str] = set()
    by_work: dict[str, list[dict]] = {}
    for w in witnesses:
        wid = w.get("witness_id")
        r.c()
        if wid in ids:
            r.err(f"duplicate witness_id {wid}")
        ids.add(wid)
        by_work.setdefault(w.get("work_id"), []).append(w)
        r.c()
        if w.get("source_status") == "official_catalogue" and not w.get("source_url"):
            r.warn(f"{wid}: official catalogue source without a URL")
        r.c()
        if w.get("certainty") == "verified" and w.get("source_status") == "third_party_list":
            r.err(f"{wid}: cannot be 'verified' on a third-party list alone")

    usable = {k: [w for w in v if w.get("transcription_status") in {"human_corrected", "human_verified"}]
              for k, v in by_work.items()}
    for work, ws in by_work.items():
        r.c()
        if len(usable.get(work, [])) < 2:
            r.warn(f"{work}: {len(ws)} witness(es) registered, {len(usable.get(work, []))} transcribed — collation not possible")

    variants = var_doc.get("variants", [])
    r.c()
    if var_doc.get("variant_count") != len(variants):
        r.err("variant_count disagrees with variants[]")
    for v in variants:
        r.c()
        transcribed = [w for w in usable.get(v.get("work_id"), []) if w["witness_id"] in v.get("witness_ids", [])]
        if len(transcribed) < 2:
            r.err(f"{v.get('variant_id')}: cites {len(transcribed)} transcribed witness(es); two are required (collation-policy.md §2)")
        r.c()
        if len(v.get("readings", [])) < 2:
            r.err(f"{v.get('variant_id')}: fewer than two readings")

    if not variants:
        r.warn("no variants recorded, correctly: no work has two transcribed witnesses")

    return r.finish()


if __name__ == "__main__":
    sys.exit(main())
