# Metadata Guidelines

How to decide what goes in a field, and what to do when the answer is not known. Field
definitions live in `catalog/schema/manuscript.schema.json`; this document explains the
judgement behind them.

---

## 1. The governing distinction: reported vs verified

Every field in a record is in one of three states:

| State | Meaning | How it is recorded |
|---|---|---|
| **Verified** | Checked against the object or its surrogate by someone who recorded how | `verification.level: verified` + `method` |
| **Reported** | Taken from a catalogue, a publication or a contributor's notes, not independently checked | `verification.level: reported` + the field listed in `verification.pending` |
| **Unknown** | Not known to the project | `null`, or `unknown` where a string is required |

Most ARCANA records will be *reported* for a long time. That is acceptable. What is not
acceptable is a reported value that looks verified, because a reader has no way to tell the
difference — and will therefore cite a catalogue's guess as a fact.

**Rule:** a record at `level: reported` must have a non-empty `pending` array. CI enforces
this. The array is not a to-do list for the maintainer; it is a warning attached to specific
fields.

## 2. Titles

| Situation | Field |
|---|---|
| The manuscript carries a title | `title`, using its spelling; `original_title` in its own language |
| A cataloguer supplied the title | `title`, with a note saying the title is modern |
| Several conventional forms exist | the most commonly used in the scholarship in `title`; others in `alternative_titles` |
| The text has a conventional Latin title but the manuscript is vernacular | conventional title in `alternative_titles`, not in `title` |

**Do not invent a title.** "Unknown text" is a legitimate title when nothing is known.

## 3. Authorship and attribution

This is where this corpus generates the most false certainty, so the rules are strict:

| Situation | Field | Example |
|---|---|---|
| Authorship established by the object or by reliable scholarship | `author` | rare in this corpus |
| Traditional attribution, legendary attribution, catalogue attribution | `attributed_author` | "Solomon (traditional attribution)" |
| Scribe named in the manuscript | `scribe` | |
| Nobody known | both `author` and `attributed_author` null | |

Rules:

- **A legendary attribution is never promoted to `author`**, however many catalogues do it.
- `attributed_author` records **the attribution as a historical claim**, and the record's
  `notes` must say so. The attribution is data about the tradition, not about the author.
- Do not translate a name in `attributed_author` into a modern form; keep the form the
  source uses.
- Where scholarship disputes an attribution, the dispute goes in `notes`, not into a
  silently chosen value.

## 4. Dates

| Situation | Record as |
|---|---|
| Colophon with a date | `date.display` = the colophon's date; `certainty: certain`; `basis` = "colophon, fol. X" |
| Catalogue's century | `date.display` = "15th century"; `earliest_year` 1401; `latest_year` 1500; `certainty: approximate` |
| Scholarly range with argument | the range, `certainty: approximate` or `conjectural`, `basis` naming the argument |
| Nothing known | `certainty: undetermined`, numeric bounds `null`, `display` = "undetermined" |

Rules:

- `certainty: certain` requires external evidence, not confidence.
- If `date_range` is present it must equal `[date.earliest_year, date.latest_year]`. CI
  checks this; two disagreeing datings in one record are worse than one uncertain dating.
- Negative years for BCE. Do not use "BC"/"AD" strings in numeric fields.
- A date with no `basis` is a guess with a number attached. Fill it in.

## 5. Language and script

- Use codes from `catalog/languages.json`. Do not type language names.
- A multilingual object lists every language present, not the dominant one.
- **Script does not determine language.** Hebrew script serves Hebrew, Aramaic, Judeo-Arabic,
  Yiddish, Ladino. Latin script serves most of Europe.
- Where the language is undetermined, use `und` and say what would settle it.
- Periodisation (`frm` vs `fr`, `gmh` vs `de`) is a judgement: make it, and record the basis
  in `notes` if the record is otherwise silent about language.

## 6. Extent

