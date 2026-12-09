# Annotations — BnF, Français 14783

**Status: no annotations.** Nothing has been read, so nothing has been annotated.

This file defines how annotations will be recorded, and what kinds of claim they are
allowed to make. It contains no notes on the manuscript.

## 1. What an annotation is, and is not

An annotation is a **scholarly comment attached to a specific place in the object**. It
is not:

- a paraphrase of the text (that is a translation);
- a correction of the text (that belongs in the transcription, marked, or in `../collation/`);
- a general essay (that belongs in `research/`);
- an unsourced background note (that belongs in `research/historical-context/`, and needs
  a source).

Because an annotation is attached to a location, its location must be exact. An
annotation that cannot be re-found on the page is a note, not an annotation.

## 2. Structure

Annotations are keyed to **page or folio plus line**, using the numbering established in
the transcription:

```
<manuscript-id>#p37.l12        page 37, line 12
<manuscript-id>#fol.12v.l3     folio 12 verso, line 3
<manuscript-id>#p37.gen        general note on page 37, no specific line
```

## 3. Categories

| Type | What it covers | Example of a legitimate claim |
|---|---|---|
| `textual` | Readings, scribal behaviour, corrections, abbreviation practice | "The scribe corrects *nomen* to *nomina* with a supralinear stroke; the correction is in a second ink." |
| `linguistic` | Orthography, syntax, dialect features, code-switching | "Latin rubric with French rubric in the same hand; the alternation is consistent across the gathering." |
| `codicological` | Hands, quires, materials, damage, additions | "A later hand adds a marginal note in a seventeenth-century cursive." |
| `historical` | Dating, provenance, institutional history, textual tradition | "The attribution to Solomon belongs to the text's own framing, not to the manuscript's colophon." |
| `comparative` | Relations to other witnesses | "This reading agrees with <witness>, against <witness>." Requires `../collation/`. |
| `editorial` | Decisions taken in the transcription or normalisation | "Abbreviation resolved as *per* rather than *pro*; the stroke form is ambiguous." |
| `rights` | Rights-relevant facts discovered while reading | "The reproduction of a plate is credited to a named photographer on the flyleaf." |

## 4. Format

```markdown
### p. 37

**`p37.l12` · `textual`**
Reading and comment. Every factual claim carries a source: a folio, a cited work with
page, or an explicit statement that it is the annotator's observation.

**`p37.gen` · `historical`**
Note on the page as a whole, with its basis stated.

> **Status:** annotator's observation, not verified against a second reader.
```

Each annotation states:

1. its **type**;
2. its **basis** — observation, cited source, or inference;
3. its **confidence**, where the basis is inference;
4. the **annotator** and date, at the end of the file.

## 5. Rules

- **No unsourced historical assertion.** "This formula derives from Jewish practice" is a
  claim requiring a citation. Without one, write "possibly connected to…, to be checked".
- **No inference presented as observation.** "The hand changes at p. 40" is an
  observation. "A second scribe took over at p. 40" is an inference requiring evidence.
- **No interpretation smuggled into the transcription.** Editorial decisions live in
  annotations and are cross-referenced from the editorial note.
- **No annotations on text that has not been transcribed.** Annotating a text you have
  not read, from a translation or a summary, produces notes that look authoritative and
  are not about this manuscript.

## 6. Status and next step

Nothing here yet. Annotations begin after the first tranche of diplomatic transcription
is complete and reviewed — annotating a draft produces notes that have to be rewritten
when the draft changes.

See `../transcription/README.md` for the sequence.
