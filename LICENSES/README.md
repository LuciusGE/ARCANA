# Licensing at ARCANA

ARCANA does **not** apply one licence to the whole repository. A single root
`LICENSE` file would be read as covering historical manuscripts, third-party
facsimiles and modern editorial work alike, and that reading would be wrong in
every one of those cases. Licensing is therefore **layered by content type**,
and each content type states its own terms.

If you are unsure which terms apply to a file, open the `README.md` of the
directory that contains it, or the `rights.md` of the manuscript folder. When
the two disagree, the `rights.md` of the specific manuscript prevails for
material derived from that manuscript.

## Layer map

| Content layer | Typical files | Terms | Authority |
|---|---|---|---|
| Software, scripts, CI configuration | `tools/**/*.py`, `.github/**` | **MIT** | `LICENSES/MIT.txt` |
| Project documentation written by ARCANA | `README.md`, `documentation/**`, policy files | **CC BY 4.0** | `LICENSES/CC-BY-4.0.txt` |
| Original descriptive metadata created by ARCANA | `catalog/catalog.json`, `manuscripts/**/metadata.json` | **CC0 1.0** | `LICENSES/CC0-1.0.txt` |
| Original transcriptions and collations | `manuscripts/**/transcription/*.md`, `collation/**` | **CC BY 4.0** | `LICENSES/CC-BY-4.0.txt` |
| Original translations | `manuscripts/**/translations/<lang>/**` | **CC BY 4.0** | `LICENSES/CC-BY-4.0.txt` |
| Original research notes and annotations | `annotations/**`, `research/**` | **CC BY 4.0** | `LICENSES/CC-BY-4.0.txt` |
| Facsimile images and image derivatives | `manuscripts/**/images/**` | **Terms of the holding institution** — never relicensed by ARCANA | `manuscripts/**/rights.md` |
| Third-party text, catalogues, bibliographies, datasets | any imported material | **Terms of the original publisher** — never relicensed by ARCANA | `manuscripts/**/rights.md`, `RIGHTS_POLICY.md` |

Two rules follow from this table and are not negotiable:

1. **No licence in this directory can grant rights that ARCANA does not hold.**
   A CC BY 4.0 statement attached to a transcription does not extend to the
   underlying manuscript, and it does not extend to any facsimile of that
   manuscript.
2. **Absence of a licence notice is not permission.** Files with no explicit
   statement are governed by the default in this table for their content type;
   imported third-party material without a documented rights basis is treated as
   `rights-unknown` and must not be redistributed.

## Licence texts in this directory

| File | Licence | Source of the text |
|---|---|---|
| `MIT.txt` | MIT | https://opensource.org/license/mit |
| `CC-BY-4.0.txt` | Creative Commons Attribution 4.0 International | https://creativecommons.org/licenses/by/4.0/legalcode.txt |
| `CC0-1.0.txt` | Creative Commons CC0 1.0 Universal | https://creativecommons.org/publicdomain/zero/1.0/legalcode.txt |

The three files are **verbatim copies** of the official texts, retrieved on
2026-12-09. ARCANA does not paraphrase, abridge, translate or "simplify" licence
texts, because a modified licence text is not that licence. Each file contains a
short scope note below a `---` separator; the note is ARCANA commentary and is
not part of the licence.

If a licence text here is ever suspected of drifting from the official version,
the official URL above is authoritative and the local copy is to be replaced.

## Why no CC BY-SA, CC BY-NC or CC BY-ND in this directory

`RIGHTS_POLICY.md` defines all seven Creative Commons statuses as valid
*recorded states* for third-party material. Only CC0 and CC BY 4.0 are used as
*outgoing* licences for ARCANA's own work, because:

- **CC BY-SA** would force share-alike terms onto downstream scholarly reuse
  that ARCANA cannot police, and would collide with institutions whose own terms
  are not share-alike compatible;
- **CC BY-NC** would make ARCANA's output non-free for university press and
  commercial academic publishing, which is a large part of the intended audience;
- **CC BY-ND** would forbid the annotated, corrected and collated derivative
  editions that are the point of the project.

Where a source institution requires one of these terms, ARCANA records the term
in `rights.md` and complies with it, rather than relicensing the material.

## Contributing under these terms

By opening a pull request you agree that your contribution is licensed under the
terms in this table for its content type. You must have the right to grant that
licence. Do not paste text, metadata or images from a source whose terms you have
not recorded. See `CONTRIBUTING.md` and `RIGHTS_POLICY.md`.
