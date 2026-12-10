# Phase IV Plan

Written after the audit, not before it. The plan the brief asked for and the plan the data supports
are not the same document, and this one is the second.

---

## 1. What the audit found

| Item | State on 2026-12-10 |
|---|---|
| Digital objects with a rights row | 13 |
| Pages indexed from manifests | 205 (152 BnF PDF + 53 BSB IIIF) |
| Pages whose image was actually inspected | 5 |
| Machine drafts | **0** |
| Diplomatic transcriptions | **0** |
| Human-corrected or verified text | **0** |
| CER/WER measurements | **0** (no ground truth, no engine) |
| Works ready for scholarly translation (grade A) | **0** |
| Works blocked by absence of text (grade E) | 12 |
| Works blocked by rights or source (grade D) | 8 |

The audit is in `reports/readiness-report.md`, generated from `catalog/core-20/core-20.json` and the
digitization manifests, so it cannot disagree with them.

## 2. What this means for the brief

The brief's Phase IV sequence assumes a transcribed text to translate, annotate and collate. That
assumption does not hold. Three consequences, taken as constraints rather than excuses:

1. **No manuscript translation can be produced.** Translating from a page image by eye, without a
   transcription, would produce a text that cannot be checked against anything — precisely the
   artefact `AI_POLICY.md` §3 and the brief's own prohibitions forbid.
2. **The machinery can still be built and must be built now**, because it is what makes the first
   real translation possible the day a transcription exists.
3. **The pipeline must be demonstrated on something real**, or "it works" is an untested claim.

## 3. What was actually delivered

| # | Item | State |
|---|---|---|
| 1 | Readiness audit, twenty works | **done**, generated |
| 2 | Seven editorial policies | **done** |
| 3 | Schemas: translation, annotation, terminology, witness, variant, entities, relations, bibliography | **done** |
| 4 | Glossary: terms with etymology, labels, certainty, sources | **done** (seed, 24 terms) |
| 5 | Knowledge graph: entities, relations, SKOS export | **done** (60 entities, 70 relations) |
| 6 | Bibliography with source grading | **done**, every entry status-flagged |
| 7 | Translation pipeline demonstration | **done** on BnF's catalogue description — 4 segments, full artifact set |
| 8 | Annotation records | **done** for the demonstration segments only |
| 9 | Collation framework | **done**; witness registry populated, **no collation run** (no second transcribed witness) |
| 10 | Scripts and CI | **done**, eight tools, one workflow |
| 11 | Manuscript translation of Français 14783 | **not done, and not possible yet** |

## 4. The unblock list, in order

1. **A transcription.** Either install an OCR/HTR engine on a machine that can (`kraken` +
   eScriptorium), or transcribe five pages by hand. Nothing downstream moves without this.
2. **Higher-resolution images.** 1024 px is ~72 dpi. Request the archival images through the IIIF
   image service, or the paid high-definition channel BnF names in its own statement
   (`utilisation.commerciale@bnf.fr`, per the reuse statement point 7). Without this, a diplomatic
   transcription is a transcription of a JPEG, not of a manuscript.
3. **A second reader.** `human_verified` requires a reviewer who is not the transcriber; the role
   is vacant. One person cannot certify their own text.
4. **A second transcribed witness** for any collation beyond a single-witness record. Currently no
   work has two transcribed witnesses, so `collation_status` is `witnesses_identified` across the
   board and no variants are recorded.

## 5. What Phase IV deliberately did not do

- It did not translate a manuscript from images.
- It did not create empty glossary entries to fill a table.
- It did not invent a second witness to produce "variants".
- It did not label any draft as reviewed, and CI now refuses to let anyone try.
- It did not import modern occultist readings of the terms it defines; the glossary records what the
  sources say and marks the rest `conjectural` or leaves it out.

## 6. Definition of done for Phase V

A single work, with: a human-verified transcription of at least one complete quire; a faithful
Chinese translation of that same range; a glossary of at least thirty terms attested in that range;
annotation with sources on every historical claim; and a second witness transcribed far enough to
support at least one collation table. One work done properly beats twenty stubbed.
