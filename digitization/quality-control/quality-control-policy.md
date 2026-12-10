# Quality Control Policy

Measurement, comparison modes, sampling, and the five statuses a page can hold.

---

## 1. The two rates

```
CER = (substitutions + insertions + deletions) / characters in the ground truth
WER = the same, computed over whitespace-delimited tokens
```

Both require a **ground truth**: pages transcribed by a human from the image. There is no substitute
for it, and no way to compute either rate without one.

An engine's own confidence score is **not** an error rate. It is a model-internal number that
measures agreement with itself.

## 2. Comparison modes are part of the number

Every CER is quoted with the modes used:

| Mode | Default | Effect |
|---|---|---|
| Unicode NFC | **on** | Two byte sequences that are the same character compare equal |
| Case sensitivity | sensitive | `A` ≠ `a` |
| Punctuation | sensitive | `,` counts as a character |
| Space collapsing | off | Multiple spaces count |
| Abbreviation expansion | never | An expanded abbreviation is an error in a diplomatic comparison |

Looser modes exist to explain a difference, not to flatter a result. When a looser mode is used, both
figures appear in the report: the strict one and the loose one. A report with one figure and no
modes is not a measurement.

**The transcription text is never altered to improve a score.** A normalised comparison copy may be
derived, but it is a separate object and says so.

## 3. Provisional bands

Preliminary operating guidance for planning, not academic thresholds:

| CER | Reading |
|---|---|
| ≤ 5% | suitable for the human correction workflow |
| 5–10% | heavy correction required; estimate double the page time |
| 10–20% | change the model or the preprocessing |
| > 20% | do not batch; the engine is mis-matched to the material |

These bands assume Latin-script printed text or a well-supported hand. For a difficult hand, an
unfamiliar script, or a damaged page, the bands shift and the shift is argued in the report — a 12%
CER on a fifteenth-century heavily-abbreviated page may be a good result.

**No CER, however low, promotes a text to `human_verified`.** Verification is a human act
(`../transcription/transcription-policy.md` §4).

## 4. Layout quality

Character accuracy on wrongly-ordered lines is meaningless: if the reading order is wrong, the text is
wrong even when every character is right. Checked separately:

| Aspect | Check |
|---|---|
| Region detection | Every text block on the page found, none invented |
| Line segmentation | One line per line; no merge across a gutter, no split mid-word |
| Reading order | Correct for the layout type (single column, double column, circular, tabular) |
| Margins | Marginalia captured as separate regions, not appended to the last line |
| Figures and sigilla | Captured as figure regions, not transcribed as garbage |

## 5. Sampling

- **Held-out pages only.** Pages used to tune a model or its parameters may not be used to evaluate
  it. This is the data-leakage rule, and it is the reason a "98% accurate" model sometimes collapses
  on the next manuscript.
- **Stratified, chosen before seeing output.** Include the clearest page, the hardest page, one page
  per hand, and at least one page with a figure or table.
- **Minimum two full pages** for any rate that will be quoted; more for a claim that will be
  published.
- **Re-sample after correction.** Correcting forty places can introduce new errors in the corrected
  passages.

## 6. The five statuses

| Status | Entry condition | May be described as |
|---|---|---|
| `machine_draft` | Engine output exists | "machine draft, unverified" |
| `machine_reviewed` | A human checked for gross defects (missing lines, garbage runs) but did not correct | "machine draft, reviewed for gross errors" |
| `human_corrected` | Page-by-page comparison and correction; correction log exists | "corrected transcription" |
| `human_verified` | Correction complete + second-pass check + quality report + named reviewer | "transcription" |
| `scholarly_reviewed` | Additionally checked by someone with the relevant language or palaeographic competence | "transcription, reviewed" |

CI enforces the last two: `validate_manifest.py` rejects `human_verified` without a named reviewer,
and `validate_catalog.py` rejects a manuscript claiming verification without a review record.

## 7. The correction log

One row per change: page id, line id, machine output, corrected text, error category (from
`error-categories.json`), reason, reviewer, timestamp.

The log is not bureaucracy. It is how a model's weakness is discovered: six hundred corrections of
the same abbreviation mark tell you the model does not know that mark, which tells the next reviewer
where to look on every page.

Corrections are never compacted or deleted to save space. A log that has been tidied is a log that
has been falsified.

## 8. Reporting

Each evaluation produces `evaluation-reports/<object-id>-<date>-<model-id>.json` containing:
object and page range, ground-truth description and how it was produced, model id and parameters,
CER and WER with modes, error distribution by category, layout findings, and the author of the
evaluation.

A report that gives a percentage and nothing else is not filed.
