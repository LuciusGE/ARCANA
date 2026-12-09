# Changelog

All notable changes to ARCANA are documented in this file.

The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and the project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html)
for repository structure and machine-readable interfaces.

Because ARCANA is a research repository rather than a software library, a version
number here describes the **state of the data model, the policies and the
catalogue**, not the scholarly completeness of any individual manuscript. A
manuscript record can remain at `transcription_status: not-started` across many
project releases.

## [Unreleased]

### Planned
- Second and third pilot manuscript records from a different holding institution,
  to test whether the schema generalises beyond a single BnF record.
- A rights-review record (`rights.md`) linter that cross-checks the fields
  required by `catalog/schema/rights.schema.json`.
- TEI-XML export of diplomatic transcriptions, once a transcription exists.
- IIIF Presentation 3 manifest ingestion helper in `tools/conversion/`.

## [0.1.0] — 2026-12-09

Initial development release. Repository framework only; no transcription or
translation has been completed.

### Added
- Project framework: `README.md`, `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`,
  `GOVERNANCE.md`, `RIGHTS_POLICY.md`, `AI_POLICY.md`, `DATA_POLICY.md`,
  `SECURITY.md`, `CITATION.cff`.
- Layered licensing: `LICENSES/README.md` with verbatim official texts of MIT,
  CC BY 4.0 and CC0 1.0. No repository-wide root licence, by design.
- Catalogue infrastructure: `catalog/catalog.json`, `catalog/categories.json`
  (13 top-level categories, bilingual, multi-membership allowed),
  `catalog/languages.json` (language and script codes).
- JSON Schema (2020-12) for `manuscript`, `edition` and `rights` records.
- Digital humanities standards in `documentation/`: workflow, transcription,
  translation, metadata, citation and quality-control guidelines.
- Validation tooling: `tools/metadata/validate_catalog.py`, standard-library
  first, with optional strict JSON Schema validation via `jsonschema`.
- CI: `.github/workflows/validate-metadata.yml` (JSON syntax, schema validation,
  required fields, ID uniqueness, rights-status validity, presence of
  `rights.md`, README/metadata consistency).
- Issue forms for new manuscripts, transcription errors, translation errors,
  rights review requests and general proposals; pull request template with a
  rights checklist.
- First pilot manuscript: `manuscripts/clavicula-salomonis-bnf14783/`
  (*Clavicule de Salamon* / *Clavicula Salomonis*, Bibliothèque nationale de
  France, Français 14783). Recorded at metadata level only, with catalogue data
  marked as reported-pending-verification where it could not be independently
  checked, and with rights questions to BnF left open.

### Known limitations
- `transcription_status` and `translation_status` for the pilot manuscript are
  `not-started`. No transcribed, normalised or translated text is present.
- No facsimile images are included. Terms for redistribution of BnF digital
  surrogates have not been established.
- Automated retrieval from `gallica.bnf.fr` was blocked (HTTP 403, edge
  protection) at the time of record creation, so the pilot metadata rests on
  user-supplied catalogue data plus the public ARK/URL, not on a fresh
  machine-read of the BnF record.
- `catalog/schema/*.json` files are validated by CI, but no JSON-LD or RDF
  serialisation exists yet.
- French/EU/US copyright differences are documented as open questions, not as
  settled legal conclusions.

### Notes
- Repository scaffolding documentation was drafted with AI assistance and
  reviewed by the maintainer; see the disclosure register in `AI_POLICY.md`.
  No AI output was applied to any manuscript text.

[Unreleased]: https://github.com/LuciusGE/ARCANA/compare/v0.1.0...HEAD
[0.1.0]: https://github.com/LuciusGE/ARCANA/releases/tag/v0.1.0
