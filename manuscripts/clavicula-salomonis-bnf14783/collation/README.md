# Collation — BnF, Français 14783

**Status: no collation has been performed, and the witness list has not been established.**

Collation is the comparison of this manuscript's text against other witnesses of the same
text. It is the operation that turns "a manuscript of the *Clavicula Salomonis*" into a
statement about *which* text this is and how it relates to the rest of the tradition.

It cannot be done from a catalogue description. It requires reading this manuscript and at
least one other, in full, in the relevant places.

## 1. What is not yet known

- **Which text this manuscript transmits.** The *Clavicula Salomonis* is not one text. It
  is a family of related but divergent compilations, in Latin and in several vernaculars,
  with different structures, different spirit catalogues and different ritual sequences.
  A fifteenth-century French *Clavicule de Salamon* could belong to any of several
  branches, or to none of the known ones.
- **Which other witnesses exist.** Other manuscripts of the tradition are held in various
  collections; their shelfmarks, dates and contents must be established from catalogues
  before any comparison is meaningful.
- **Whether a critical edition exists** that has already grouped the witnesses. If one
  does, ARCANA must both use it and declare the debt (`RIGHTS_POLICY.md` rule 3): its
  sigla, its stemma and its section divisions are the editor's work, not the
  manuscript's.

No sigla are assigned. Assigning sigla before identifying witnesses would produce an
apparatus describing nothing.

## 2. Method, once witnesses are identified

1. **Establish the witness list** from catalogues and the secondary literature, with
   shelfmark, date, language and a citation for each. Record it here before collating.
2. **Assign sigla** — short, stable, and explained in a table. Prefer institution-based
   sigla over invented letters when the literature already uses a system.
3. **Define the collation base.** Usually this manuscript, if it is being edited; or a
   published edition's text, if the aim is to place this manuscript within a known stemma.
   Say which, explicitly.
4. **Choose collation points.** For a ritual manual, the natural points are: incipit and
   explicit, the sequence of operations, the spirit catalogues, the sigilla, the
   conjuration formulae. Continuous collation of a 142-page manuscript against three
   witnesses is a research project, not a pull request.
5. **Record variants** in a negative or positive apparatus, consistently, and say which.
6. **Do not normalise away differences** that might be scribal rather than editorial.
   Orthographic variation in a manuscript tradition is data, not noise.

## 3. Apparatus format

A sample of the intended format, with no content:

```markdown
## Witnesses

| Siglum | Shelfmark | Date | Language | Note |
|---|---|---|---|---|
| A | <to be established> | | | collation base |
| B | <to be established> | | | |

## Variants

<p. 37, line 12>
A: <reading in this manuscript>
B: <reading in B>
…

## Sigilla compared

| Page | A | B | Note |
|---|---|---|---|
| | | | |
```

Until the table has real shelfmarks in it, this section stays empty. A collation table
filled with placeholder sigla is worse than an empty one, because it looks like work.

## 4. Why this file exists now

Because the decision not to collate yet is itself a documented state. A reader arriving
at this folder should learn three things immediately: that the recension is unknown, that
the witnesses are unidentified, and that the reason is not laziness but the absence of the
prerequisite reading.

## 5. Relationship to rights

Collation against a modern critical edition engages that edition's rights
(`RIGHTS_POLICY.md` rule 3). The apparatus, the sigla and the stemma of a modern editor
are protected as that editor's work. Using them requires:

- a recorded rights position for the edition (an `edition` record, per
  `catalog/schema/edition.schema.json`);
- a declaration in this file and in the transcription header;
- no reproduction of the edition's text as if it were this manuscript's.
