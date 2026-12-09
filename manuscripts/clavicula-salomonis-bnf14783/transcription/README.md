# Transcription — BnF, Français 14783

**Status: no transcription exists.** `transcription_status: not-started`.

This folder holds the conditions under which a transcription would be made, and the
format it would be made in. It does not hold text.

| File | What it is |
|---|---|
| `diplomatic.md` | Conventions plus an empty container for a transcription faithful to the page |
| `normalized.md` | Conventions plus an empty container for a resolved, readable text |

Both files are currently conventions and a status plan. If either appears to contain a
transcription of this manuscript, it is either an error or a contribution that will be
removed — the manuscript has not been read.

## Why the two files are separate

A diplomatic transcription answers "what is on this page?", including the scribe's
abbreviations, spelling, word division and layout. A normalised transcription answers
"what does this page say?", with abbreviations expanded, words divided and punctuation
regularised.

They are different documents with different users. Collapsing them into one produces a
text that is neither faithful nor readable, and destroys the evidence a philologist
needs. The diplomatic text is the primary object; the normalised text is derived from
it and must never overwrite it.

## What has to happen before this folder contains text

1. **Rights.** BnF's terms must be established (`../rights.md`, questions 1 and 3). Until
   then, ARCANA does not publish derived text from this object.
2. **Image access.** A transcription requires the images, at a resolution that resolves
   minims and abbreviation strokes. Gallica's delivery options and any access conditions
   must be recorded.
3. **Foliation.** Whether the object is counted in pages or folios must be settled, or
   the transcription's page references will not be reproducible.
4. **Hand assessment.** Number of hands, script type, and the specific abbreviations in
   use must be characterised before transcription begins, not discovered mid-way.

## Method, in the order it should be done

1. **Transcribe a sample by hand first** — five folios, no machine assistance. This
   establishes a reference standard for this hand, against which any later HTR output can
   be measured.
2. **Only then consider HTR.** Any machine output is labelled with model, version, date
   and review level (`AI_POLICY.md` §2).
3. **Compare every line to the image.** A text not compared to the image is a draft, not
   a transcription.
4. **Record the error profile.** Where the hand defeats the model, say where.
5. **Normalise in a second file.** Never edit the diplomatic text into readability.

## Folio alignment

Every text must be addressable by page. In Markdown, use a heading per page and preserve
line breaks:

```markdown
### fol. 1r
<line 1>
<line 2>

### fol. 1v
<line 1>
```

If the object is numbered in pages rather than folios, use `### p. 1` instead, and state
the convention at the top of the file. Do not mix the two in one document.

The eventual scholarly format is TEI-XML with `<pb n="1r"/>` milestones; the Markdown
convention is chosen so that this conversion is mechanical. See
`documentation/transcription-guidelines.md` §6.

## What must never appear here

- Text from a modern edition presented as this manuscript's reading.
- A reconstructed passage with no marker.
- Expansions inserted silently into the diplomatic text.
- A "completed" status on a file that covers three folios of a 142-page manuscript.
  Coverage is stated per file, always.
