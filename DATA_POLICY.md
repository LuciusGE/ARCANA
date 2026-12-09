# DATA_POLICY

**ARCANA — The Open Digital Library of Esoteric Manuscripts**

Version 1.0 · applies from 2026-12-09

> This document governs how data enters, is shaped, is labelled and is retired in
> ARCANA. It is the technical counterpart of `RIGHTS_POLICY.md`: rights decide
> *whether* material may be published, this policy decides *how* it is stored once
> it may be.

---

## 1. Data model at a glance

ARCANA models four kinds of object, three of which have a JSON Schema.

| Object | Meaning | Location | Schema |
|---|---|---|---|
| **Manuscript** | A physical book, roll or codex, identified by its holding institution and shelfmark | `manuscripts/<slug>/metadata.json` | `catalog/schema/manuscript.schema.json` |
| **Edition / witness** | A printed edition, a modern critical edition, a translation, or a related manuscript witness of a text | `manuscripts/<slug>/collation/`, `catalog/` | `catalog/schema/edition.schema.json` |
| **Rights record** | The layer-by-layer rights determination for a manuscript | `manuscripts/<slug>/rights.md` (human) — structured form to come | `catalog/schema/rights.schema.json` |
| **Catalogue index** | A lightweight, machine-readable index of all records | `catalog/catalog.json` | *validated by tooling, not a schema* |

The **manuscript** is the anchor object. Everything else references it by `id`.
Texts are attached to manuscripts, not the other way round: ARCANA catalogues
objects of study, and the fact that a text circulated in eleven manuscripts is
represented as eleven manuscript records related by a shared work identifier —
never as one record with eleven sources merged.

## 2. Identifiers

### 2.1 Manuscript IDs

```
<work-or-title-slug>-<institution-slug><shelfmark-slug>
```

- lowercase ASCII, hyphens only, no spaces, no diacritics in the id itself;
- the work slug is the conventional short title, not a modern editor's title;
- the institution slug is a short conventional abbreviation already in use
  (`bnf`, `bl`, `bodleian`, `bvb`, `wdl`, `bav`, …);
- the shelfmark slug drops punctuation and spaces: `Français 14783` → `14783`,
  `Additional 36674` → `add36674`, `Vat. lat. 3255` → `vatlat3255`.

Example: `clavicula-salomonis-bnf14783`.

Rules:

- **IDs are immutable.** A record whose title is later refined keeps its id. A
  different manuscript gets a different id.
- IDs are unique across the repository; `tools/metadata/validate_catalog.py`
  enforces this and CI fails on duplicates.
- If a shelfmark changes at the institution (renumbering happens), the record keeps
  the old id and gains a `notes` entry plus an `alternative_titles`-style record of
  the former shelfmark. Never silently rebase an id.

### 2.2 Work identifiers

Where several manuscripts transmit the same text, each carries a `subjects` entry
and a shared conventional work label, but there is no global "work record" yet.
This is a known gap, recorded in `CHANGELOG.md` under *Known limitations*, because
the work-identity problem in this corpus (unstable incipits, overlapping
compilations, pseudo-epigraphic attribution) is genuinely hard and should not be
solved by a single convenient string.

## 3. File and folder conventions

```
manuscripts/<id>/
├── README.md            human entry point; must state status honestly
├── metadata.json        machine record, schema-validated
├── bibliography.md      sources about this manuscript; every entry dated & status-flagged
├── rights.md            seven-layer rights review (§ RIGHTS_POLICY)
├── transcription/
│   ├── diplomatic.md    faithful to the page: spelling, abbreviation, line breaks
│   └── normalized.md    resolvable text: expansions, word division, punctuation
├── translations/<lang>/ one folder per target language, ISO 639-1 where available
├── annotations/         scholarly notes keyed to folio and line
├── collation/           witness comparison, variant apparatus
└── images/              only if rights cleared; otherwise README only
```

Rules:

- Every directory in the repository contains a `README.md`. Empty directories do
  not survive in git, and a folder without a README is a folder whose purpose will
  be lost.
- File names: lowercase, hyphen-separated, ASCII, `.md` for prose, `.json` for data,
  `.xml` for TEI. No spaces, no dates in filenames except in `releases/`.
- One language per translation file (`translations/zh/clavicula-zh.md`), so that
  diffs are reviewable by a reader of that language.
- Never commit working files, caches, or full-resolution masters; see `.gitignore`.

## 4. Reporting versus verifying

ARCANA records data it has not personally verified, because refusing to record
anything unverified would make the catalogue useless. But it never lets the two
look alike.

Every manuscript record carries a `verification` object:

```json
"verification": {
  "level": "reported | partially-verified | verified",
  "verified_by": "GitHub handle or 'unassigned'",
  "verified_on": "YYYY-MM-DD",
  "method": "how it was checked, e.g. 'compared against institution's IIIF manifest on <date>'",
  "pending": [
    "shelfmark",
    "folio count",
    "date of production",
    "provenance between 1600 and 1800"
  ]
}
```

Rules:

- `level: reported` means the data came from a catalogue description, a
  publication, or a contributor's notes, and has not been independently checked
  against the object or its digital surrogate. This is acceptable and common.
- `level: verified` requires the `method` field to name a specific check that a
  third party could repeat — a manifest URL, a page image, a printed catalogue
  page.
- The `pending` array lists fields the record knows are shaky. An empty `pending`
  with `level: reported` is a contradiction and CI rejects it.
- Where a value is unknown rather than merely unverified, use `null` (or `unknown`
  where the schema requires a string) and explain in `notes`. Never invent a
  plausible value to fill a required field.

## 5. Controlled vocabularies

