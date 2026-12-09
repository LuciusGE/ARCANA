# AI_POLICY

**ARCANA — The Open Digital Library of Esoteric Manuscripts**

Version 1.0 · applies from 2026-12-09

> ARCANA uses machine learning as an instrument, not as an authority. A model can
> read a fourteenth-century abbreviation better than most beginners and can invent
> a plausible Latin word that was never on the page. Both happen in the same
> paragraph. This policy exists to keep the second from entering the record.

---

## 1. Position

AI is permitted, and expected to become central, in the following places. In each
of them it produces **drafts, candidates and indices** — never finished scholarly
output.

| Use | Permitted? | Output status |
|---|---|---|
| OCR of printed or clearly typeset pages | Yes | Machine draft |
| HTR of handwritten pages (Transkribus, eScriptorium, Kraken, TrOCR-class models) | Yes | Machine draft, must be corrected against the image |
| Image pre-processing (deskewing, cropping, contrast, binarisation, page splitting) | Yes | Non-scholarly; may be applied without per-page review |
| Page segmentation and reading-order proposals | Yes | Must be verified by a human |
| Draft literal translation | Yes | Draft; never labelled a translation until reviewed by a competent human |
| Term extraction and candidate glossary building | Yes | Candidates only |
| Subject classification and genre suggestion | Yes | Candidate metadata field `subjects` may be populated from it **only** with `provenance: ai-suggested` |
| Witness comparison / similarity detection to support collation | Yes | Findings must be checked against the witnesses |
| Background research assistance | Yes, with sourcing rules (§5) | Never enters the record as a citable claim without a verifiable source |
| Metadata normalisation (date parsing, language-code mapping, name-form splitting) | Yes | Deterministic-looking output still requires spot checks |
| Generating reconstructed or "missing" text | **No** | Prohibited, see §3 |
| Generating bibliography entries or archival references | **No**, unless verified against the actual item | Prohibited as an unreviewed output |

## 2. Required disclosures

Every manuscript record carries an `ai_assistance` object. Every file derived with
machine help carries a header block. Disclosure is not optional politeness; it is
what makes the difference between a research instrument and an unverifiable claim.

### 2.1 In `metadata.json`

```json
"ai_assistance": {
  "used": true,
  "stages": [
    {
      "stage": "htr",
      "model": "Transkribus HTR model <public model id>",
      "version": "<version or model id as reported by the platform>",
      "date": "2026-11-02",
      "purpose": "initial HTR of fols. 1r–20r",
      "output_location": "transcription/diplomatic.md",
      "human_review": "none | partial | full",
      "reviewer": "GitHub handle or 'unassigned'",
      "notes": "model trained on 16th-c. French hands; performance on this hand not evaluated"
    }
  ]
}
```

Minimum fields per stage: `stage`, `model`, `version`, `date`, `purpose`,
`human_review`. A record with `used: true` and a stage missing any of these is
invalid (`catalog/schema/manuscript.schema.json` enforces the requirement).

### 2.2 In transcribed and translated files

Every text file that contains machine output begins with a status header:

```markdown
<!--
  provenance: machine-draft | machine-draft-human-corrected | human-transcribed
  model: <name, version>
  generated: YYYY-MM-DD
  corrected-by: <GitHub handle or 'none'>
  corrected-on: YYYY-MM-DD
  coverage: <e.g. "fols. 1r–12v only">
  verification: none | spot-checked | fully collated against images
-->
```

Remove this header only when the file is entirely human-transcribed and
human-verified, and say so explicitly instead.

### 2.3 Three-level verification scale

| Level | Meaning | May be presented as |
|---|---|---|
| `none` | Raw machine output, not read by a human | "machine draft, unverified" — never as a transcription |
| `spot-checked` | A sample checked against images; error rate estimated but not measured per page | "machine draft, spot-checked" |
| `fully-collated` | Every line compared against the facsimile by a named reviewer | May be labelled a transcription, with the reviewer credited |

Only `fully-collated` material may be cited as an ARCANA transcription. Any
downstream use of `none` or `spot-checked` text must carry the label.

## 3. Prohibitions

These are hard rules. A pull request that violates them is closed, not revised.

1. **No invented text.** A model must never fill an illegible passage with
   plausible-looking words. Illegibility is recorded as illegibility.
2. **No silent completion.** Lacunae, missing folios and damaged areas are marked,
   never reconstructed, unless a clearly labelled scholarly conjecture is offered —
   and then it is marked as conjecture with its basis.
3. **No fabricated references.** No invented shelfmarks, catalogue numbers, page
   numbers, archival series, article titles, authors, publishers or dates. If a
   source cannot be produced, the claim is removed.
4. **No false attribution of human work.** Machine output must never be labelled
   "transcribed by", "edited by" or "verified by" a person who did not do it.
5. **No silent merging of witnesses.** Text from different manuscripts is never
   blended into one unmarked "original". Divergence belongs in `collation/`.
