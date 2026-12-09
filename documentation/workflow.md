# Workflow

The pipeline from "a manuscript exists" to "a preserved, citable record". Thirteen stages,
each with a gate. A record may stop at any gate and remain a legitimate published record —
most of ARCANA's records will stop early, and that is the design, not a failure.

---

## The pipeline

```
 ① Identify ──► ② Rights ──► ③ Acquire ──► ④ Image QC ──► ⑤ Segment ──► ⑥ OCR/HTR
                                                                              │
 ⑬ Preserve ◄── ⑫ Publish ◄── ⑪ Annotate ◄── ⑩ Collate ◄── ⑨ Translate ◄── ⑧ Normalise
                                                              ▲               │
                                                              └─── ⑦ Diplomatic
```

### ① Identify the object

**Input:** a lead — a citation, a catalogue entry, a mention in the literature.
**Output:** institution, collection, shelfmark, and a persistent identifier or URL.

Gate: **can a third party find this object from what is written down?** If not, the
record is not ready. A shelfmark with the wrong spacing, or a title that matches nothing
in the institution's catalogue, is not an identification.

Record: `metadata.json` fields `institution`, `collection`, `shelfmark`, `ark`,
`source_url`.

### ② Rights review

**Input:** the identification.
**Output:** a seven-layer determination in `rights.md`, with evidence and dates.

Gate: **is each layer determined, or explicitly marked unknown?** An unresolved layer
blocks the material in that layer, not the record.

This gate is passed by *recording* the position, not by resolving it. A metadata-only
record is a complete, publishable outcome. It is also the default.

### ③ Acquire the images

**Input:** an identification and a rights position that permits acquisition.
**Output:** image files, or a decision to work from the institution's viewer.

Gate: **were the access conditions respected?** Documented API, documented rate limits,
no circumvention, no automated harvesting that the terms forbid.

Preferred order: IIIF manifest by reference → institutional API → on-site photography →
purchased reproduction. Local copies only where the work genuinely requires them.

### ④ Image quality control

**Input:** acquired images.
**Output:** a QC record per image set.

Gate: **are the images adequate for the intended operation?** Check:

- resolution (≥300 ppi at 1:1 for transcription);
- completeness (no missing pages, no duplicated pages);
- colour (not binarised, if ink differentiation matters);
- full page including margins and gutter;
- legibility of the smallest features you intend to transcribe;
- no unauthorised retouching, cropping or watermark removal.

A binarised access copy is adequate for reading a title and inadequate for diplomatic
transcription. Saying so is part of the gate.

### ⑤ Segmentation and page ordering

**Input:** images.
**Output:** an ordered sequence with page or folio numbers.

Gate: **does the sequence match the object?** Reconcile the institution's numbering with
what is on the page: original foliation, later pencilled numbering, catchwords, quire
signatures. Discrepancies are recorded, not silently resolved.

This is the stage where "142 pages" becomes "142 pages, numbered in a system we can now
cite". Until it is done, page references are not reproducible.

### ⑥ OCR / HTR

**Input:** ordered images.
**Output:** a machine draft, with full provenance.

Gate: **is the model's output labelled?** Model, version, date, purpose, coverage and
review level, per `AI_POLICY.md` §2. Nothing at this stage is a transcription.

For a manuscript hand, this stage is optional and often premature. Transcribing a sample
by hand first produces a reference standard against which HTR can be measured.

### ⑦ Diplomatic transcription

**Input:** images and, optionally, a machine draft.
**Output:** `transcription/diplomatic.md` — faithful to the page.

Gate: **does every line correspond to a line on the page, with page boundaries marked
and uncertainties flagged?** See `transcription-guidelines.md`.

This is the stage that costs the most and cannot be automated. Everything downstream
inherits its accuracy and its errors.

### ⑧ Normalised transcription

**Input:** the diplomatic transcription.
**Output:** `transcription/normalized.md` — derived, never a replacement.

Gate: **can every normalisation be reversed against the diplomatic text?** If not, the
normalised text has become a different document, and the difference is undeclared.

### ⑨ Translation

**Input:** the diplomatic (or normalised) transcription, named by version.
**Output:** `translations/<lang>/` — with translator, reviewer and coverage.

Gate: **has a competent reviewer checked it against the source text?** Machine translation
alone never passes this gate.

### ⑩ Collation

**Input:** this transcription and at least one other witness or edition.
**Output:** `collation/` — witness list, sigla, apparatus.

Gate: **are the witnesses identified by shelfmark, and is any modern edition's apparatus
declared?** Borrowing an editor's sigla or stemma without attribution fails this gate
(`RIGHTS_POLICY.md` rule 3).

### ⑪ Annotation

**Input:** transcribed and reviewed text.
**Output:** `annotations/` — notes keyed to page and line.

Gate: **is every factual claim sourced, and every inference marked as inference?**

### ⑫ Publication

**Input:** reviewed text.
**Output:** a pull request that passes CI and review.

Gate: **CI passes, a second reader has signed off the text, and the rights record still
permits publication of what is being published.** Rights determinations expire; a review
that was correct in 2026 may not be correct in 2029.

### ⑬ Preservation

**Input:** merged material.
**Output:** a versioned release with notes.

Gate: **is the material usable without ARCANA's tooling, and does the release note say
what changed?** Markdown and JSON now; TEI and IIIF as they are added. Checksums for
externally stored files.

---

## Where the pipeline usually stops

Honest distribution, based on what this corpus actually permits:

| Stage | Typical outcome |
|---|---|
| ② Rights | Most records stop here, as metadata-only. This is normal. |
| ⑦ Diplomatic | Records that proceed stop here for years. Transcription is slow and unfunded. |
| ⑨ Translation | Rare, and each one is a small event. |
| ⑩ Collation | Rarer still; needs multiple witnesses read in full. |

A project that claims otherwise is either not checking its rights or not reading its
manuscripts.

## Roles at each stage

| Stage | Performed by | Reviewed by |
|---|---|---|
| ① Identify | Contributor | Maintainer |
| ② Rights | Rights Reviewer (currently the maintainer) | — |
| ③ Acquire | Contributor | Rights Reviewer |
| ④ Image QC | Contributor | Maintainer |
| ⑤ Segmentation | Contributor | Maintainer |
| ⑥ OCR/HTR | Anyone with the tool | Contributor who uses the output |
| ⑦ Diplomatic | Contributor | Second reader, named |
| ⑧ Normalised | Contributor | Second reader |
| ⑨ Translation | Translator | Language-competent reviewer |
| ⑩ Collation | Contributor | Second reader |
| ⑪ Annotation | Contributor | Maintainer |
| ⑫ Publish | Maintainer (merge) | CI + reviewer |
| ⑬ Preserve | Maintainer | — |

## Automation: what is and is not automated

**Automated** (`.github/workflows/validate-metadata.yml`): JSON syntax, schema validation,
required fields, ID uniqueness, rights-status vocabulary, presence of `rights.md`,
index/record consistency.

**Not automated, deliberately:**

- harvesting library websites;
- downloading images;
- generating translations;
- judging whether a transcription is faithful.

These are the parts that require a person who can see the page. Automating them would
produce volume, not accuracy, and the failure mode of this project is a large corpus that
nobody can trust.
