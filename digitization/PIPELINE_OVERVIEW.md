# Pipeline Overview

From source discovery to a published TEI file. Twelve stages, each with a gate, an output and a
record. A stage that is skipped is a defect, not an optimisation.

---

## The flow

```
 S0  Discover ─────► identify a specific object (institution + shelfmark + resolving id)
      │
 S1  Rights gate ──► register row exists; acts for S2..S10 are allowed/conditional
      │                 └─ unknown ⇒ STOP. Object stays `rights_pending`.
 S2  Acquire manifest ──► fetch IIIF manifest / PDF, record URL + date + HTTP status
      │
 S3  Acquire files ─► download (whole or sampled), record every request URI
      │
 S4  Checksum + verify ─► SHA-256 per file; confirm bytes match what was fetched
      │
 S5  Inspect ──────► dimensions, mode, DPI, aspect, legibility, blank/duplicate detection
      │
 S6  Page index ───► sequence ↔ institutional label ↔ ARCANA page id ↔ canvas id
      │
 S7  Preprocess ───► derivatives only, never replacing the source
      │
 S8  Layout ───────► regions, lines, reading order → PAGE XML / ALTO
      │
 S9  Recognize ────► OCR/HTR → machine draft, with model provenance
      │
 S10 Evaluate ─────► CER/WER against Ground Truth on held-out pages
      │
 S11 Human review ─► page-by-page correction + correction log
      │
 S12 Structure ────► diplomatic / normalized / TEI-XML
      │
 S13 Publish ──────► only if publication acts are cleared in the register
```

Stages S8–S11 require a recognition engine. In the current environment S9 is unreachable for every
object (see `../models/model-evaluation.md` §1); the pipeline records the block rather than
pretending the stage passed.

## Stage table

| # | Stage | Input | Output | Gate | Record |
|---|---|---|---|---|---|
| S0 | Discover | catalogue, literature, lead | `object_id` + resolving URL | Object identified by institution + shelfmark | `acquisition/source-register.json` |
| S1 | Rights gate | `object_id` | permission for each act | No `unknown` for the acts needed | `rights/register/rights-register.json` |
| S2 | Acquire manifest | manifest URL | manifest JSON (kept out of git if large) | `online_access_status` | `logs/acquisition/` |
| S3 | Acquire files | image/PDF URLs | source files in external store | `download_permission` | `acquisition/acquisition-log.csv` |
| S4 | Checksum | files | SHA-256 list | Bytes match the request | `manifests/checksums.sha256` |
| S5 | Inspect | files | per-page image metrics | Every page inspected | `manifests/page-manifest.json` |
| S6 | Page index | manifest + files | three-way page mapping | Counts reconciled or discrepancy recorded | `manifests/page-manifest.json` |
| S7 | Preprocess | source files | derivatives | A measured defect justifies it | `image-processing/processing-parameters.json` |
| S8 | Layout | derivatives | PAGE XML | Regions and reading order verified | `layout/` (per object) |
| S9 | Recognize | layout + model | machine draft | Model registered; permission for the act | `transcription/machine-draft/` |
| S10 | Evaluate | draft + Ground Truth | CER/WER report | Held-out pages only; no leakage | `quality-control/evaluation-reports/` |
| S11 | Human review | draft + images | corrected text + log | Reviewer named, page range stated | `quality/` (per object) |
| S12 | Structure | corrected text | diplomatic / normalized / TEI | TEI validates | `transcription/` (per object) |
| S13 | Publish | structured text | committed files | Publication acts cleared | register + `CHANGELOG.md` |

## State machine

Every object carries exactly one pipeline state. Transitions are earned, not assigned.

```
discovered
   │  rights row created
   ▼
rights_pending ──► rights_blocked        (act refused, or permission requested)
   │  acts cleared for acquisition
   ▼
ready_for_acquisition
   │  files fetched
   ▼
acquired
   │  checksums + inspection done
   ▼
image_verified
   │  page index reconciled, derivatives made
   ▼
prepared
   │  pilot pages under test
   ▼
pilot_processing
   │  machine output exists
   ▼
machine_transcribed
   │  human comparison started
   ▼
human_review
   │  page-by-page correction done
   ▼
human_corrected
   │  second pass + quality report
   ▼
human_verified
   │  publication cleared
   ▼
published ──► archived

  any state ──► failed   (with a reason, never silently)
```

**Illegal transitions, enforced by `scripts/validate_manifest.py`:**

- `acquired` without a file whose checksum is recorded
- `image_verified` without a page manifest entry per page
- `machine_transcribed` without a model id and a run log
- `human_corrected` without a named reviewer
- `human_verified` without a quality report and a second-pass record
- `published` while any publication act is `unknown`

## Where the pipeline currently stops for each object

| Object | Stops at | Why |
|---|---|---|
| `bnf-fr14783` | S2 | `gallica.bnf.fr` returns HTTP 403; register row is `unknown` for download |
| `bsb-clm30010` | S9 | S2–S7 completed on a 3-page sample; no recognition engine available |
| All other 11 registered objects | S2 | Object page unread or blocked; no permission for download |
| 8 works without an object | S0 | No specific digital object identified |

The dashboard in `../STATUS_DASHBOARD.md` is generated from the manifests and cannot disagree with
this table without CI noticing.

## Reproducibility contract

A machine draft is reproducible if, and only if, the record contains: the object id, the exact
request URIs used to fetch the images, the model id and version from the register, the parameters
from `image-processing/processing-parameters.json`, and the date. Where any of these is missing,
the draft is marked `not_reproducible` in its header. This is the difference between a research
instrument and an anecdote.
