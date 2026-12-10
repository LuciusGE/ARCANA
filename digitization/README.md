# digitization/

The bulk digitization and AI-assisted transcription infrastructure. Phase III.

This folder is the **processing layer**: it takes a rights-cleared digital object, acquires and
indexes its pages, runs machine recognition, and produces transcriptions with an auditable
provenance trail. It does not decide whether an object may be processed — that decision is made
in `../rights/`, and this layer cannot override it.

## The one rule that governs everything here

```
rights/register  ──►  digitization  ──►  manuscripts/<id>/transcription/
   (may I?)            (do it, and        (what was produced,
                        record how)        and how good it is)
```

An object whose register row says `unknown` for the act you are about to perform **does not enter
this pipeline**. There is no override, no "just for testing", and no "we will fix the rights
later". `RIGHTS_POLICY.md` rule 6 is the reason: the order of operations matters, and a
retrospective rights review of a corpus you have already downloaded is how projects acquire
liabilities.

## Structure

| Path | Purpose |
|---|---|
| `DIGITIZATION_POLICY.md` | The binding policy: what may be processed, stored, published, and how state is recorded |
| `PIPELINE_OVERVIEW.md` | The stages, from source discovery to published TEI, with the gate at each |
| `STATUS_DASHBOARD.md` | Generated overview of all 20 Phase I works and their objects |
| `acquisition/` | How files are obtained, from whom, under what conditions; the source register and acquisition log |
| `manifests/` | The authoritative object and page manifests, plus the checksum file |
| `image-processing/` | Preprocessing policy and the parameter set actually used |
| `transcription/` | The four-layer transcription standard and the normalization policy |
| `models/` | Model register (every model that touched a file) and the tool evaluation |
| `quality-control/` | CER/WER policy, error taxonomy, evaluation reports |
| `logs/` | Append-only run logs, one per stage |
| `reports/` | Human-readable progress, processing and quality summaries (generated) |
| `scripts/` | The Python tooling, each with `--help` and a stated input/output contract |

## What is real, and what is not, as of 2026-12-10

This matters more than the directory listing.

| Claim | Reality |
|---|---|
| Infrastructure exists | **Yes.** Policies, manifests, schemas, scripts, CI — all written and tested |
| Scripts work | **Yes.** Each was run against real input (see `scripts/README.md` for what was used) |
| A real object was acquired from a real institution | **Yes.** BSB München, Clm 30010: IIIF v2 manifest read (53 canvases), three page images fetched and inspected |
| Machine transcription was performed | **No.** No OCR/HTR engine is available in this environment (see `models/model-evaluation.md` §1) |
| BnF Français 14783 was digitized | **No.** `gallica.bnf.fr` returns HTTP 403 here; the object is `rights_blocked` at acquisition |
| Any image is committed to the repository | **No.** Zero image files in git, by policy and by rights |
| Any text was transcribed by a human | **No.** No transcription exists for any object |

The honest summary: **the pipeline is built and has been exercised end-to-end on one real object
up to the point where an OCR engine would be needed, and no further.** Everything beyond that
point is documented, not fabricated.

## Reading order

1. `DIGITIZATION_POLICY.md` — what is allowed.
2. `PIPELINE_OVERVIEW.md` — how it flows.
3. `STATUS_DASHBOARD.md` — where each work actually stands.
4. `transcription/transcription-policy.md` — the four layers, which is the intellectual core.
5. `models/model-evaluation.md` — why no engine is in use here.

## Related documents outside this folder

- `../RIGHTS_POLICY.md`, `../AI_POLICY.md` — binding, not advisory
- `../rights/register/rights-register.json` — the per-object gate
- `../documentation/transcription-guidelines.md` — character-level conventions
- `../documentation/workflow.md` — the editorial pipeline these stages implement
