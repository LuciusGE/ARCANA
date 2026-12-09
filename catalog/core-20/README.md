# catalog/core-20/

`ARCANA Core Collection — Phase I`: twenty work-level records, with one Markdown file per work.

| File | Role | Authoritative? |
|---|---|---|
| `core-20.json` | The data: 20 records, schema-validated | **Yes** — this is the source |
| `core-20.csv` | Spreadsheet view of the same 20 rows | No — generated from the JSON |
| `core-20.md` | Human summary, including the generated summary table | No — table is generated |
| `core-20.schema.json` (in `../schema/`) | Validation schema for the JSON | — |
| `source-register.md` | Every URL used, with what it was used for and whether it was actually retrieved | — |
| `individual/01-…md` … `20-…md` | The per-work catalogue files | Narrative record; rights claims defer to `rights/register/` |

The CSV, the Markdown table and `../editions/editions.json` are all produced by
`tools/metadata/build_core20_outputs.py` from `core-20.json`. CI regenerates them and fails on
any diff, so they cannot silently disagree with the data.

## The three layers, and why they are three

```
work          catalog/core-20/core-20.json      "the text"          one record per text
object        catalog/editions/editions.json    "the thing you can  one record per printing,
                                                 actually look at"   manuscript or scan
rights        rights/register/rights-register.json  "what may be done  one record per digital
                                                 with that thing"    object, per act
```

A work has no rights status of its own that means anything operationally. "The *Clavicula
Salomonis* is public domain" is true and useless: the question is always whether a particular
file of a particular witness may be republished. Keeping the three layers separate is what makes
that question answerable.

## What "20 records" means here

Exactly twenty, enforced by the schema (`minItems: 20, maxItems: 20`) and by CI. The list is
fixed by the Phase I brief. Adding a twenty-first work is a deliberate act: create
`individual/21-….md`, append a record, update `work_count`, add the index entry, and say why in
`CHANGELOG.md`.

Removing or substituting a work from the twenty requires the same ceremony plus a rationale,
because the list was chosen to span traditions, languages and text-types — dropping the Zohar
because its digital objects are hard to find would bias the collection toward whatever happens
to be digitised.

## Fields worth understanding before editing

| Field | Why it exists |
|---|---|
| `textual_nature` | Seven of these twenty are not "a book": they are textual complexes, corpora or compilations. This field prevents the catalogue from asserting a single author and a single date for a family of divergent texts. |
| `historical_author_status` | Separates established authorship from attribution, pseudepigraphy and dispute. "Solomon" is never `established`. |
| `composition_date.certainty` | `certain`, `approximate`, `conjectural`, `partially_established`, `undetermined`. A century is `approximate`; a guess is not a date. |
| `digital_discovery_status` | The six honest outcomes of a search. See below. |
| `rights_overview.work_status_basis` | Required whenever `work_status` is `public_domain_confirmed`, precisely so that "public domain" can never be entered as a default. |
| `bibliography[].source_type` | `primary_source`, `official_catalogue`, `academic_secondary`, `third_party_discovery`. The last is explicitly not a rights basis. |
| `bibliography[].status` | `verified`, `unverified`, `cited_from_secondary`, `to_obtain`. |

## The six discovery states, and the current distribution

| State | Meaning | Count |
|---|---|---|
| `verified_object_found` | Official object page read, rights statement read, download/IIIF confirmed | **0** |
| `download_available_rights_unknown` | Download offered; conditions unread | 3 |
| `online_view_only` | Viewer only, no download | 0 |
| `catalogue_only` | Catalogue record or portal page located; digitisation unconfirmed | 10 |
| `no_resource_found` | No verifiable digital object found in this review | 5 |
| *(third-party repository only)* | A scan exists on a third-party platform; not a rights basis | 1 (recorded, not counted as an object) |

Zero `verified_object_found` is the correct result, not a gap: the state requires the terms page
that decides redistribution to have been read, and in every case it had not. The three
`download_available_rights_unknown` records are the closest — a Public Domain Mark was seen on
each, which says something about copyright and nothing about permission to republish.

## Working with the files

```bash
# validate the data
python3 tools/metadata/validate_catalog.py --strict

# regenerate csv / markdown table / editions.json after editing core-20.json
python3 tools/metadata/build_core20_outputs.py

# confirm the derived files are current (what CI does)
python3 tools/metadata/build_core20_outputs.py --check
```

## Contributing a work

1. Open a `general-proposal` issue: which work, why it belongs in Phase I or a later phase, and
   what you can verify.
2. Write `individual/NN-<slug>.md` following the pattern of the existing twenty: metadata table,
   historical background in Chinese (200–500 characters), authorship and dating, editions and
   witnesses, digital resources, rights summary, permitted operations, open questions, typed
   bibliography.
3. Add the record to `core-20.json`, regenerate, and let CI check it.
4. **Do not** invent a digital resource to fill the `digital_resources` array. An empty array with
   the right `digital_discovery_status` is a correct record; a plausible URL is a defect.
