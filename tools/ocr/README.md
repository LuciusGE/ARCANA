# tools/ocr/

Printed-text recognition: OCR, as distinct from HTR for manuscript hands.

**State: empty.** ARCANA has no printed material in scope yet, and no OCR pipeline is
implemented.

## When this folder will be used

For early printed books and modern typeset pages — incunabula and sixteenth-century
print, and the printed catalogues and scholarly editions that ARCANA cites.

| Material | Suitable engine | Note |
|---|---|---|
| Early modern print (blackletter, long s) | Tesseract with a period model, or a commercial engine | Blackletter OCR fails badly on modern-default models; the long s and the ligatures are the usual casualties |
| Modern typeset pages | Tesseract, default models | Adequate |
| Manuscript hands | **Not here** — see `../htr/` | Tesseract is not a handwritten-text engine and produces confident nonsense on manuscript hands |

## Rules for any OCR output in ARCANA

1. **OCR output is a draft**, labelled with engine, version, model, date and coverage
   (`AI_POLICY.md` §2.2). It is never presented as a transcription.
2. **Measure the error rate.** Character error rate on at least two full pages, computed
   against a hand-corrected sample, recorded in the file header.
3. **Preserve the page structure.** Page markers and line breaks, so that the text can be
   located in the object (`documentation/transcription-guidelines.md` §4).
4. **Do not "clean up" silently.** A regularised OCR text is a normalised text and belongs
   in `normalized.md`, with its derivation declared.
5. **Respect the terms.** OCR of a modern edition's text produces a derivative of that
   edition (`RIGHTS_POLICY.md` rule 3, `AI_POLICY.md` §9). It is not publishable.

## Pipeline sketch, for when it is implemented

```
images ──► preflight (resolution, skew, binarisation decision)
        ──► page segmentation (if multi-column or mixed layout)
        ──► OCR engine + explicit model version
        ──► raw output archived, with provenance
        ──► hand correction of a sample → CER measurement
        ──► Markdown/ALTO output with page markers
        ──► human review (two-reader rule for anything published)
```

Not implemented, and not to be implemented before there is printed material to process.
Writing a pipeline for a corpus that does not exist yet produces code that does not fit the
corpus when it arrives.
