# tools/metadata/

Validation of the machine-readable catalogue. This is the only tool in ARCANA that is
actually in service.

## `validate_catalog.py`

```bash
python3 tools/metadata/validate_catalog.py            # structural checks, stdlib only
python3 tools/metadata/validate_catalog.py --strict   # + JSON Schema 2020-12 validation
python3 tools/metadata/validate_catalog.py --json     # machine-readable report
python3 tools/metadata/validate_catalog.py --quiet    # summary only
```

Exit codes: `0` clean (warnings allowed), `1` errors found, `2` the validator could not run.

### What it checks

| # | Check | Rule |
|---|---|---|
| 1 | Every `.json` file in the repository parses | A JSON syntax error in any file is a hard failure |
| 2 | Required fields present in every `metadata.json` | `required` array is read **from the schema**, so the two cannot drift |
| 3 | `id` matches its folder name and the id pattern | `DATA_POLICY.md` §2.1 — ids are immutable |
| 4 | ID uniqueness across records and across index entries | |
| 5 | Enum fields use permitted values (`rights_status`, `document_type`, statuses, `verification.level`, `digital_object_rights.*`) | Enumerations read from the schema |
| 6 | Categories exist in `categories.json`; language and script codes exist in `languages.json` | No free-text vocabularies |
| 7 | `date_range` agrees with `date.earliest_year`/`latest_year`; latest ≥ earliest | `DATA_POLICY.md` §6 |
| 8 | A record at `verification.level: reported` names its `pending` fields | `DATA_POLICY.md` §4 |
| 9 | Status fields do not outrun the work: `not-started` implies empty language arrays | `documentation/metadata-guidelines.md` §9 |
| 10 | `ai_assistance.used: true` requires complete stage records (stage, model, version, date, purpose, human review) | `AI_POLICY.md` §2.1 |
| 11 | `last_verified` is a valid date and not earlier than `verification.verified_on` | warning |
| 12 | `rights.md` exists and addresses all seven layers, the review record, open questions and attribution | `RIGHTS_POLICY.md` §2, §6 |
| 13 | **No image file in `images/` while `digital_object_rights.reuse` is `no` or `unknown`** | `RIGHTS_POLICY.md` rule 4 |
| 14 | Every record folder has a `README.md`; the README mentions the id and the shelfmark | warning for the latter two |
| 15 | `catalog.json` agrees with each record, field by field, and every record is indexed | `catalog/README.md` |
| 16 | No credential-like files (`*.pem`, `*.key`, `.env`, …) in the tree | `SECURITY.md` §4 |

### What it deliberately does not check

- Whether a transcription is faithful to the manuscript.
- Whether a translation is accurate.
- Whether a date or attribution is correct.
- Whether a source exists.

Those require a person looking at a page (`documentation/quality-control.md` §9). A green CI
run means the data is **consistent and complete**, not that it is **true**.

### Design notes

- **Standard library only** for everything above. `jsonschema` is imported lazily and only
  under `--strict`; if it is absent, the validator says so and continues with the structural
  checks rather than failing.
- **Schemas are the source of enumeration truth.** `get_enum()` walks the schema rather than
  duplicating value lists in code, so a schema change propagates to the validator.
- **One report, all findings.** It does not stop at the first error; a contributor fixing
  five things wants to see all five.
- **No writes.** The tool never modifies a file. Fixing is the contributor's job.

### Adding a check

Add it here rather than in a second script, and give it:

1. a stable `code` (used in CI output and in the JSON report);
2. a `where` pointing at a real file;
3. a `message` that names the rule and the policy document it comes from.

A check whose message is "invalid data" teaches nothing and will be disabled by the first
person it inconveniences.
