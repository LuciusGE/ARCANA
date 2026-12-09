# bibliography/

Project-level bibliography: works on the corpus, the field and the method — as distinct
from the bibliography of a single manuscript, which lives in
`manuscripts/<id>/bibliography.md`.

## What belongs here

- Methodological literature: cataloguing, palaeography, codicology, textual criticism,
  digital humanities standards.
- Field-level works: the history of magic, alchemy, Hermeticism, Kabbalah, astrology as
  historical disciplines.
- Reference works: catalogues of dated manuscripts, abbreviation dictionaries, watermark
  albums, iconographic indexes.
- Rights and legal literature relevant to digitisation and reuse.

## The status discipline

Every entry carries a status, and the status must be true
(`documentation/citation-guidelines.md` §6):

| Status | Meaning |
|---|---|
| `verified` | The item has been inspected; the note describes what it actually contains |
| `unverified` | The item exists, to the best of the recorder's knowledge, but has not been checked |
| `cited-from-secondary` | Known only from another work's citation; neither checked |
| `to-obtain` | Identified as necessary; not yet acquired |

**Copying a citation from a search result or from another bibliography, without seeing the
item, produces fabricated-looking scholarship that is genuinely unreliable.** The
`cited-from-secondary` status exists so that this common practice can at least be labelled.

## Format

```markdown
| Author | Title | Publication | Status | Note |
|---|---|---|---|---|
| Surname, Forename | *Title* | Place: Publisher, Year | `verified` (checked YYYY-MM-DD by @handle) | What it is actually useful for, and at which pages |
```

The `Note` column is not optional decoration. It records what the item is good for, which is
the only information a bibliography can give that a catalogue cannot.

## Rules

1. **No entry without a status.** An untagged bibliography is a list of hopes.
2. **No entry you cannot describe.** If you cannot say what the item contains, it is
   `unverified`, and the note says so.
3. **Remove, do not soften.** A citation that turns out to be wrong is deleted, not
   annotated into vagueness.
4. **Prefer the specific to the general.** A catalogue of dated manuscripts by institution is
   worth more here than a general history of magic, and takes less space to describe
   accurately.
5. **Record the edition you used.** Page numbers are meaningless without it.

## Current state

Empty. The pilot manuscript has its own working list
(`manuscripts/clavicula-salomonis-bnf14783/bibliography.md`), deliberately short and heavily
caveated; nothing in it has been verified. This folder will grow from the method literature
first, because method is where a project can be accurate without having read the corpus.
