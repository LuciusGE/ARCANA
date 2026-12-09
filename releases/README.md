# releases/

Versioned states of the ARCANA dataset.

**State: no release exists yet.** `v0.1.0` is the initial repository state; it is tagged when
the repository is published, and no data package has been produced.

## Why releases matter more here than in a software project

A scholar cites a transcription, not a repository. Six months later the transcription is
corrected — because better images arrived, or because a second reader found forty errors.
Without releases, the citation quietly points at different text.

A release is therefore a **citable state** of the data, not a milestone celebration.

## Versioning

Semantic versioning, applied to the data model and the policies:

| Change | Version bump |
|---|---|
| Schema change that breaks existing consumers (renamed field, new required field, removed value) | **MAJOR** (0.x: minor) |
| New manuscript records, new transcriptions, new translations — additions that break nothing | **MINOR** |
| Corrections to existing records, documentation fixes, metadata typos | **PATCH** |

While the project is at `0.x`, anything may change; that is what `0.x` means. The signal to
the outside world is in `CHANGELOG.md`, not in the number alone.

**A correction to a published transcription is a PATCH with a changelog entry that names
what was wrong.** It is not a silent edit.

## What a release contains

| Item | Included | Note |
|---|---|---|
| Repository tree at the tag | Yes | The authoritative artifact is the git tag |
| `CHANGELOG.md` entry | Yes | What changed, and what did not |
| `catalog.json` snapshot | Yes (in tree) | The index at that moment |
| Schema versions | Yes (in tree) | Schemas are versioned with the repository |
| Facsimile images | **No** | Rights-dependent; never bundled into a release while unresolved |
| Data package (`.zip`/`.tar.gz`) | Not yet | Would contain Markdown + JSON only, no images |

If a data package is ever produced, it contains **text and metadata only**, with a manifest
and checksums, and it states which rights statuses apply to what. A bundle that silently
includes third-party images would be the worst possible artifact to distribute, because it
would be redistributed further.

## Release checklist

- [ ] `CHANGELOG.md` has an entry for the version, with the date.
- [ ] `python3 tools/metadata/validate_catalog.py --strict` passes.
- [ ] `catalog/catalog.json` `record_count` matches reality.
- [ ] Every record's `verification.level` and `pending` are current.
- [ ] No rights record has expired (`RIGHTS_POLICY.md` §3: 180-day rule for `rights-unknown`).
- [ ] No image, secret or private correspondence in the tree.
- [ ] Schema changes documented with migration notes.
- [ ] Git tag annotated: `git tag -a v0.1.0 -m "ARCANA v0.1.0"`.

## Citing a release

> ARCANA, *The Open Digital Library of Esoteric Manuscripts*, v0.1.0 (2026-12-09),
> https://github.com/LuciusGE/ARCANA/releases/tag/v0.1.0

No DOI is registered for any version. If and when a repository archive service mints a DOI,
it will be recorded here — not invented.

## What is not claimed

A release does **not** mean the corpus is complete, the transcriptions are finished, or the
rights questions are resolved. It means: this is the state of the data on this date, and here
is what changed since the last one.
