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

### Fixed — 2026-12-10: editorial CI red on a stale report, and a generator that could eat hand-written files

Two failures with one root: three generators, five derived artefacts, and no single command to run them.

- **CI was failing on `terminology-progress.md` alone.** I had edited `bibliography.json` and `terms.json` and run the
  *atlas* report generator, not the *editorial* one. The freshness check caught it, which is what it is for.
- **New `scripts/refresh_all.py`** runs all five generators (`--check` reports which is stale). One command, one answer.
- **Worse, and found while fixing it:** repeated `--force` runs had silently overwritten the two hand-written dossiers
  (ARCANA-001, ARCANA-002) with generated versions. Both are **restored from `3b94891`** and now carry section 11 pointing
  at the newer material. The builder no longer skips by mere existence: it writes a marker into every dossier it produces,
  and it will not overwrite a file without that marker — not on a normal run, and **not with `--force`**. Only `--adopt`
  may take over a hand-written file.
- Consequence: the CI job's "dossiers are current" check is now real rather than vacuous. It regenerates the eighteen
  generated dossiers in place and diffs; the two hand-written ones are left alone by design.

### Fixed — 2026-12-10: editorial CI red on a stale report, and a generator that could eat hand-written files

Two failures with one root: three generators, five derived artefacts, and no single command to run them.

- **CI was failing on `terminology-progress.md` alone.** I had edited `bibliography.json` and `terms.json` and run the
  *atlas* report generator, not the *editorial* one. The freshness check caught it, which is what it is for.
- **New `scripts/refresh_all.py`** runs all five generators (`--check` reports which is stale). One command, one answer.
- **Worse, and found while fixing it:** repeated `--force` runs had silently overwritten the two hand-written dossiers
  (ARCANA-001, ARCANA-002) with generated versions. Both are **restored from `3b94891`** and now carry section 11 pointing
  at the newer material. The builder no longer skips by mere existence: it writes a marker into every dossier it produces,
  and it will not overwrite a file without that marker — not on a normal run, and **not with `--force`**. Only `--adopt`
  may take over a hand-written file.
- Consequence: the CI job's "dossiers are current" check is now real rather than vacuous. It regenerates the eighteen
  generated dossiers in place and diffs; the two hand-written ones are left alone by design.

### Read — 2026-12-10 (later): the rest of Boudet's open full texts

HAL holds 132 Boudet records; **eight** have a full-text file. One was read earlier today; of the remaining seven,
**five were read** and **two were downloaded but arrived truncated** and are marked `to_obtain` rather than summarised.

