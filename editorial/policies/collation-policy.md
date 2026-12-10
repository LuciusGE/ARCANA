# Collation Policy

Transcription, collation and critical edition are three different things. This document keeps them
apart, and states when collation is impossible.

---

## 1. Three operations, not one

| Operation | Input | Output | Question answered |
|---|---|---|---|
| **Transcription** | one witness, its images | a text of that witness | "what does this copy say?" |
| **Collation** | two or more transcribed witnesses | a list of differences at defined points | "where do they disagree?" |
| **Critical edition** | transcriptions + an editorial principle | a constituted text with apparatus | "what text, on what grounds?" |

A collation is not an edition. An edition is not a transcription. A project that produces one and
labels it another publishes an argument as if it were a document.

## 2. Prerequisites — and the current verdict

Before collation, **all** of:

1. two or more witnesses identified by institution and shelfmark;
2. each witness transcribed, at least `human_corrected`, by a named transcriber;
3. a stated alignment basis (which passages are compared, and why);
4. segment ids that resolve to pages in both witnesses.

**Current verdict: no collation can be run.** No work in ARCANA has two transcribed witnesses, and no
work has even one. `collation_status` is therefore `witnesses_identified` at best —
`single_witness_only` where a single object exists, `not_investigated` where none does.

**Where a work has one usable witness, the status is `single_witness_transcription` and no variants
are recorded.** Inventing a second reading to fill an apparatus is the specific falsification this
policy exists to prevent.

## 3. Witness registry

| Field | Note |
|---|---|
| `witness_id` | `WIT-000001`, stable |
| `work_id` | The text it transmits |
| `institution`, `shelfmark` | Institution's own form |
| `object_id` | Null when no digital object exists |
| `date`, `language`, `document_type` | As established, with certainty |
| `transcription_status` | Needed for collation: must be `human_corrected` or better |
| `relation_to_other_witnesses` | `unrelated`, `copy_of`, `derived_from`, `same_tradition`, `unknown` |
| `bibliography` | Where the identification comes from |
| `certainty` | Of the identification, not of the text |

## 4. Variant types

```
orthographic_variant   morphology_variant   lexical_variant   syntactic_variant
omission               addition             transposition     scribal_correction
abbreviation_difference                     translation_difference
layout_difference      symbol_difference    uncertain_reading
```

Each variant records: `variant_id`, witnesses, segment ids, the readings verbatim, the type, an
editorial note, bibliography, confidence, reviewer.

## 5. Machine assistance, and its limits

Alignment, diffing and candidate-variant detection may be automated. **Every candidate is a
hypothesis** until a human checks it against both images. Three specific traps:

1. **An OCR error is not a variant.** A machine misreading of `c` as `t` produces a difference that
   no manuscript contains. Where a witness is machine-drafted, its differences are not variants.
2. **A normalisation artefact is not a variant.** Comparing an unnormalised text against a normalised
   one manufactures hundreds of orthographic "variants".
3. **A structural difference is not an omission.** A quire out of order, or a chapter numbered
   differently, is a codicological fact, not a deleted passage.

## 6. TEI apparatus

When a collation is published, it uses TEI-P5: `<listWit>`, `<witness>`, `<app>`, `<lem>`, `<rdg>`
with `@wit`, and `<note>` for editorial reasoning. The **base text must be declared** and the
principle of emendation stated in the TEI header.

Two things may not be done: reconstructing a "lost original" from two witnesses, and asserting a
stemma on the strength of a handful of shared readings. A genealogy needs systematic variation, not a
sample.

## 7. States

```
not_investigated → witnesses_identified → multiple_texts_available
   → collation_in_progress → collation_reviewed
   → critical_edition_draft → critical_edition_published
single_witness_only   (a terminal state, not a failure)
```

## 8. Current state

| Work | Witnesses known | Transcribed | Collation possible |
|---|---|---|---|
| ARCANA-001 | 1 object in hand + catalogue leads | 0 | no |
| ARCANA-006 | 9 named in a third-party list | 0 | no |
| ARCANA-014 | 2 printings (1487, 1494) | 0 | no |
| ARCANA-015 | 2 objects (1563, 1568) | 0 | no |
| All others | 0–2 leads | 0 | no |

No variant is recorded anywhere in this repository, and `editorial/collation/` contains a witness
registry and a methodology, not a collation.
