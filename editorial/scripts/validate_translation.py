#!/usr/bin/env python3
"""Validate the pilot translation segment set.

Checks that defend against the failures that actually occur here:

  * every segment resolves to a real page in the page manifest;
  * every segment names its base text, and a base at 'machine_draft' cannot be published;
  * no original text appears twice (the same paragraph translated twice and counted twice);
  * glossary and annotation references resolve;
  * the Markdown view and the JSON data agree on the segment ids;
  * a demonstration set must say so.
"""

from __future__ import annotations

import argparse
import sys

import _lib


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--strict", action="store_true")
    args = ap.parse_args()
    r = _lib.Report("validate_translation")

    path = _lib.CHAPTER / "translation-segments.json"
    doc = _lib.load(path, r)
    if not isinstance(doc, dict):
        return r.finish()

    _lib.schema_check(doc, _lib.ED / "translation" / "translation-schema.json", "translation", r, args.strict)

    pages = _lib.page_index()
    object_id = doc.get("object_id")
    known_pages = pages.get(object_id, set())
    r.c()
    if not known_pages:
        r.err(f"object {object_id!r} has no pages in the page manifest: segments cannot be anchored")

    bib = _lib.bibliography_ids()
    ann = _lib.annotation_ids()
    terms = _lib.term_ids()
    original_seen: dict[str, str] = {}
    ids: set[str] = set()

    for seg in doc.get("segments", []):
        sid = seg.get("segment_id", "")
        r.c()
        if sid in ids:
            r.err(f"duplicate segment_id {sid}")
        ids.add(sid)
        r.c()
        if not sid.startswith(f"{object_id}-"):
            r.err(f"{sid}: segment id does not begin with the object id")
        page = seg.get("source_page_id")
        r.c()
        if known_pages and page not in known_pages:
            r.err(f"{sid}: source_page_id {page!r} is not in the page manifest for {object_id}")
        r.c()
        if not sid.endswith(f"-{page}-" + sid.rsplit("-", 1)[-1]):
            r.warn(f"{sid}: segment id does not embed its page id ({page}); position by page is harder to check")
        text = seg.get("original_text", "")
        r.c()
        if text in original_seen:
            r.err(f"{sid}: original_text duplicates {original_seen[text]}")
        original_seen[text] = sid
        for ref in seg.get("bibliography_refs", []):
            r.c()
            if ref not in bib:
                r.err(f"{sid}: bibliography reference {ref} does not exist")
        for aid in seg.get("annotation_ids", []):
            r.c()
            if aid not in ann:
                r.err(f"{sid}: annotation {aid} does not exist")
        for gt in seg.get("glossary_terms", []):
            r.c()
            if gt.get("term_id") not in terms:
                r.err(f"{sid}: glossary term {gt.get('term_id')} does not exist")
        r.c()
        if seg.get("uncertainty_status") in {"untranslated", "illegible_source"} and seg.get("chinese_translation"):
            r.err(f"{sid}: status {seg['uncertainty_status']} but a translation is present")
        r.c()
        if seg.get("uncertainty_status") not in {"untranslated", "illegible_source"} and not seg.get("chinese_translation"):
            r.err(f"{sid}: no translation and no untranslated status")
        r.c()
        if seg.get("review_status") in {"editorially_reviewed", "scholarly_reviewed"} and doc.get("quality") == "draft":
            r.err(f"{sid}: segment claims {seg['review_status']} while the set is still 'draft'")

    # base-text rule
    r.c()
    if doc.get("source_text_status") == "machine_draft" and not doc.get("pipeline_demonstration"):
        r.err("published translation resting on a machine draft (translation-policy.md §2)")
    r.c()
    if doc.get("quality") in {"editorially_reviewed", "scholarly_reviewed"} and not doc.get("reviewer"):
        r.err(f"quality {doc['quality']!r} requires a named reviewer")
    r.c()
    if doc.get("pipeline_demonstration") and doc.get("source_text_status") == "catalogue_text":
        r.warn("demonstration set: confirm the scope_statement says it is not a translation of the work")

    # markdown view consistency
    md = _lib.CHAPTER / "translation.md"
    if md.exists():
        text = md.read_text(encoding="utf-8")
        for sid in ids:
            r.c()
            if sid.split("-p")[-1] not in text and sid not in text:
                r.warn(f"{sid}: not visible in translation.md (the prose view may be stale)")

    return r.finish()


if __name__ == "__main__":
    sys.exit(main())
