# editorial/knowledge-graph/

`entities.json` (62) · `relations.json` (56) · `entities.schema.json` · `relations.schema.json` ·
`concepts.ttl` (SKOS export of the glossary) · `graph-methodology.md`.

## What is here

| Entity type | Count | Note |
|---|---|---|
| works | 20 | the existing ARCANA Work IDs, not renumbered |
| manuscripts/objects | 13 | ids equal the rights register's `object_id` |
| institutions | 8 | holding bodies, as recorded in the catalogues read |
| persons | 7 | **including one legendary figure, marked as such** |
| traditions | 4 | ARCANA's working classification, not self-designations |
| concepts | 6 | linked to glossary terms |
| places | 4 | |

## Three rules the validator enforces

1. **No `owl:sameAs`.** Unverified identity is not asserted anywhere in this graph.
2. **`related_to` must be `editorial_classification`.** Similarity is not descent, and the graph says so.
3. **`authored_by` and `traditionally_attributed_to` are never interchanged.** Solomon is the target of
   the second predicate for three works and of the first for none; the validator fails if that changes.

## What the graph does not contain

- No relation established from semantic similarity by a model.
- No entity without a bibliography entry.
- No person's dates inferred from an attribution.
- No row for a work's "influence" — there is no evidence for any such edge, so there is no such edge.

The much larger source for future edges is `digitization/` and the transcription layer: once pages are
transcribed, `attested_in`, `mentions` and `depicts` relations become checkable rather than provisional.