| Vocabulary | File | Notes |
|---|---|---|
| Categories | `catalog/categories.json` | 13 top-level categories; a manuscript may belong to several; categories are *descriptive*, not mutually exclusive |
| Languages and scripts | `catalog/languages.json` | ISO 639-1 / 639-3 codes where they exist; `und` for undetermined; ISO 15924 script codes |
| Rights statuses | `RIGHTS_POLICY.md` §3 | Nine values only |
| Transcription / translation status | `manuscript.schema.json` | Enum: `not-started`, `sampled`, `in-progress`, `draft-complete`, `review-pending`, `verified` |
| Document types | `manuscript.schema.json` | Enum: `manuscript`, `printed-book`, `roll`, `fragment`, `palimpsest`, `document`, `other` |

Adding a value to a vocabulary is a change to a schema or to a controlled list and
therefore needs a pull request with justification — not a free-text field.

## 6. Dates

- Pre-1500 and uncertain dating is the norm in this corpus, not the exception.
- `date.display` holds the human string as recorded by the source
  ("15th century", "c. 1470–1480", "s. XV").
- `date.earliest_year` / `date.latest_year` hold the numeric bounds ARCANA is
  willing to defend, and `date.certainty` is one of `certain`, `approximate`,
  `conjectural`, `undetermined`.
- If `date_range` is present it must equal `[earliest_year, latest_year]`. CI
  checks this; two disagreeing datings in one record are worse than one uncertain
  dating.
- `date.basis` names where the dating came from. A date with no basis is a guess
  wearing a number.

## 7. Physical description and page counts

- `folio_count` counts leaves; `page_count` counts sides as numbered or imaged by
  the institution. The two rarely agree and neither is a formality: a 142-page
  manuscript may be 71 folios.
- Record which numbering system the institution uses (folio or page), because
  citations depend on it. Put it in `physical_description.numbering`.
- Do not reconcile institutional counts against your own count silently. If they
  differ, record both and flag the discrepancy in `notes`.

## 8. Text data formats

| Format | Use | Status |
|---|---|---|
| Markdown | Human reading, review, diffs | Primary for now |
| JSON | Metadata, catalogue index, machine checks | Primary |
| TEI-XML | Scholarly text encoding, folio alignment, apparatus | Planned; see `documentation/transcription-guidelines.md` |
| IIIF Presentation 3 | Image access by reference | Planned; manifests are linked, not mirrored |

Markdown is the interim format, chosen because it produces reviewable diffs and can
be read without tooling. It is not the long-term scholarly format: TEI is, and the
migration path is documented rather than improvised. Markdown files therefore keep a
consistent structure that maps onto TEI elements (see the transcription guidelines),
so that conversion is mechanical rather than interpretive.

## 9. Size, storage and off-repository material

- Large facsimile sets do not belong in git history. They are referenced by IIIF
  and, where rights permit, stored outside the repository with a recorded location
  and checksum.
- If a file exceeds 5 MB and is not a schema or licence text, justify it in the
  pull request. Binary files in git are permanent, including their mistakes.
- Checksums (SHA-256) are recorded for any externally stored material, so a later
  reader can confirm they have the same file the record describes.

## 10. Versioning, correction and retirement

- **Corrections are new commits, not rewrites of history.** Git history is the
  audit trail; force-pushing over a published correction destroys evidence.
- **Superseded records are marked, not deleted.** A record withdrawn because the
  manuscript turned out to be a different object or a forgery keeps its file with
  `status: withdrawn`, a `withdrawal_reason`, and a pointer to any replacement.
- **Deprecated fields are retained for at least one minor version** with a
  migration note, so that external users of the JSON are not broken silently.
- Release notes in `CHANGELOG.md` state schema changes explicitly.

## 11. Personal data

ARCANA publishes the names and GitHub handles of contributors, because scholarly
credit requires it. It does not publish:

- private email addresses (contact via GitHub, or via the private channel in
  `SECURITY.md`);
- correspondence with institutions, which may contain personal data;
- anything about a contributor beyond the attribution they have chosen.

Contributors who wish to be credited under a pseudonym may do so; the record then
carries the pseudonym and, internally, nothing else.

## 12. Acquisition discipline

- No bulk download of restricted material.
- No circumvention of access controls, rate limits, paywalls or authentication.
- Institutional APIs and IIIF endpoints are used as documented, with polite request
  rates and a recorded `User-Agent`.
- Automated harvesting produces *candidates* for review, never records that skip
  rights review. See `RIGHTS_POLICY.md` rule 6.

## 13. Interoperability commitments

Data should remain usable after ARCANA's tooling is gone:

- plain UTF-8 text, no proprietary containers for primary content;
- JSON that validates against published schemas, which are versioned in-repo;
- stable identifiers and permanent links (ARKs where the institution provides them);
- no dependency on a commercial service for access to the primary record —
  if a viewer breaks, the Markdown and JSON still describe the object.

## 14. Checklist for a new manuscript record

- [ ] Folder `manuscripts/<id>/` created from the template.
- [ ] `metadata.json` validates against `manuscript.schema.json`.
- [ ] `README.md` states status honestly, including what has *not* been done.
- [ ] `rights.md` present, all seven layers addressed.
- [ ] `verification` object present; `pending` lists what is shaky.
- [ ] `last_verified` set to the date of the most recent check.
- [ ] Entry added to `catalog/catalog.json`.
- [ ] Every empty subfolder has a `README.md` explaining its purpose.
- [ ] `tools/metadata/validate_catalog.py` passes locally.

---

*Changes to this policy follow the process in `GOVERNANCE.md`; schema changes also
require a `CHANGELOG.md` entry.*
