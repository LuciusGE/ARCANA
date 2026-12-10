# quality-control/

How the quality of a transcription is measured, recorded and disputed.

## Files

| File | Purpose |
|---|---|
| `quality-control-policy.md` | CER/WER definitions, comparison modes, sampling, review, the five statuses |
| `error-categories.json` | The error taxonomy for this corpus, including the failures specific to manuscripts |
| `evaluation-reports/` | One report per evaluation, named `<object-id>-<yyyy-mm-dd>-<model-id>.json` |

## Current state

**No evaluation has been run**, because no machine draft exists to evaluate. `evaluation-reports/`
contains a placeholder file explaining the naming convention and nothing else.

That is not a gap in the tooling: `../scripts/calculate_cer_wer.py` computes CER and WER correctly —
it was verified against strings with known edit distances (1 substitution in 5 characters → exactly
20.00% CER) — and refuses to produce a number without a ground truth, which is the only honest
behaviour available.

## The sentence this folder exists to prevent

> "The model achieved 97% accuracy on our manuscript."

Ninety-seven percent of what, measured how, against whose transcription, on which pages, with which
comparison mode? A figure without those five answers is marketing. With them, it is a measurement
that a reader can check — and that is the entire difference.