- `folio_count` counts leaves; `page_count` counts sides. They rarely agree.
- Record which system the institution uses in `physical_description.numbering`. Citations
  depend on it, and a reader who guesses wrong cites a page that does not exist.
- **Never reconcile a discrepancy silently.** If the catalogue says 142 pages and your count
  gives 71 folios, record both and flag it. The discrepancy is information about the
  object, the digitisation, or the catalogue.
- Do not count from a digital surrogate as though counting the object; note the source of
  the count.

## 7. Identifiers and URLs

| Field | Rule |
|---|---|
| `institution` | The institution's own name, used consistently across records |
| `collection` | The fonds or collection, in the institution's form |
| `shelfmark` | Close enough to the institution's form to be findable in its catalogue. Preserve spacing and abbreviation as the institution uses them |
| `ark` | The bare ARK (`ark:/12148/…`), without the resolver prefix |
| `source_url` | The official access URL. Required: an untraceable record is not a record |
| `iiif_manifest` | Only if the URL has been checked. Do not construct manifest URLs from a pattern and present them as facts |

**Never invent an identifier.** A guessed ARK resolves to nothing, and a dead link in a
scholarly record is a small act of vandalism.

## 8. Categories and subjects

- `categories` — ids from `catalog/categories.json`; multiple membership is normal.
- The first entry is the primary category for display only; it carries no weight.
- `subjects` — free keyword terms, in English, preferring terms the scholarship uses.
- A composite manuscript carries the categories of its parts. Describe the composite; do
  not average it into one category.
- Do not use categories to express quality, orthodoxy or legitimacy.

## 9. Status fields

`transcription_status` and `translation_status` describe **what exists in the repository**,
not what is planned, funded or underway in someone's head.

| Value | Permitted only when |
|---|---|
| `not-started` | nothing exists |
| `sampled` | a small extract exists, clearly bounded |
| `in-progress` | text exists, coverage stated, work continuing |
| `draft-complete` | a full draft exists, not yet reviewed |
| `review-pending` | reviewed by a second reader, awaiting sign-off |
| `verified` | a named reviewer compared every line to the image |

Advancing a status to match an intention is the single most damaging thing that can be done
to this dataset, because statuses are how readers decide whether to trust a file.

## 10. Bibliography

- Every entry has a `status`: `verified`, `unverified`, `cited-from-secondary`, `to-obtain`.
- `verified` means the item was inspected. Not "found online". Not "sounds right".
- An entry that cannot be produced is **removed**, not softened.
- Cite the institution's own catalogue record as the primary source, and say when it was
  read.

## 11. The six questions to ask about any field

Before committing a value, ask:

1. **Where does this come from?** If the answer is "I think", the field is `null`.
2. **Could someone else check it?** If not, the field is *reported*, not *verified*.
3. **Is it a fact about the object, or about the catalogue?** Record the difference.
4. **Does it look more certain than it is?** A precise number implies measurement.
5. **Would a reader cite this?** If yes, it had better be right, or visibly uncertain.
6. **What happens if it is wrong?** A wrong shelfmark wastes a researcher's day. A wrong
   attribution propagates for a century.

## 12. Checklist for a new record

- [ ] `id` follows the convention and matches the folder name.
- [ ] Institution, shelfmark, and a persistent identifier or URL present.
- [ ] `verification` object complete; `pending` lists what is shaky.
- [ ] `date.basis` filled in; `date_range` consistent with `date` if present.
- [ ] Language and script codes exist in `catalog/languages.json`.
- [ ] Categories exist in `catalog/categories.json`.
- [ ] `rights_status` and `digital_object_rights` use the nine-value vocabulary.
- [ ] Status fields match what actually exists in the folder.
- [ ] `ai_assistance` records every machine stage, or is explicitly `used: false`.
- [ ] `last_verified` is the date of the most recent check, not the date of creation by
      default.
- [ ] `catalog/catalog.json` updated and consistent.
- [ ] `python3 tools/metadata/validate_catalog.py` passes.
