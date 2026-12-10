# editorial/annotations/

`annotations.json` holds the annotation records; `annotation-schema.json` validates one record;
`annotation-categories.json` defines the eight categories; `annotation-template.md` is the blank form.

## The rule

A note is attached to a **place** (`page_id`, and `segment_id` unless it concerns the page as a whole)
and carries at least one `source_references` entry. A historical claim without a source is a defect,
and `validate_annotations.py` fails on it.

## Current state

Four notes, all on the pilot's demonstration segments (BnF's catalogue description). None on a
manuscript page, because no manuscript page carries a text.

| id | category | certainty | subject |
|---|---|---|---|
| ANN-000001 | linguistic | probable | *clavicule*: little key, or collarbone? |
| ANN-000002 | historical | strongly_supported | the manuscript is a French translation of a Latin text |
| ANN-000003 | place | verified | the *Département des Manuscrits* and the *Français* series |
| ANN-000004 | textual | probable | the ellipsis in the title is the cataloguer's truncation |
