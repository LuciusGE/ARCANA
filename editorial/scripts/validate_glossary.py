#!/usr/bin/env python3
"""Validate the historical terminology base and its SKOS export.

Two rules matter most: no two preferred labels in the same language on one concept, and
no term without a bibliography entry — including terms whose entry is 'to_obtain'.
"""

from __future__ import annotations

import argparse
import re
import sys

import _lib


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--strict", action="store_true")
    args = ap.parse_args()
    r = _lib.Report("validate_glossary")

    doc = _lib.load(_lib.ED / "glossary" / "terms.json", r)
    if not isinstance(doc, dict):
        return r.finish()
    _lib.schema_check(doc, _lib.ED / "glossary" / "terms.schema.json", "terms", r, args.strict)

    bib = _lib.bibliography_ids()
    terms = doc.get("terms", [])
    r.c()
    if doc.get("term_count") != len(terms):
        r.err(f"term_count {doc.get('term_count')} != {len(terms)} terms")

    ids: set[str] = set()
    labels_by_lang: dict[str, dict[str, str]] = {}
    for t in terms:
        tid = t.get("term_id")
        r.c()
        if tid in ids:
            r.err(f"duplicate term_id {tid}")
        ids.add(tid)
        r.c()
        if not re.match(r"^TERM-[0-9]{6}$", str(tid)):
            r.err(f"{tid}: id does not match TERM-nnnnnn")
        r.c()
        if t.get("original_form") == t.get("term_id"):
            r.err(f"{tid}: the original form must not be the identifier")
        for ref in t.get("bibliography", []):
            r.c()
            if ref not in bib:
                r.err(f"{tid}: bibliography reference {ref} does not exist")
        for lang_field, tag in (("chinese_preferred_label", "zh-Hans"), ("english_preferred_label", "en")):
            label = t.get(lang_field)
            if not label:
                continue
            r.c()
            slot = labels_by_lang.setdefault(f"{tag}:{t.get('original_language')}", {})
            if label in slot and slot[label] != tid:
                r.err(f"{tid}: preferred label {label!r} in {tag} is already used by {slot[label]} "
                      "for the same source language")
            slot[label] = tid
        r.c()
        if t.get("certainty") == "verified" and t.get("review_status") != "reviewed":
            r.warn(f"{tid}: certainty 'verified' but review_status {t.get('review_status')!r}")
        for rel in t.get("related_terms", []):
            r.c()
            if rel not in ids and rel != tid:
                r.warn(f"{tid}: related term {rel} not defined (forward references are allowed while seeding)")

    rel_doc = _lib.load(_lib.ED / "glossary" / "term-relations.json", r)
    if isinstance(rel_doc, dict):
        for rel in rel_doc.get("relations", []):
            r.c()
            if rel.get("term_id") not in ids or rel.get("related_term_id") not in ids:
                r.err(f"term-relations: {rel.get('term_id')} ↔ {rel.get('related_term_id')} references an unknown term")

    ttl = _lib.ED / "knowledge-graph" / "concepts.ttl"
    if ttl.exists():
        text = ttl.read_text(encoding="utf-8")
        for prefix in ("@prefix skos:", "@prefix dcterms:", "skos:Concept", "skos:inScheme"):
            r.c()
            if prefix not in text:
                r.err(f"concepts.ttl: missing {prefix}")
        # one prefLabel per language per concept
        blocks = text.split("a skos:Concept ;")
        for block in blocks[1:]:
            subject = block.split("\n")[0].strip()
            for tag in re.findall(r"skos:prefLabel \"[^\"]+\"@([A-Za-z-]+)", block):
                pass
            per_lang: dict[str, int] = {}
            for tag in re.findall(r"skos:prefLabel \"[^\"]+\"@([A-Za-z-]+)", block):
                per_lang[tag] = per_lang.get(tag, 0) + 1
            r.c()
            if any(v > 1 for v in per_lang.values()):
                r.err(f"concepts.ttl: more than one preferred label in one language for {subject[:40]}")
    else:
        r.err("concepts.ttl: missing")

    return r.finish()


if __name__ == "__main__":
    sys.exit(main())
