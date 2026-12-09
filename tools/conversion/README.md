# tools/conversion/

Format conversion: Markdown ↔ TEI-XML, IIIF manifest reading, JSON ↔ tabular exports.

**State: empty.** The conventions are defined; the converters are not written.

## Why conversion matters here

ARCANA uses Markdown as its interim text format because it produces reviewable diffs and
needs no tooling to read. That is a good reason to start with it and a bad reason to end
with it: Markdown cannot express an apparatus, a `<choice>` between original and expansion,
or a folio milestone that survives reformatting.

TEI P5 is the target. The Markdown conventions in
`documentation/transcription-guidelines.md` §6 were chosen so that conversion is
**mechanical rather than interpretive** — every marker has a defined TEI element, and no
converter has to guess.

## Planned converters

| Converter | Direction | Status | Notes |
|---|---|---|---|
| `md_to_tei.py` | Markdown transcription → TEI P5 | not written | Must read the file header for provenance and emit a matching `teiHeader` |
| `tei_to_md.py` | TEI → Markdown | not written | Round-trip must be lossless for the diplomatic layer, or the asymmetry is documented |
| `iiif_manifest.py` | IIIF Presentation 3 → page list with labels | not written | **Reads a manifest by URL; never downloads images.** Produces a page inventory: canvas labels, sequence, image identifiers |
| `catalog_export.py` | `catalog.json` → CSV/TSV | not written | For collaborators who work in spreadsheets |

## Rules for converters

1. **Never rewrite the source.** Output goes to a new path; the Markdown original is
   preserved. A converter that edits in place destroys the review trail.
2. **Round-trip must be tested** where a two-way conversion is claimed. A one-way converter
   that silently drops `<choice>` elements is worse than no converter.
3. **No network fetch of images.** A IIIF helper reads manifests and reports identifiers;
   it does not mirror pixels. That is a rights boundary, not a performance choice.
4. **Declare loss.** If a conversion cannot represent something, it writes a report listing
   what it dropped, rather than dropping it quietly.
5. **Output must be valid** — TEI against a schema, CSV with a header row, JSON against the
   repository schemas.

## TEI target shape, for reference

```xml
<TEI xmlns="http://www.tei-c.org/ns/1.0">
  <teiHeader>… msIdentifier, editorialDecl, provenance …</teiHeader>
  <text>
    <body>
      <div type="page" n="1">
        <pb n="1"/>
        <lb/>… <choice><orig>p</orig><ex>er</ex></choice> …
      </div>
    </body>
  </text>
</TEI>
```

A `<TEI>` document whose `<text>` contains anything other than the manuscript's own words is
a defect, whatever its markup quality. Converters are where that defect is most easily
introduced, which is why none of them will be written before there is text to convert.

## When this will be built

After the first reviewed transcription exists. Writing a converter against an imagined input
format produces a converter that fails on the real one — and the real one is the only one
that matters.
