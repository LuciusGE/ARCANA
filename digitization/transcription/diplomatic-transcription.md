# Diplomatic Transcription

Layer 2 in detail. The conventions themselves live in
`../../documentation/transcription-guidelines.md`; this file covers what is specific to the Phase III
pipeline and to moving from a machine draft to a diplomatic text.

---

## 1. What this layer is for

A diplomatic transcription exists so that a reader can see **what the manuscript says**, not what a
modern editor thinks it means. Everything a later phase does — normalisation, translation,
collation, annotation — is built on it, and inherits its accuracy or its errors.

## 2. The eight things preserved

Spelling · abbreviation (marked) · word division · capitalisation · line breaks · punctuation ·
scribal interventions · page boundaries.

If a transcription does not preserve one of these, it is a normalised text that forgot to say so.

## 3. From machine draft to diplomatic text

A draft becomes a diplomatic text only when a human has, **for every page in the stated range**:

1. opened the image beside the text;
2. corrected characters, words and line breaks;
3. marked every unresolved reading;
4. recorded the changes in the correction log;
5. confirmed the page boundaries are in the right place.

Partial work does not promote the file. It produces a file labelled
`machine-draft-human-corrected`, which is a legitimate intermediate artefact and is **not** layer 2.

## 4. Abbreviations

- The manuscript's mark is transcribed as it stands, with the expansion bracketed:
  `p[er]`, `q[ui]`, `[con]secratio`.
- An ambiguous expansion is written `p[er/ar]` and annotated, not resolved by preference.
- A suspension whose resolution is inferred is marked, and the inference is recorded in the
  editorial note.
- **No silent expansion.** A diplomatic text with fully expanded abbreviations and no markers is a
  normalised text wearing the wrong header.

## 5. Uncertainty

The five markers (`[unclear]`, `[illegible]`, `[lacuna]`, `[supplied]`, `[conspectus]`) are defined in
`../../documentation/transcription-guidelines.md` §3.3. Three rules that matter more than the
definitions:

1. **`[unclear]` is a finding, not a failure.** A difficult page without it is suspicious.
2. **`[supplied]` requires a justification** in the editorial note, every time.
3. **Never let an engine's confidence fill a gap.** Model output is not evidence about what is on
   the page.

## 6. Layout

- One heading per page, in delivered order, no pages skipped inside the covered range.
- Numbering convention declared in the header: `folio` (`fol. 12v`) or `page` (`p. 37`).
- Where the institution's numbering differs from the manuscript's own foliation, both are recorded:
  `### fol. 12v (institution: p. 24)`.
- Line breaks preserved. Where line breaks are structurally meaningless (a prose page with even
  leading), the header says so rather than pretending they are absent.

## 7. What belongs outside the transcription

| Content | Where it goes |
|---|---|
| Editorial reasoning | `annotations/` |
| Alternative readings from other witnesses | `collation/` |
| Normalised spellings | `normalized/` |
| Translation | `translations/` |
| Description of a diagram or sigillum | `annotations/`, with the page reference |
| A plausible reconstruction of a lost passage | Nowhere, unless `[supplied]` with a stated basis |

## 8. Status of this file

No diplomatic transcription exists for any object. The two candidate texts in `manuscripts/` —
`diplomatic.md` for the BnF pilot — contain conventions and an empty container, and say so in their
first line. That is deliberate: an empty container is honest, a plausible-looking sample is not.

## 9. The test of a diplomatic text

One question, asked of any page: **could a reader with the image in front of them reconstruct the
page from this text, including where it is uncertain?** If the answer is no because the text is too
sparse, it is a draft. If the answer is no because the text is too confident, it is worse than a
draft.
