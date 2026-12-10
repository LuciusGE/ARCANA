# image-processing/

Preprocessing: what is changed, why, with which parameters, and what is never changed.

The rule that governs this folder is simple and repeatedly violated in digitization projects:
**a derivative exists to serve a later step, never to replace the source.**

## Files

| File | Purpose |
|---|---|
| `preprocessing-policy.md` | What may be done, what may not, and the order of operations |
| `processing-parameters.json` | The parameters actually used, per operation, with the reason for each value |

## Current state

**No preprocessing has been performed on any object.** `processing-parameters.json` records the
operation set with `applied_to: []` for each. This is not an empty template: each entry states the
parameter, the value, why that value, and what would justify applying it.

The three BSB pages were inspected but not processed. At 867–848 × 1199 px, delivered as
size-restricted derivatives of 1963 × 2715 canvases, they are adequate for structural verification
and **inadequate for diplomatic transcription** — the resolution question is upstream of
preprocessing, and no amount of sharpening recovers pixels that were never requested.

## Why so little has been processed

Because the first thing preprocessing would need is a defect to correct, and defects are
established by inspection, and inspection of this corpus requires full-resolution images that the
rights position does not currently permit holding. Processing a 1200-px derivative to make it look
better would produce a prettier file with less evidence in it.

## What this folder will contain when work resumes

Per object: the operation list applied, the parameters, the input and output checksums, and a
one-line justification per page range. A reader should be able to take the source file, the
parameters file and the script, and reproduce the derivative byte for byte — or discover that they
cannot, and know why.
