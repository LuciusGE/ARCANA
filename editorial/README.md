# editorial/

Phase IV: the scholarly layer. Translation, annotation, terminology, collation, and the knowledge
graph — on top of the digital objects and page indexes built in Phase III.

## What this folder is for

`digitization/` answers *what is on the page*. This folder answers *what it means, in what words,
and how it relates to everything else* — and it does so with a provenance requirement on every
sentence it publishes.

## Read this first

| Document | Why it matters |
|---|---|
| `PHASE4_PLAN.md` | What Phase IV set out to do, and what the audit found before any of it began |
| `EDITORIAL_POLICY.md` | The spine: evidence, uncertainty, attribution, and what may never be published |
| `policies/translation-policy.md` | The three translation types and the readiness gate that decides whether a base text exists |
| `reports/readiness-report.md` | **The audit result: 0 works ready for scholarly translation** |

## The finding that shapes everything else

Phase III produced page indexes and one real acquisition, but **no transcription**:

| Measure | Value |
|---|---|
| Digital objects registered | 13 |
| Pages indexed | 205 |
| Pages visually inspected | 5 |
| Pages with machine-readable text | **0** |
| Human-corrected pages | **0** |
| Works at translation readiness A or B | **0 of 20** |

A translation needs a base text. There is none. So Phase IV builds the machinery, populates the
terminology and knowledge layers with what can actually be verified, and demonstrates the whole
translation pipeline **once** — on the only verified text in the repository that is not a
manuscript page: BnF's own catalogue description of the pilot, quoted verbatim from the delivered
PDF.

That demonstration is labelled for what it is: `translations/zh-Hans/` in the pilot record, marked
`pipeline_demonstration`, **not** a translation of the *Clavicula Salomonis*.

## Structure

| Path | Holds |
|---|---|
| `policies/` | Seven standards: translation, annotation, collation, terminology, citation, transparency, quality control |
| `translation/` | Translation schema, template, review template |
| `annotations/` | Annotation schema, category list, template |
| `collation/` | Witness and variant schemas, methodology, template |
| `glossary/` | The historical terminology base: terms, relations, multilingual index |
| `knowledge-graph/` | Entities, relations, and a SKOS/Turtle export |
| `references/` | Bibliography database and the source register for this phase |
| `reports/` | Generated: readiness, translation, annotation, collation, terminology |
| `scripts/` | Validators and the report generator, with a shared library |

## The one sentence a reader should leave with

**Nothing in this folder is a finished scholarly edition, and the files say so at the top of each
one** — by status field, by readiness letter, by `certainty` value, and by the `review_status` that
CI refuses to let anyone upgrade automatically.
