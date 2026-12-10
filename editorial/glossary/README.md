# editorial/glossary/

The historical terminology base. `terms.json` (20 seed terms) · `terms.schema.json` ·
`term-relations.json` (13 conceptual links) · `multilingual-index.csv` (generated view) ·
`terminology-review.md` (the open questions).

## Why this is the project's longest-lived asset

Objects, transcriptions and translations will be redone. A term record, once it records what a word
meant where it is attested, keeps its value across all of them.

## The two rules that keep it from rotting

1. **Empty is allowed, invented is not.** Six terms have no Chinese label where none is established;
   the field is `null` and the record says why.
2. **The glossary advises, it does not substitute.** A translator consults the entry and records the
   sense applied on the segment. Find-and-replace across a ritual text is not translation.

## Coverage today

| Measure | Value |
|---|---|
| Terms | 20 |
| With Chinese label | 20 (all working renderings, revisable) |
| `strongly_supported` | 2 |
| `probable` | 12 |
| `conjectural` | 6 |
| `verified` | 0 — no lexicographic source has been read yet |

The six `conjectural` entries are exactly those whose definition depends on a dictionary the project
has not consulted (Du Cange, Lewis & Short, recorded as `to_obtain`). They are labelled rather than
presented as settled.
