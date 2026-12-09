# Diplomatic transcription — BnF, Français 14783

```
provenance: none
status: not-started
coverage: 0 pages of 142 (as reported)
transcriber: none
reviewer: none
model: none
```

> **This file contains no transcription.** The manuscript has not been read. Everything
> below is a convention and an empty container.

---

## 1. What a diplomatic transcription is here

A diplomatic transcription reproduces what is written on the page as nearly as a
typographical representation can:

- the scribe's **spelling**, including inconsistency between pages and between hands;
- **abbreviations** as they appear, with expansions marked rather than silently applied;
- **word division** as written, including words run together and words split across a
  line break;
- **capitalisation** as written, even where it differs from modern practice;
- **line breaks**, because line breaks are evidence about the scribe's exemplar and
  about the layout of the page;
- **corrections, deletions and additions** by the scribe or by later hands, marked as
  such;
- **page boundaries**, at every page.

It does not reproduce: the exact letterforms (that is palaeography, not transcription),
the mise-en-page beyond line breaks, or decoration. Those belong in
`../images/README.md` and in the physical description.

## 2. Markers

Use this closed set. Do not invent new markers without amending
`documentation/transcription-guidelines.md`.

| Marker | Meaning | Example |
|---|---|---|
| `p[er]` | Abbreviation expanded; the bracketed letters are supplied by the transcriber | `ꝑ` → `p[er]` |
| `[unclear]` | Letters present but not resolvable with confidence | `[unclear]on` |
| `[unclear: 3 words]` | An unresolved run of approximately three words | |
| `[illegible]` | Damage, stain, erasure or trim prevents reading | |
| `[lacuna]` | Physical loss of support | |
| `[supplied]` | Editorial addition not present in the manuscript; justification required in a note | |
| `[conspectus]` | Reading inferred from a parallel witness; the witness must be named in a note | |
| `⟨…⟩` | Scribal correction, insertion or supralinear addition | |
| `{…}` | Scribal deletion (expunctuation, striking, erasure) | |
| `[…]` + `sic` | Error reproduced and flagged, not corrected | `[sic]` |
| `\|` | Line break where the layout matters and a newline is insufficient | |
| `//` | Page break in running text (used only where headings are impractical) | |

`[unclear]` is a finding. A confident-looking guess is not a transcription, and a
transcription containing guesses that are not marked is worse than no transcription.

## 3. Container format

```markdown
# Diplomatic transcription — BnF, Français 14783

<!--
provenance: human-transcribed | machine-draft | machine-draft-human-corrected
model: <name, version>            (required if provenance includes machine output)
generated: YYYY-MM-DD
corrected-by: <handle or 'none'>
corrected-on: YYYY-MM-DD
coverage: e.g. "pp. 1-12 of 142"  (required; never omit)
verification: none | spot-checked | fully-collated
numbering: page | folio
-->

## Conventions in this file
- abbreviations expanded in square brackets
- line breaks preserved
- numbering follows the digitisation (page numbers as delivered)

### p. 1
<line 1>
<line 2>

### p. 2
<line 1>
```

The file header is not optional. A transcription whose coverage is unknown cannot be
cited, and a transcription whose provenance is unknown cannot be trusted.

## 4. TEI mapping

The Markdown convention is designed to convert mechanically to TEI P5:

| Markdown | TEI |
|---|---|
| `### p. 37` | `<pb n="37"/>` |
| newline within a page | `<lb/>` |
| `p[er]` | `<orig>p</orig><ex>er</ex>` or `<abbr>`/`<expan>` |
| `[unclear]` | `<unclear>…</unclear>` |
| `[supplied]` | `<supplied>…</supplied>` |
| `⟨…⟩` | `<add>…</add>` or `<corr>…</corr>` |
| `{…}` | `<del>…</del>` |
| `[sic]` | `<sic>…</sic>` |
| `[conspectus]` | `<rdg>` in an apparatus, with the witness named |

A skeleton, for orientation only — **not** a filled document:

```xml
<TEI xmlns="http://www.tei-c.org/ns/1.0">
  <teiHeader>
    <fileDesc>
      <titleStmt>
        <title>Diplomatic transcription of Paris, BnF, Français 14783</title>
        <respStmt><resp>transcription</resp><name>[to be supplied]</name></respStmt>
      </titleStmt>
      <publicationStmt><p>[to be supplied]</p></publicationStmt>
      <sourceDesc>
        <msDesc>
          <msIdentifier>
            <repository>Bibliothèque nationale de France</repository>
            <idno type="shelfmark">Français 14783</idno>
            <idno type="ARK">ark:/12148/btv1b9061405q</idno>
          </msIdentifier>
        </msDesc>
      </sourceDesc>
    </fileDesc>
    <encodingDesc>
      <editorialDecl><p>See documentation/transcription-guidelines.md</p></editorialDecl>
    </encodingDesc>
  </teiHeader>
  <text>
    <body>
      <!-- no transcription exists; no text is asserted here -->
    </body>
  </text>
</TEI>
```

## 5. Where transcription would begin

The manuscript is reported as 142 pages. No page has been examined, so there is no basis
for saying where the text begins, what it opens with, or how it is divided. Any contents
summary at this stage would be invented, and invention is the one thing this file is
built to prevent.

The transcription begins at page 1, when rights and image access permit, and proceeds in
order. Coverage is stated per file, every time.
