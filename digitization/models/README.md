# models/

Every recognition model that has touched an ARCANA file, and the evaluation that justified using it.

## Files

| File | Purpose |
|---|---|
| `model-register.json` | One record per model: who made it, what it was trained on (if known), where it runs, what it was used for, under which permission |
| `model-evaluation.md` | The tool comparison, with what was actually verified versus what the vendor claims |

## The rule

**No model is used on an ARCANA object unless it is in the register.** An unregistered model run is
an unreproducible result, and an unreproducible result in a manuscript project is a rumour with a
text file attached.

The register records four things that are routinely left out of digitization write-ups:

1. **where the model runs** — locally, or on someone else's server, which is a different permission
   (`DIGITIZATION_POLICY.md` §8.2);
2. **what the training corpus was**, when it can be established at all, because a model trained on
   sixteenth-century German hands is a different instrument from one trained on nineteenth-century
   English correspondence;
3. **the licence of the model itself**, which is a separate question from the copyright of the
   images;
4. **whether it was used for inference or for training** — the two acts this project refuses to
   conflate.

## Current state

**No model has been run on any manuscript.** The environment where this phase was built has no OCR
or HTR engine, and no package manager that could install one: see `model-evaluation.md` §1 for the
checks and their results.

The register therefore contains records with `date_used: null` and
`processing_mode: "not_run"`, which is an accurate description of what happened and the reason the
project has no CER figures to report.