6. **No unmarked modernisation.** Normalised orthography is presented separately
   from diplomatic transcription, never as a replacement for it.
7. **No AI-generated images presented as manuscript images.** Reconstructions,
   inpainting or generated "restorations" are prohibited in `images/` outright:
   the folder represents the object, not an interpretation of it.
8. **No processing against an institution's prohibition.** Where terms of use
   forbid automated processing or TDM of the institution's images, ARCANA does not
   process them, and the restriction is recorded in `rights.md`.
9. **No model output merged without human review of the merge.** Automated
   formatting, reflow or markup insertion is reviewed like any other edit.

## 4. Marking illegibility and uncertainty

Use a controlled set of markers, consistent with the transcription guidelines
(`documentation/transcription-guidelines.md`):

| Marker | Meaning |
|---|---|
| `[unclear]` | Letters present but not resolvable with confidence |
| `[unclear: 3 words]` | Unresolved run of approximately three words |
| `[illegible]` | Damage, stain, erasure or trim has removed the text |
| `[lacuna]` | Physical loss of material (missing leaf, hole, cut) |
| `[supplied]` | Editorial addition not present in the manuscript, justified in a note |
| `[conspectus]` | Text inferred from a parallel witness, with the witness named |
| `⟨…⟩` | Scribal correction or supralinear insertion, per TEI `<add>`/`<corr>` |
| `[…]` with `sic` | Reproduced error, retained and flagged |

`[unclear]` is a legitimate scholarly finding. A model's confident guess is not.

## 5. Sourcing rules for AI-assisted research

When AI is used to suggest historical context, terminology, or bibliography:

- every factual claim that enters the record needs a **verifiable source** — a
  shelfmark, a page, a DOI, a catalogue URL — checked by a human;
- model output is never cited as a source, and "an AI assistant reports that…" is
  not an acceptable citation in ARCANA;
- where a claim cannot be sourced, it is either removed or explicitly framed as an
  open question in `research/`, attributed to no one;
- bibliographic suggestions are recorded as **candidates** in
  `research/bibliography/` with a `status: unverified` field until checked against
  the item itself.

## 6. Model provenance register

ARCANA maintains a project-level register of models used, so a reader can tell
what produced a given text years later. Manuscript-level `ai_assistance` stages
reference entries here.

| ID | Model / platform | Version | Used for | First recorded | Notes |
|---|---|---|---|---|---|
| `m-transkribus-htr` | Transkribus | *to be recorded per model* | HTR of French and Latin hands | — | Public models only until a project model is trained |
| `m-escriptorium` | eScriptorium (open source) | *per deployment* | HTR/OCR, segmentation | — | Self-hosted option; keeps images off third-party servers |
| `m-kraken` | Kraken | *per release* | OCR/HTR | — | Requires a project-trained model to be useful here |
| `m-tesseract` | Tesseract | *per release* | Printed text only | — | Not suitable for manuscript hands |
| `m-llm-assist` | Large language model assistant | recorded per use | Drafting project documentation, metadata normalisation proposals | 2026-12-09 | Never used on manuscript text; see disclosure register §6.1 |

### 6.1 Disclosure register

Records of AI assistance in the project itself, as distinct from manuscript
processing.

| Date | Scope | Model | Human review | Notes |
|---|---|---|---|---|
| 2026-12-09 | Drafting and editing of the v0.1.0 repository documentation and schema scaffolding (README, policies, guidelines, JSON Schema, validator) | DeepSeek-V4.1-Flash via an AI assistant runtime | Maintainer review, revision and acceptance | No manuscript text, transcription, translation or metadata assertion was generated by the model; the pilot record reproduces catalogue data supplied by the maintainer. Model identity is recorded as reported by the runtime. |

Future entries are appended; earlier entries are never rewritten.

## 7. Quality control for machine output

1. **Character error rate (CER) is measured, not assumed.** For any HTR run
   covering more than two folios, a sample of at least two full pages is compared
   against the images and a CER is recorded in the transcription header.
2. **Systematic error patterns are logged.** If the model consistently misreads a
   particular abbreviation or minim sequence, that is recorded, because it tells
   the next reviewer where to look.
3. **Two independent passes beat one confident pass.** For difficult hands, a
   second model or a second human pass is preferred over extended editing of a
   single draft.
4. **Corrections are attributable.** Who corrected what, and when, is recorded per
   file, so a later reader can distinguish the model's first guess from the
   scholar's final word.

## 8. What ARCANA will not claim

- That machine transcription is equivalent to human transcription.
- That a machine translation of a technical ritual text is reliable without a
  specialist reader. Terminology in this corpus is unstable, regionally variable
  and frequently invented by the scribe.
- That an AI-assisted edition has been "verified" because a model reported high
  confidence. Confidence scores are model-internal and are not evidence.
- That the absence of an `ai_assistance` record means no AI was used. It means the
  record is incomplete, and that is treated as a defect.

---

*Questions about this policy: open a `general-proposal` issue. Changes to
prohibitions in §3 require maintainer approval and a changelog entry.*
