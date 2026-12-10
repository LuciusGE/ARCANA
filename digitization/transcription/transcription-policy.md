# Transcription Policy

ARCANA Transcription Standard, version 1.0. Four layers, strict promotion rules, and a header
discipline that makes every file self-describing.

---

## 1. Layer 1 — Machine draft

**Definition.** Verbatim output of an OCR or HTR engine, with no human correction.

**Required header fields:** provenance `machine-draft`; model id (from `../models/model-register.json`),
model version, engine, processing date, parameters, image source (object id + page ids), coverage,
whether the output is reproducible.

**What it may be used for:** assessing an engine; producing a first pass for a human to correct;
comparing engines on held-out pages.

**What it may not be called:** a transcription. Not in a README, not in an issue, not in a citation,
not in a commit message.

**Where it lives:** `transcription/machine-draft/`, one file per page range, never merged into the
diplomatic file.

## 2. Layer 2 — Diplomatic transcription

**Definition.** A human transcription that reproduces what is on the page: spelling, abbreviations
(marked, not expanded silently), word division, capitalisation, line breaks, punctuation, scribal
corrections, marginalia, and page boundaries.

**Required header fields:** provenance `human-transcribed`; transcriber; date; coverage in pages;
numbering convention (folio or page); verification level.

**Promotion from layer 1** requires, for every page: a human compared the draft to the image and
recorded the changes. Partial comparison does not promote the file — it creates a mixed file, which
must be labelled `machine-draft-human-corrected` and is still not layer 2.

**Detail:** `diplomatic-transcription.md`.

## 3. Layer 3 — Normalized transcription

**Definition.** A derived text in which abbreviations are expanded, word division regularised and
punctuation supplied, according to rules stated in the file.

**Required header fields:** provenance `derived-normalized`; the diplomatic file it derives from
(with commit or date); the normalisation policy applied; coverage.

**Hard constraint:** every normalisation must be reversible against layer 2. The diplomatic file is
never overwritten; the normalised file is a sibling.

**Detail:** `normalization-policy.md`.

## 4. Layer 4 — Verified transcription

**Definition.** A diplomatic transcription whose every page has been compared to the image by a
named reviewer, with a correction log, a second-pass check and a quality report.

**Required:** transcriber, reviewer, dates, correction log, quality report reference, coverage.

**Entry conditions (all of them):**

1. full coverage of the stated page range, no gaps;
2. correction log with one entry per change, including the machine output where relevant;
3. second-pass check by a reader other than the transcriber, covering at least 20% of pages and all
   pages containing `[unclear]` or `[supplied]`;
4. quality report filed in `../quality-control/evaluation-reports/`;
5. uncertainty markers present where the page is difficult — a difficult page with no markers is
   treated as unreviewed, not as clean.

**`scholarly_reviewed`** is a further step: a reader with the relevant language or palaeographic
competence has checked the text. Only then may the record say so, and only with that person named.

## 5. What may never be promoted, and by whom

| Claim | Requires | Enforced by |
|---|---|---|
| `machine_draft` → `machine_reviewed` | A human inspected for gross defects | Object manifest + log entry |
| → `human_corrected` | Page-by-page correction, named transcriber | Correction log |
| → `human_verified` | Reviewer ≠ transcriber, quality report | `validate_manifest.py` |
| → `scholarly_reviewed` | Named specialist | Governance review |

**No script may set `human_verified`.** CI rejects the status without a named reviewer and a filed
report. This is the one rule in the whole pipeline that cannot be worked around by a clever commit.

## 6. Headers

Every text file begins with a header block:

```markdown
<!--
layer: machine_draft | diplomatic | normalized | verified
provenance: machine-draft | machine-draft-human-corrected | human-transcribed | derived-normalized
object_id: bsb-clm30010
pages: p0001-p0012              (required; never omit)
model: MODEL-0002 v1.3          (machine layers only)
generated: 2026-12-10
transcriber: <handle>           (layers 2-4)
reviewer: <handle or 'none'>    (layer 4)
corrections: quality/correction-log.csv   (layer 4)
verification: none | spot-checked | fully-collated
reproducible: yes | no | not-applicable
-->
```

A file without this header is **uncitable**, and `validate_manifest.py` treats a page claimed as
transcribed without a corresponding file as an error rather than a gap.

## 7. Coverage and honesty about it

- Coverage is stated in pages, always, in the header and in the manifest.
- A file covering 3 of 53 pages is a legitimate contribution.
- A file that says "complete" while covering 3 pages is a defect, and the only reason the project
  records coverage at all.
- Where a page cannot be transcribed — damaged, illegible, missing, or lacking a right to publish —
  it is recorded as such. **The aggregate of page states, not a completion percentage, is the
  deliverable.**

## 8. Languages and scripts

- Mixed-language pages are transcribed in the script they are written in. Nothing is transliterated
  into Latin letters "for consistency".
- Hebrew and Arabic are transcribed in logical order; the RTL display problem is a rendering issue
  and must not be solved by reversing characters in the file.
- A page whose language is undetermined is marked `und`, not guessed.
- Sigilla, characters and diagrams that are not linguistic are described, not encoded as text
  (`../../documentation/transcription-guidelines.md` §3.3).

## 9. Relationship to the previous phases

This policy implements `../../AI_POLICY.md` §2–3 and `../../documentation/transcription-guidelines.md`
for the Phase III pipeline. Where they differ, the root policies govern and this file is corrected.
