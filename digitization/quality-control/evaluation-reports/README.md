# evaluation-reports/

One file per evaluation, named:

```
<object-id>-<yyyy-mm-dd>-<model-id>.json
```

e.g. `bsb-clm30010-2027-01-15-MODEL-0004.json`

## Naming rules

- **Date** is the date the evaluation was run, not the date of the model or the images.
- **Model id** is from `../models/model-register.json`. An unregistered model has no id, therefore no
  report, therefore no result.
- One report per model per object per date. Re-running an evaluation after changing parameters is a
  new report, not an edit — the previous one describes a different experiment.

## Required content

Per `../quality-control/quality-control-policy.md` §8: object and page range, ground-truth
description and provenance, model id and parameters, CER and WER **with comparison modes**, error
counts by category (from `../quality-control/error-categories.json`), layout findings, and the
author of the evaluation.

## Current state

**No reports.** No machine draft exists, so there is nothing to evaluate. The folder is kept with
this note rather than deleted, because an absent folder in a repository is ambiguous — it could mean
"not started" or "not planned", and the difference matters to whoever picks this up next.
