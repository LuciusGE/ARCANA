# tools/

Scripts and helper utilities. Small, standard-library first, and deliberately few.

| Folder | Purpose | State |
|---|---|---|
| [`metadata/`](metadata/README.md) | Validation and cross-checking of the catalogue | **Implemented** — `validate_catalog.py` runs in CI |
| [`ocr/`](ocr/README.md) | Printed-text recognition pipelines | Empty — no printed material yet |
| [`htr/`](htr/README.md) | Handwritten text recognition pipelines | Empty — by design, see below |
| [`conversion/`](conversion/README.md) | Format conversion: Markdown ↔ TEI, IIIF manifest ingestion | Empty — conventions defined, code not written |

## The rules for code in this repository

1. **Python standard library first.** A dependency is a maintenance liability in a project
   with one maintainer. `jsonschema` is the single exception, and it is optional and
   pinned.
2. **No network calls in tools.** Nothing here contacts a library, downloads an image, or
   scrapes a catalogue. Acquisition is a human decision with a rights review attached
   (`RIGHTS_POLICY.md` rule 6), not a cron job.
3. **No silent failure.** A tool that cannot do its job exits non-zero and says why.
4. **Read-only unless stated.** A validator validates. A converter writes to a new path; it
   does not rewrite the source.
5. **Every tool has a `--help`** that explains what it checks and which policy it enforces.
6. **Secrets never appear in code, tests or fixtures.** See `SECURITY.md`.

## Licensing

Code in `tools/` is MIT (`LICENSES/MIT.txt`). That licence does not extend to any data the
tools process: the records, transcriptions and translations keep their own terms
(`LICENSES/README.md`).

## Why so little code

Because the project's bottleneck is not automation. It is reading manuscripts, checking
rights and reviewing text. A large toolchain would create the impression that the corpus is
being processed when in fact it is being deferred.

The rule for adding a tool: **it must remove work that a person is currently doing badly or
slowly**, and it must be checkable by the person whose work it removes.

## Running the validator

```bash
python3 tools/metadata/validate_catalog.py            # structural checks, no dependencies
python3 tools/metadata/validate_catalog.py --strict   # + JSON Schema (pip install jsonschema)
python3 tools/metadata/validate_catalog.py --json     # machine-readable output
```

This is the same command CI runs, so a passing local run is a strong signal.

## Adding a tool

- Open a `general-proposal` issue describing the work it removes and who does that work
  today.
- Prefer extending `validate_catalog.py` over adding a second validator; two validators will
  disagree.
- Pin any dependency to an exact version and record it in the PR.
- Add a `README.md` in the tool's folder explaining what it checks and which policy it
  enforces.