- **`hal-03388348`** (2021, *Ad placitum*, pp. 97–104), read in full, and the most useful thing found today: the noun
  *magie* **does not exist in medieval French**, while the adjective *magique* is everywhere from the 12th century;
  Évrart de Conty's c. 1400 division of the magical art into a spiritual part (*nigromance*) and a natural part
  (*magique*); *nigromance* in two senses (necromancy proper, and demon-invoking magic); and the vernacular vocabulary
  this project had been missing — *incantacion*, *enchantement* (laudatory when Virgil's bronze fly is meant),
  *fascinacion*, *ligacion*, *prestige*, *sortilege*, *charme*, *brevet*, *gramaire* = grimoire, *caraux*.
  **Thirteen `frm` terms added** (`TERM-000021`–`000033`), all `strongly_supported`, none `verified` — the senses come from a
  peer-reviewed article quoting editions, not from manuscripts ARCANA has read.
- **`hal-03470250`**, **`halshs-02071348`**, **`halshs-02090989`**, **`hal-02487824`**: read (head and tail, one in full).
  Astrological argument as a political weapon against Pedro de Luna, with a documented debunking of a famous Gerson
  quotation; a 1446 Milanese compilation arguing against the "popular magic" category; the methodological claim that
  science and magic must be studied together; and the print history of the Shepherds' Calendar.
- **`hal-02487826`** and **`halshs-01622414`**: PDFs truncated at 571 KB and 458 KB. Not read, not summarised, and their
  `open_access_url` set to null — the file could not be retrieved intact, so availability is not asserted.
- `read_count` is now **6**; `publication_count` 26; glossary 20 → **33 terms**.

### Read — 2026-12-10 (later): the rest of Boudet's open full texts

HAL holds 132 Boudet records; **eight** have a full-text file. One was read earlier today; of the remaining seven,
**five were read** and **two were downloaded but arrived truncated** and are marked `to_obtain` rather than summarised.

- **`hal-03388348`** (2021, *Ad placitum*, pp. 97–104), read in full, and the most useful thing found today: the noun
  *magie* **does not exist in medieval French**, while the adjective *magique* is everywhere from the 12th century;
  Évrart de Conty's c. 1400 division of the magical art into a spiritual part (*nigromance*) and a natural part
  (*magique*); *nigromance* in two senses (necromancy proper, and demon-invoking magic); and the vernacular vocabulary
  this project had been missing — *incantacion*, *enchantement* (laudatory when Virgil's bronze fly is meant),
  *fascinacion*, *ligacion*, *prestige*, *sortilege*, *charme*, *brevet*, *gramaire* = grimoire, *caraux*.
  **Thirteen `frm` terms added** (`TERM-000021`–`000033`), all `strongly_supported`, none `verified` — the senses come from a
  peer-reviewed article quoting editions, not from manuscripts ARCANA has read.
- **`hal-03470250`**, **`halshs-02071348`**, **`halshs-02090989`**, **`hal-02487824`**: read (head and tail, one in full).
  Astrological argument as a political weapon against Pedro de Luna, with a documented debunking of a famous Gerson
  quotation; a 1446 Milanese compilation arguing against the "popular magic" category; the methodological claim that
  science and magic must be studied together; and the print history of the Shepherds' Calendar.
- **`hal-02487826`** and **`halshs-01622414`**: PDFs truncated at 571 KB and 458 KB. Not read, not summarised, and their
  `open_access_url` set to null — the file could not be retrieved intact, so availability is not asserted.
- `read_count` is now **6**; `publication_count` 26; glossary 20 → **33 terms**.

### Read — 2026-12-10: the first text actually read, and it is Boudet

Boudet's *Entre science et nigromance* remains unobtainable (OpenEdition times out, the archive mirror unavailable,
HAL holds only a bibliographic notice). But HAL did hold a **full-text deposit of another Boudet text**:
« Naissance et conception : autour de la proposition 51 du *Centiloquium* attribué à Ptolémée »
(Droz, 2019, pp. 165–178; `hal-03388551`), 12 pages, 43,849 characters. **Read in full.**

- `PUB-000019` added with `citation_status: read`; `read_count` moves from 0 to **1** — and the record says which
  text that 1 refers to.
- `scholarship/reading-notes/PUB-000019-boudet-2019.md`: the divergence between the authentic Ptolemy (Tetrabiblos
  III.1–2, which admits the moment of conception is practically unknowable and resorts to rectification) and the
  pseudo-Ptolemaic proposition 51 (which asserts a strict correspondence); five Latin translations with their base
  manuscripts; the *Trutina Hermetis* appendix, its three gestation schemas (258/273/288 days), and Boudet's argument
  that Abraham ibn Ezra introduced or inspired it in the Latin West. Also his counter to the "oriental origin" reading:
  Vettius Valens has an analogous method, so the Hermes attribution is not a marker of eastern provenance.
- The Boudet-2006 note gains a §9 that states precisely what this reading does **not** settle: nothing in it touches
  the book's thesis about the science/nigromance boundary, nor its treatment of Picatrix or Ars notoria.
- `SRC-000010` records the HAL PDF as a grade-B source that was actually read.

### Added — 2026-12-10 (final): resource search for the empty works, and a scope decision

**Resource search.** Ten works without any digital object were searched systematically against the
Wellcome catalogue API (the only working bibliographic endpoint from this machine; Harvard 403,
e-rara SRU 404, Gallica/LOC/NLI/Europeana/IA/HathiTrust blocked). Result: **ten catalogue records
added** (`DRES-000014`–`000023`) for ARCANA-007, 008, 013, 016, 020 — all `metadata_only`, because the
API exposes no digitised item for them. ARCANA-004, 010, 011, 012 still have nothing: the log records
the queries and says why, and distinguishes "no hit" from "false positives" (the Zohar query returns
Danah Zohar and Noam Zohar) and from "rejected" (a generic 'Hermes Trismegistus.' record whose identity
with the Asclepius could not be established).

`digital-resources/search-log-2026-12-10.json` records sources, endpoints, queries and the outcome per
work; `works.json` gains `resource_search` and the dossiers print it under §11, so a work with no
object now says *what was tried*, not just that something is missing.

**Scope decision.** `digitization/` is re-positioned from a workstream to a tool: `PROJECT_CHARTER.md`
§2.1 makes the limitation binding, `DIGITIZATION_POLICY.md` §1.0 states the three conditions an object
must meet before the pipeline may touch it, and both READMEs carry the notice. Page counts stop being a
progress metric. This is the written form of what the audit showed: four phases, 205 indexed pages, zero
transcriptions — the bottleneck was the premise.

### Added — 2026-12-10 (later): two more notes, and a new category of "not read"

- `scholarship/reading-notes/PUB-000004-boudet.md` and `PUB-000017-broedel.md`. For both, the book and
  any full review proved unreachable (OpenEdition host timeout; Manchester Hive 403 on chapters; TMR has
  no review of either). Rather than write a plausible summary, the notes contain what can be established:
  the bibliographic record and a **table of contents reconstructed from Crossref chapter records**, with
  page ranges and chapter DOIs.
- The notes separate three things explicitly: what the record establishes, what the *structure* implies
  (e.g. Boudet's 74-page chapter on theological and juridical norms, or Broedel's 61 pages on the
  formation of belief against 25 on origins — a book about how a belief formed, not a book history), and
  what only the book can settle.
- Each note ends with a fixed reading plan naming the chapters to read first for ARCANA's purposes and
  the single question to extract from them.
- `publications.json` gains `reading_notes_count: 3`. `read_count` remains **0**.

### Added — 2026-12-10: first reading note, and an honest refusal to fake one

- **`scholarship/reading-notes/PUB-000001-klaassen.md`**: a reading note on Klaassen, *The Transformations
  of Magic*. The monograph could not be obtained (De Gruyter 202, JSTOR stub, Google Books unreachable,
  OpenEdition timeout), so the note is built on a **full open-access review** (TMR 13.11.09, David J.
  Collins) and says so in its first paragraph. Every thesis point is attributed to the reviewer; the
  questions the review cannot answer are listed as open.
- **`sources/sources.json`**: the source layer, finally populated — nine records for pages and APIs this
  project has actually read, with access dates, grades and what each supports.
- **`publications.json`** gains `reading_note` and `secondary_reading` (what a review can and cannot
  support). `read_count` remains **0**; a new `review_read_count` is 1. The distinction is the point.
- Schemas and the atlas validator extended: a publication may carry `secondary_reading` only with an
  explicit `can_support` / `cannot_support`, and source records must state what they support.

**Findings from the review worth recording:** Klaassen's thesis is that image magic and ritual magic
followed opposite trajectories 1300–1600, and that the *Speculum astronomiae* constrained scribal
judgement of image magic while ritual magic, having no place on the shelf or in the schools, survived by
being unstable. The reviewer objects that "Renaissance" and "learned" are our categories, not theirs.
The review also confirms the corrected subtitle (*Illicit*, not *Illegitimate*) and lists the texts the
book treats — *Picatrix*, *Speculum astronomiae*, *Ars notoria*, Ficino's *De vita*, Agrippa's *De occulta
philosophia* — which links it to ARCANA-003, 006 and 007.

### Verified — 2026-12-10: the eighteen publication targets, checked against Crossref/OpenAlex

- 9 records now `metadata_verified` with a DOI: Klaassen, Davies, Kieckhefer, Boudet, Mathers, Copenhaver,
  Robbins/Loeb, Broedel, Jung (CW vol. 12).
- 6 records shown to exist but not DOI-indexed as books, each with review evidence: Page, Pingree,
  Hedegård, Scholem, Matt, Nock–Festugière.
- 2 unresolved: Véronèse's *Ars notoria* volume (nearest hit is a different book by the same editor) and
  Gollancz 1903 (nearest hit is his ODNI biography).
- **Four errors in ARCANA's own records found and corrected**: the Klaassen subtitle is *Illicit*, not
  *Illegitimate*; the Mathers DOI belongs to the 2012 Cambridge reissue, not the 1889 printing; the Jung
  record should cite Collected Works vol. 12; Broedel's DOI points at the 2018 online edition while the
  citation year should remain the print year.
- **Method finding, recorded in `scholarship/verification-2026-12-10.md`:** the first matching pass
  "confirmed" four records against *book reviews* (AHR, Speculum, Classical Philology, a Routledge
  chapter). Review titles contain the book title, so similarity is high and type-blind matching fails.
  A type/container filter removed every false positive.
- `read_count` remains **0**. Metadata verification is not reading, and the file says so.

### Added — Phase V: strategic transformation (2026-12-10)

**Repositioning.** ARCANA becomes *The Esoteric Manuscripts & Scholarship Research Atlas*: a system
that discovers, verifies and connects existing digitization and scholarship, rather than one that
digitises and translates at scale. New: `PROJECT_CHARTER.md` (v2.0), `SOURCE_POLICY.md`,
`RESEARCH_POLICY.md`; README carries the repositioning banner and the honest status summary.

**Data architecture.** `catalog/works/works.json` becomes the canonical work registry (20 records,
full §7 field set, IDs unchanged); `catalog/core-20/` is retained unchanged as the valid Phase I
record. Five new schemas (`schemas/`): work, digital-resource, publication, institution, source.
`scripts/validate_atlas.py` enforces id uniqueness, cross-reference resolution, dossier existence,
and the rule that a DOI may not appear on an unverified publication.

**New layers.** `digital-resources/` (35 institutions with the reachability actually observed, 13
digitized objects with access status separated from rights); `scholarship/publications.json` (18
targets, **all `to_obtain`, 0 read**); `entities/`, `sources/`, `research-guides/`,
`catalog/candidate-works/`.

**Twenty dossiers.** `catalog/works/<id>/README.md`. Two were written by hand (001, 002); eighteen
were assembled by `scripts/build_work_dossiers.py` from the hand-written Phase I prose plus the new
data layers, and each states which parts are carried over.

**Seven reports**, generated from data: audit, positioning, migration, discovery, legacy
integration, quality, roadmap.

### Phase V findings worth recording
- The audit's headline: four phases produced 205 indexed pages, 13 object records, **0
  transcriptions, 0 translations**; the bottleneck was the premise, not the effort.
- **The scholarship layer has read_count 0.** It is a structured target list, and saying so is the
  only way it can later become a literature review without having lied first.
- **Eight works still have no digital object**, and each dossier says why rather than gesturing at
  a search.
- Reachability was probed once, on one machine: 12 institutions returned 403/challenge/timeout.
  Recorded as a property of that network, not of the institutions.

### Added — Phase IV (2026-12-10)

**Editorial infrastructure (`editorial/`)**
- `EDITORIAL_POLICY.md`: provenance, uncertainty-as-content, no fabrication, honest status, and the
  prohibition that governs the phase — *no translation is made from an image*.
- `policies/`: seven standards (translation, annotation, collation, terminology, citation,
  transparency, quality control).
- Schemas: translation segments, annotations, terms, witnesses, variants, entities, relations,
  bibliography.
- `glossary/`: 20 seed terms with etymology, labels, certainty and sources; 13 conceptual relations;
  a generated multilingual index.
- `knowledge-graph/`: 62 entities, 56 relations, SKOS export; `related_to` restricted to
  `editorial_classification`; no `owl:sameAs` anywhere.
- `collation/`: 20 witnesses registered, 0 variants — because no witness is transcribed.
- `references/`: 16 bibliography entries, every one grade- and status-labelled.
- `scripts/`: six validators over a shared library, plus a report generator; CI workflow with eight
  steps.

### Phase IV findings worth recording
- **Zero works are ready for scholarly translation.** 0 at grade A or B; 8 blocked by rights or source
  (D); 12 with no usable digital text (E). The audit is generated from the data, not narrated.
- **The pilot's translation is a demonstration, not a translation.** Four segments of BnF's catalogue
  description, marked `pipeline_demonstration: true`. It states out loud that the *Clavicula
  Salomonis* has not been translated, and why: no transcription exists.
- **One substantive finding from a title line.** The catalogue records the manuscript as *mise de
  latin en françois* — a French translation of a Latin text — which places the object in the vernacular
  reception of the tradition rather than in its Latin transmission (annotation ANN-000002).
- **No variants, and that is the correct number.** Twenty witnesses registered; a variant requires two
  witnesses transcribed at `human_corrected`; none is transcribed.

### Added — Phase III (2026-12-10)

**Digitization infrastructure (`digitization/`)**
- `DIGITIZATION_POLICY.md`: the processing gate (rights row per object, per act), source hierarchy,
  file-handling rules, the four transcription layers, the five verification statuses, and eleven
  explicit prohibitions.
- `PIPELINE_OVERVIEW.md`: thirteen stages (S0 discovery → S13 publication), an earned-transition state
  machine, and the recorded stop point for every object.
- `acquisition/`: protocol (identify → check permission → log → fetch), source register (9 sources with
  observed reachability), acquisition log (6 attempts, 4 successful).
- `manifests/`: object manifest (12 objects), page manifest (53 pages indexed for one object, 3
  inspected), page-manifest schema, and a checksum file.
- `image-processing/`: preprocessing policy and a full parameter set with `applied_to: []` — no image
  has been processed, and the file says why each operation would be used.
- `transcription/`: the four-layer standard, diplomatic conventions for the pipeline, and a
  normalization policy whose constraint is reversibility.
- `models/`: model register (six records, all `processing_mode: not_run`) and the tool comparison.
- `quality-control/`: CER/WER policy with explicit comparison modes, a 13-category error taxonomy
  built for this corpus (abbreviation marks, sigilla, mixed script, hand confusion), and an
  evaluation-report convention with no reports yet.
- `scripts/`: seven working tools, each tested against real or fixture input.
- `.github/workflows/validate-digitization.yml`: 1365 checks covering manifest consistency, state
  claims, rights linkage, no-committed-images, file size and secret patterns.

### Phase III update — 2026-12-10, later the same day

The maintainer supplied a Gallica PDF for the pilot shelfmark. What it changed:

- **Added** `bnf-fr14783-pdf` as a second digital object (register row
  `rr-bnf-fr14783-pdf-2026-12-10`) because its identifier is `ark:/12148/btv1b10855360r`, not the
  `btv1b9061405q` the record had used. Both are kept; their relationship is unverified.
- **Read BnF's reuse statement**, reproduced verbatim on page 2 of the object's own PDF: non-commercial
  and academic reuse free with the source mention; commercial reuse licensed; Gallica declared a
  database protected under CPI L.341-1 ff. Recorded in `rights/INSTITUTION_TERMS.md` §2.1 with the
  answer to each of the eight open questions.
- **Conclusion moved** from `METADATA_AND_LINK_ONLY` to `TEXT_PUBLICATION_ALLOWED` for this object —
  on a verbatim institutional statement, not on the work's age. Image redistribution stays `unknown`.
- **Pilot record refined**: shelfmark confirmed from the file itself; `verification.level` raised to
  `partially-verified`; `rights_status` moved from `rights-unknown` to `institution-terms`.
- **Page index built from the PDF**: 152 pages (2 front-matter pages with a text layer, 150 image
  pages), indexed page by page with dimensions and effective resolution; two pages inspected visually
  and checksummed.
- **Two discrepancies recorded, neither resolved**: 150 image pages against the catalogue's 142; and
  1024 px / ~72 dpi images against the 300 ppi threshold this project requires for diplomatic
  transcription.
- Still **no transcription**: no OCR/HTR engine is available, and the delivered resolution would not
  support a scholarly one even if it were.

### Phase III findings worth recording
- **No OCR/HTR engine exists in the build environment** and none could be installed (no tesseract, no
  package manager, no compiled wheels obtainable). No machine draft, CER or WER was produced, and no
  tool was compared on this corpus's own pages. Recorded as `MODEL-0006` rather than glossed over.
- **The project's own pilot could not be digitized**: `gallica.bnf.fr` returns HTTP 403 for the object
  page and for `/iiif/ark:/12148/…/manifest.json`. The pilot remains `rights_blocked` at acquisition.
- **A substitute object was carried to S7**: BSB Clm 30010, IIIF v2 manifest read (53 canvases;
  metadata `14. Jh.`, `20 Bl. - Pergament`, `21 x 15 cm`), three pages fetched at 1200 px, checksummed
  and inspected (867×1199, 848×1199, 848×1199, RGB JPEG), all 53 canvases indexed.
- **53 canvases against 20 described leaves (40 sides)** is an unexplained surplus of 13 images,
  recorded as a discrepancy rather than resolved by assuming targets and covers.
- **No image is committed.** Three files exist only in an ephemeral working directory, with their
  SHA-256 values recorded so a re-acquisition can be compared byte for byte.

### Added — Phase II (2026-12-09)

**Rights review system (`rights/`)**
- `RIGHTS_REVIEW_GUIDE.md`: review method, evidence standards, how to handle blocked sites.
- `RIGHTS_REVIEW_TEMPLATE.md`: an object-agnostic review form (identification, underlying work,
  digital surrogate, permitted acts, institutional terms, jurisdictional check, conclusion).
- `RIGHTS_DECISION_MATRIX.md`: seventeen separately determined acts, nine restrictive rules
  (silence is not permission; statement ≠ licence; Public Domain Mark ≠ CC0 waiver; inference ≠
  training; age does not raise confidence), six conclusion codes and their precedence.
- `RIGHTS_JURISDICTION_NOTES.md`: France, EU, US, China as checklists, with the questions that
  must be marked `Legal review required`.
- `INSTITUTION_TERMS.md`: terms as actually read — BnF (unread, HTTP 403), BSB (Public Domain Mark
  observed, download conditions unread), e-rara (PDM observed, terms unread), British Library
  (clauses 6.5 and 8.2 quoted), Vatican (authorisation required, quoted), LOC/NLI/Europeana
  (blocked), e-codices (timeout), Wellcome (no licence exposed by the catalogue API).
- `register/rights-register.{json,csv}` + `rights-register.schema.json`: twelve digital objects,
  32 fields each, one value per act, `unknown` blocking.
- `reviews/BNF-FR14783.md` and `reviews/remaining-work-reviews.md`: the pilot's full review and the
  consolidated list of what remains, including five draft permission requests.
- `references/official-rights-sources.md` and `references/rights-glossary.md`.

**Core Collection Phase I (`catalog/core-20/`)**
- `core-20.json`: twenty work-level records, schema-validated, bilingual titles.
- `individual/01…20`: one file per work with Chinese historical summary, authorship and dating,
  editions and witnesses, digital resources, rights summary, permitted operations, open questions
  and a typed bibliography.
- `core-20.csv`, `core-20.md` (generated summary table), `source-register.md` (every URL, its HTTP
  status and what it established).
- `catalog/editions/editions.json`: 41 object-level entries (28 printings/editions, 13 digital or
  catalogue-level objects).
- `catalog/schema/core-20.schema.json`, `research/selection-criteria.md`.

**Tooling and CI**
- `tools/metadata/validate_core20.py`: twenty-record count, id uniqueness and sequence, title
  completeness, source typing, discovery-status consistency, resource id uniqueness, rights-row
  linkage, RightsStatements URI form, licence URI form, no-PD-without-basis, no-redistribution
  inferred from availability, URL provenance, and CSV/Markdown/editions agreement.
- `tools/metadata/build_core20_outputs.py`: regenerates the derived views from the JSON;
  `--check` fails CI when they are stale.
- Workflow extended with the core-20 validation and the derived-view freshness check.

### Findings worth recording
- No digital object in the register reaches `IMAGE_REDISTRIBUTION_ALLOWED`. Twelve objects are
  registered, zero are cleared for redistribution.
- Three objects carry a Public Domain Mark, which asserts copyright status and grants nothing; all
  three remain `unknown` for redistribution until the institutional terms page is read.
- One object (Vatican, Reg. lat. 1283a) is `not_allowed` for image reproduction on the strength of
  the institution's own published sentence.
- Nine of twenty works could not obtain an official catalogue record during this review; CI reports
  them as warnings rather than errors, because inventing the record would violate the project's
  own rules.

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
