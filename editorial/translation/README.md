# editorial/translation/

The translation schema, template and review template. The **data** lives with the object it
translates: `../../manuscripts/<id>/translations/<lang>/`.

## Files

| File | Purpose |
|---|---|
| `translation-schema.json` | Segment set schema; validates every segment against the page manifest |
| `translation-template.md` | Blank segment set for a new translation |
| `translation-review-template.md` | The record a reviewer fills in |

## Two things the schema enforces that a style guide cannot

1. **Every segment resolves to a page id** that exists in `digitization/manifests/page-manifest.json`.
   A translation that cannot be located in the object is not a translation of it.
2. **A base text in `machine_draft` cannot be published.** `pipeline_demonstration: true` is the only
   way to translate from anything weaker, and it is a flag a reader can see.

## Current state

One segment set exists: `manuscripts/clavicula-salomonis-bnf14783/translations/zh-Hans/`, four
segments, `pipeline_demonstration: true`, translating BnF's catalogue description — not the manuscript.
