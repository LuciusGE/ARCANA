# catalog/

The machine-readable catalogue: one index, two controlled vocabularies, three
schemas.

Nothing in this folder describes a manuscript on its own. The authoritative record
for a manuscript is `manuscripts/<id>/metadata.json`; `catalog.json` is a summary
that must agree with it, and CI fails if it does not.

## Files

| File | Role | Validated by |
|---|---|---|
| `catalog.json` | Index of every manuscript record: id, path, title, institution, shelfmark, categories, rights status, text status, verification level, last-verified date | `tools/metadata/validate_catalog.py` — cross-checked field by field against each `metadata.json` |
| `core-20/` | Phase I work-level catalogue: 20 works, per-work files, generated CSV and summary table, source register | `tools/metadata/validate_core20.py` |
| `editions/` | Object-level index: printings, witnesses, digital objects (generated) | `validate_core20.py` (cross-references), `build_core20_outputs.py --check` (freshness) |
| `categories.json` | 13 top-level categories, bilingual, with scope statements and related categories | Schema constraints + validator (category ids referenced by records must exist) |
| `languages.json` | ISO 639 language codes and ISO 15924 script codes | Validator (codes used by records must exist here) |
| `schema/manuscript.schema.json` | Describes one physical object | JSON Schema 2020-12 |
| `schema/edition.schema.json` | Describes a printed edition, modern edition, translation, facsimile or manuscript witness | JSON Schema 2020-12 |
| `schema/rights.schema.json` | Structured form of the seven-layer rights review in `rights.md` | JSON Schema 2020-12 |
| `schema/core-20.schema.json` | Describes the 20 work-level records | JSON Schema 2020-12 |

## Why the index and the record are separate

`catalog.json` exists so that a reader — or a script — can list everything the
project holds without opening 10,000 files. That convenience creates a second copy
of some fields, and duplicated data drifts. The mitigation is not discipline; it is
CI. `validate_catalog.py` compares every index entry against the record it points
to and fails the build on any disagreement, including a record that exists but is
missing from the index, and an index entry pointing at a folder that is not there.

## Schemas

Three schemas, deliberately, because three different objects are being described:

- **manuscript** — a physical book. Its `institution` + `shelfmark` identify the
  object; its `source_url` makes the record traceable.
- **edition** — a publication (or another manuscript witness). A modern critical
  edition of a public-domain text is a separate object with its own rights status,
  and conflating it with the manuscript is the single most common way a project in
  this field ends up presenting someone else's editorial work as the manuscript's
  own text.
- **rights** — the seven-layer determination, machine-readable, so that the
  Markdown record and any future JSON record cannot drift apart.

All three use JSON Schema draft 2020-12, `additionalProperties: false`, and
descriptive `description` fields on essentially every property. Unknown fields are
rejected on purpose: a typo in a field name should fail the build, not silently
create a field that nothing reads.

### Versioning schemas

Schemas are versioned by the repository release, not individually — there is one
`$schema_version` in the vocabularies and one git tag per dataset state. A breaking
schema change requires:

1. a pull request that updates the schema, every affected record, and the
   validator together;
2. a `CHANGELOG.md` entry stating what changed and what downstream users must do;
3. retention of the old field for at least one minor version, with a migration note
   (see `DATA_POLICY.md` §10).

## Adding a record

```bash
# 1. copy the pilot record's structure
mkdir -p manuscripts/<new-id>/{transcription,translations,annotations,collation,images}

# 2. write metadata.json, then check it
python3 tools/metadata/validate_catalog.py

# 3. add the index entry to catalog/catalog.json
# 4. write rights.md before anything else is added
```

A record that fails validation is not a draft; it is a broken file. Keep it out of
the pull request until it passes.

## Conventions worth knowing before you edit anything

- **IDs are immutable** (`DATA_POLICY.md` §2.1). Renaming a folder breaks every
  reference to it.
- **Categories describe content, and one record may hold several.** Do not pick one
  to keep the data tidy.
- **Unknown is a value.** `null` and `rights-unknown` are legitimate and preferred
  over a plausible guess. A guessed shelfmark is worse than an empty one, because
  the empty one is visibly incomplete.
- **`verification.pending` is not a to-do list for the reader.** It is a warning
  attached to specific fields; treat those fields as unconfirmed.

## Local validation

```bash
python3 tools/metadata/validate_catalog.py            # structural checks, stdlib only
python3 tools/metadata/validate_catalog.py --strict   # adds JSON Schema validation (needs jsonschema)
python3 tools/metadata/validate_catalog.py --json     # machine-readable report
```

CI runs the `--strict` form. See `.github/workflows/validate-metadata.yml`.
