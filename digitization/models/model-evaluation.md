# Model Evaluation

The tool comparison, separated into what was **verified** and what is **claimed**.

---

## 1. The environment finding, first

Before any comparison: no recognition engine exists on the machine where this phase was built, and
none could be installed. The checks, run 2026-12-10:

| Check | Command | Result |
|---|---|---|
| OCR/HTR binaries | `command -v tesseract kraken ocrmypdf escriptorium` | all `MISSING` |
| PDF rasterisation | `command -v pdftoppm pdfinfo qpdf convert magick` | all `MISSING` |
| Python imaging | `import PIL` | absent, later installed from a mirror |
| XML toolchain | `import lxml` | absent, later installed from a mirror |
| Package manager | `which brew` | absent — `/opt/homebrew` does not exist |
| Network to a model host | `pip install` from a mirror | works for pure-Python wheels; not for compiled engines |

Consequences, stated plainly:

- **No OCR of printed pages** could be run, even on the one reachable object.
- **No HTR** of any manuscript hand could be run.
- Therefore **no machine draft, no CER, no WER, and no tool comparison based on this corpus's own
  pages**. A comparison "verified" against someone else's published benchmarks would be a comparison
  of claims, not of results, and this project does not report claims as results.

What *was* possible, and was done: fetched a real IIIF manifest, fetched three real page images,
computed checksums, measured dimensions, built a 53-page index. That is the pipeline exercised to
the last stage before recognition.

## 2. The comparison table

Ratings: ● suitable, ◐ partly suitable, ○ not suitable, ? unverified in this environment.

| Criterion | Transkribus | eScriptorium | Kraken | Tesseract | OCR-D |
|---|---|---|---|---|---|
| Manuscript hands (HTR) | ● (strong on European vernacular) | ● (with a trained model) | ● (with a trained model) | ○ | ◐ |
| Printed text (OCR) | ● | ◐ | ◐ | ● | ● |
| Local deployment | ○ (platform) | ● | ● | ● | ● |
| Data leaves the machine | **yes, by design** | no | no | no | no |
| Multi-language / multi-script | ● (per-model) | ● | ● (H/T/A supported) | ◐ (per-language model) | ◐ |
| Model training by the project | ● (paid tiers) | ● | ● | ○ | ◐ |
| Batch processing | ● | ● | ● | ● | ● |
| PAGE XML | ● | ● | ● | ◐ (via wrapper) | ● |
| ALTO XML | ● | ● | ◐ | ● | ● |
| TEI output | ● (export) | ◐ (export/tools) | ○ (needs conversion) | ○ | ○ |
| Cost | subscription / credits | hosting + effort | free | free | free |
| **Fit for ARCANA** | high accuracy, **wrong data posture** | **best overall fit** | best for reproducible pipelines | printed books only | later, at scale |

## 3. Selection

**Primary HTR workflow: eScriptorium, self-hosted, with Kraken as the engine.**

Reason: it is the only pairing that is both good at historical hands and keeps the images on the
machine that is allowed to hold them. Every object in the register marks cloud processing as
`unknown`; a platform that uploads by design is therefore not merely a preference question but a
permission one.

**Primary OCR workflow: Tesseract**, for early printed books and typeset pages only. Its known
weaknesses (long s, blackletter, tight leading) are manageable with period models and a human
correction step; its behaviour on manuscript hands is not.

**Fallback: Transkribus**, for cases where a specific model demonstrably outperforms anything
available locally **and** the object has `cloud_processing_permission: allowed`. Those two conditions
have never both been true in this project, and the second one is not expected soon.

**Not adopted: OCR-D.** It is a workflow standard for large-scale library digitization. A project
with three images and zero transcriptions would gain configuration burden and no results.

## 4. What the comparison does not rest on

- **Vendor-published accuracy figures.** They are measured on the vendor's own test sets. A model at
  2% CER on a curated benchmark can be at 15% on a French fifteenth-century hand with heavy
  abbreviation — and both numbers are true.
- **"Supports 100 languages".** Support means a model exists; it does not mean a model exists for
  fifteenth-century Middle French legal-minuscule script.
- **Download counts or community size.** Popularity is a maintenance signal, not an accuracy signal.

## 5. What would make a real comparison possible

1. Five pages transcribed by hand, from the object, at full resolution — the Ground Truth.
2. Full-resolution images, which requires the rights and network access discussed above.
3. Running at least two engines on those pages, on held-out pages only.
4. CER/WER with the comparison modes recorded (`../scripts/calculate_cer_wer.py`).
5. Error profile by category (`../quality-control/error-categories.json`), because "18% CER" tells a
   transcriber nothing, while "abbreviation marks resolved wrongly in 40% of cases" tells them exactly
   where to look.

Steps 3–5 are automated and ready. Steps 1–2 are human and blocked, which is the whole story of this
phase in one sentence.
