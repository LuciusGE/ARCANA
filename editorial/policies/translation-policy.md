# Translation Policy

Three translation types, one readiness gate, and a strict account of what a translation may claim.

---

## 1. Purpose

ARCANA translates so that a reader who cannot read the original can **study the text** — not so that
it can be enjoyed smoothly. Fluency is a means to intelligibility, never a value in itself.

## 2. Readiness gate

A text may serve as a translation base only when **all** of the following hold:

| Condition | Checked in |
|---|---|
| The specific object is identified (institution, shelfmark, resolving id) | `rights/register/`, `digitization/manifests/` |
| Source and rights are recorded for that object | `rights/register/rights-register.json` |
| Text-to-page correspondence exists (every segment carries a page id) | `digitization/manifests/page-manifest.json` |
| Transcription is at least `human_corrected` — page-by-page, by a named transcriber | object manifest |
| Unreadable passages are marked, not filled | transcription file header |
| Abbreviations, special characters and lacunae are preserved | transcription |
| No other witness has been silently spliced in | transcription header + collation |

**`machine_draft_only` may never be a base for a published translation.** It may be a base for a
labelled demonstration, which is what the pilot's `zh-Hans/` folder is.

Grades:

| Grade | Meaning |
|---|---|
| `A` | Ready for scholarly translation |
| `B` | Ready with localized cautions (a few marked ambiguities) |
| `C` | Transcription not yet adequate |
| `D` | Rights or source blocked |
| `E` | No usable digital text |

## 3. Three types of translation

**3.1 Faithful scholarly translation** — the default and the only type that may be cited as ARCANA's
translation. Preserves meaning, paragraph structure, chapter order and the logic between concepts. It
does not add historical explanation, does not delete repetition, does not smooth awkward syntax, and
does not resolve ambiguity into a single sense.

**3.2 Annotated translation** — a faithful translation plus numbered notes, each anchored to a
segment id. Notes follow `annotation-policy.md`; a note without a source is a defect.

**3.3 Reading translation** — optional, lowest priority. May improve modern readability, may not
alter meaning. Any explanatory addition is marked as the editor's, never as the text's.

## 4. Workflow

```
verified transcription (named, dated)
  → segmentation and structure analysis
  → term identification against editorial/glossary/
  → glossary decisions recorded per segment
  → machine draft translation (labelled)
  → segment-by-segment comparison to the source
  → terminology unification
  → human revision
  → second-pass check
  → annotation
  → TEI encoding
  → review sign-off
```

Skipping a step is allowed only where the output says the step was skipped.

## 5. What every segment must record

| Field | Note |
|---|---|
| `segment_id` | Stable, derived from the real page index (`<OBJECT>-p0037-s02`), never from an assumed folio |
| `source_page_id` | Must exist in the page manifest |
| `original_text` | Verbatim from the transcription, including uncertainty markers |
| `original_language` / `script` | ISO codes from `catalog/languages.json` |
| `chinese_translation` | Or `null` with status `untranslated` |
| `translation_type` | `faithful` / `annotated` / `reading` |
| `uncertainty_status` | One of the six values below |
| `ai_model`, `ai_date` | Required if a draft was machine-produced |
| `translator_or_editor`, `review_status` | Required for anything above `draft` |
| `glossary_terms` | Term ids used, with the sense applied |
| `bibliography_refs` | Source ids supporting any editorial decision in the segment |

A segment that cannot be tied to a page is not published.

## 6. Uncertainty

```
certain_translation      the source is clear and the rendering is not contested
probable_translation     the source is clear; the rendering is the best of several
ambiguous_translation    the source admits more than one sense; the alternatives are recorded
editorial_interpretation the source is unclear and the rendering is the editor's reading
untranslated             no translation is offered; the original stands, with a reason
illegible_source         the source text is itself unreadable at this point
```

`ambiguous_translation` is a legitimate output and the honest one for most technical vocabulary in
this corpus. A translation containing no `ambiguous_` or `editorial_` segments across a long ritual
text is either very easy or not being examined.

## 7. Historical terminology

Each contested term is entered in `../glossary/` with: original form, etymology, period usage, modern
renderings, the sense in this manuscript, scholarly disagreement, ARCANA's current rendering, and the
reason for it. The glossary is **consulted, not applied automatically**: a term's sense can differ
between two pages of the same manuscript, and the translator records the divergence rather than
hiding it behind a mechanical substitution.

## 8. What may not be done

- Translating from an image instead of a transcription.
- Expanding an abbreviation and translating the expansion while the diplomatic text shows doubt.
- Deleting repetition, contradiction or solecism.
- Importing modern occult vocabulary (`sigil` as a technology, `energy`, `entity`, `spell`) where the
  source has no such term.
- Merging witnesses.
- Marking a machine draft as reviewed, or a single-reviewer text as `scholarly_reviewed`.

## 9. Licensing of translations

ARCANA's own translations are published under CC BY 4.0 **only where** the base text's rights allow
derivative publication. For an object at `institution-terms` (the BnF pilot), that means the source
mention is carried on the translation, and commercial reuse of the translation follows the source's
restriction, not CC BY's permissions (`../RIGHTS_POLICY.md` rule 9).
