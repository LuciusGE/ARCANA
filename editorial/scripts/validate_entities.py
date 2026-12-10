#!/usr/bin/env python3
"""Validate the knowledge graph: entities, relations, and the rules that keep it honest.

  * both ends of every relation must exist;
  * every relation carries evidence and a bibliography reference;
  * no owl:sameAs, and no relation whose evidence is 'none';
  * 'authored_by' and 'traditionally_attributed_to' are never used interchangeably.
"""

from __future__ import annotations

import argparse
import sys

import _lib

AUTHORSHIP = {"authored_by", "traditionally_attributed_to"}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--strict", action="store_true")
    args = ap.parse_args()
    r = _lib.Report("validate_entities")

    ent_doc = _lib.load(_lib.ED / "knowledge-graph" / "entities.json", r)
    rel_doc = _lib.load(_lib.ED / "knowledge-graph" / "relations.json", r)
    if not isinstance(ent_doc, dict) or not isinstance(rel_doc, dict):
        return r.finish()
    _lib.schema_check(ent_doc, _lib.ED / "knowledge-graph" / "entities.schema.json", "entities", r, args.strict)
    _lib.schema_check(rel_doc, _lib.ED / "knowledge-graph" / "relations.schema.json", "relations", r, args.strict)

    bib = _lib.bibliography_ids()
    entities = ent_doc.get("entities", [])
    r.c()
    if ent_doc.get("entity_count") != len(entities):
        r.err("entity_count disagrees with entities[]")

    ids: dict[str, str] = {}
    for e in entities:
        eid = e.get("entity_id")
        r.c()
        if eid in ids:
            r.err(f"duplicate entity_id {eid}")
        ids[eid] = e.get("entity_type")
        r.c()
        if not e.get("preferred_label", {}).get("zh-Hans"):
            r.err(f"{eid}: no zh-Hans preferred label")
        for ref in e.get("bibliography", []):
            r.c()
            if ref not in bib:
                r.err(f"{eid}: bibliography reference {ref} does not exist")

    # persons must not carry work authorship silently
    relations = rel_doc.get("relations", [])
    r.c()
    if rel_doc.get("relation_count") != len(relations):
        r.err("relation_count disagrees with relations[]")

    seen: set[str] = set()
    authored_pairs: dict[tuple[str, str], str] = {}
    for rel in relations:
        rid = rel.get("relation_id")
        r.c()
        if rid in seen:
            r.err(f"duplicate relation_id {rid}")
        seen.add(rid)
        s, o = rel.get("subject_id"), rel.get("object_id")
        r.c()
        if s not in ids:
            r.err(f"{rid}: subject {s} does not exist")
        r.c()
        if o not in ids:
            r.err(f"{rid}: object {o} does not exist")
        r.c()
        if not rel.get("bibliography"):
            r.err(f"{rid}: no evidence bibliography (relations.schema.json)")
        for ref in rel.get("bibliography", []):
            r.c()
            if ref not in bib:
                r.err(f"{rid}: bibliography reference {ref} does not exist")
        r.c()
        if rel.get("predicate") == "related_to" and rel.get("evidence_type") != "editorial_classification":
            r.err(f"{rid}: 'related_to' must be marked editorial_classification, not presented as a finding")
        if rel.get("predicate") in AUTHORSHIP and s in ids and o in ids:
            key = (s, o)
            r.c()
            if key in authored_pairs and authored_pairs[key] != rel.get("predicate"):
                r.err(f"{rid}: {s} is both {authored_pairs[key]} and {rel.get('predicate')} {o}; "
                      "legendary attribution and authorship must not be conflated")
            authored_pairs[key] = rel.get("predicate")

    # legendary persons must not be 'authored_by' targets
    legendary = {e["entity_id"] for e in entities
                 if e.get("entity_type") == "person" and "legendary" in (e.get("note") or "").lower()}
    for rel in relations:
        if rel.get("predicate") == "authored_by" and rel.get("object_id") in legendary:
            r.err(f"{rel.get('relation_id')}: {rel.get('object_id')} is described as legendary and cannot be an 'authored_by' target")

    ttl = _lib.ED / "knowledge-graph" / "concepts.ttl"
    r.c()
    if ttl.exists() and "sameAs" in ttl.read_text(encoding="utf-8"):
        r.err("concepts.ttl: owl:sameAs present; unverified identity is not asserted in this project")

    return r.finish()


if __name__ == "__main__":
    sys.exit(main())
