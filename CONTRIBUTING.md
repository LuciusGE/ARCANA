# Contributing to ARCANA

Thank you for considering a contribution. ARCANA is built on the assumption that
many people, working in different languages and on different manuscripts, can
produce something more reliable than any one of them alone — provided the process
keeps track of who did what, on what basis, and with what uncertainty.

This document explains what is welcome, what is not, and how a change gets merged.

Read `RIGHTS_POLICY.md` and `AI_POLICY.md` before your first pull request. They are
not boilerplate; they are the reason some contributions get closed.

---

## 1. What you can contribute

| Contribution | Where it goes | Review needed |
|---|---|---|
| **Manuscript discovery** — a manuscript not yet in the catalogue | `general-proposal` issue, then a record | Maintainer + rights review |
| **Catalogue data** — shelfmark, date, extent, provenance, from a citable source | `manuscripts/<id>/metadata.json` | Maintainer; source must be cited |
| **Rights investigation** — reading an institution's terms and recording them | `manuscripts/<id>/rights.md` | Rights reviewer |
| **Transcription** — diplomatic or normalised | `manuscripts/<id>/transcription/` | Second reader required |
| **Translation** — into any language | `manuscripts/<id>/translations/<lang>/` | Reviewer competent in target language |
| **Collation** — comparison of witnesses | `manuscripts/<id>/collation/` | Second reader required |
| **Research** — context, terminology, historiography | `research/**` | Maintainer |
| **Terminology** — glossaries, term identifications | `research/terminology/` | Maintainer + domain check |
| **Software** — validators, converters, HTR/OCR helpers | `tools/**` | Maintainer; stdlib-first, no heavy deps |
| **Documentation** — corrections, clarity, translations of the docs themselves | `documentation/**` | Maintainer |

If your contribution does not fit one of these, open an issue first. A short
conversation before writing 2,000 lines is always cheaper than a review afterwards.

## 2. Before you start

1. **Search existing issues and `catalog/catalog.json`.** The manuscript may already
   be recorded, possibly under a different title.
2. **Identify the object, not the text.** ARCANA catalogues physical objects. If you
   have found "the Clavicula Salomonis", you have found a text that exists in many
   manuscripts; the contribution is a specific manuscript, with a shelfmark.
3. **Check the rights.** If the only thing you have is a scan you found somewhere,
   the contribution may be the *bibliographic record* rather than the scan. That is
   still valuable.
4. **For a new manuscript,** open the `new-manuscript` issue form. It asks the
   questions the review will ask anyway.

## 3. Working with git

```bash
git clone git@github.com:LuciusGE/ARCANA.git
cd ARCANA
git checkout -b record/<manuscript-id>        # a new manuscript record
# or: git checkout -b fix/<manuscript-id>-<topic>
# or: git checkout -b docs/<topic>
# or: git checkout -b tool/<topic>
```

Branch naming: `record/…`, `fix/…`, `docs/…`, `tool/…`, `rights/…`, `translation/<lang>/…`.

**Commit messages** — a short imperative subject, then a body explaining the source
and the reasoning:

```
Add BnF fr. 14783 pilot record

Catalogue data taken from the BnF record via Gallica (consulted 2026-12-09).
Date and extent recorded as reported, not independently verified; added to
verification.pending. Rights left as rights-unknown pending BnF clarification.
```

Rules:

- one logical change per commit; do not mix a transcription with a schema change;
- never commit generated files, caches or large binaries (see `.gitignore`);
- never rewrite published history (`push --force` on `main` is prohibited);
- sign your work if you can (`git commit -S`), but it is not required.

### Developer Certificate of Origin

By contributing, you certify that you have the right to submit the work under the
licence that applies to its content type, and that — to the best of your knowledge —
it is your original work or is compatible with the terms recorded in `rights.md`.
ARCANA uses this statement in place of a Contributor Licence Agreement, because a
CLA would add friction without adding protection for a project of this size.

Add this line to each commit you author:

```
Signed-off-by: Your Name <you@example.com>
```

`git commit -s` does it for you.

## 4. Pull request process

1. **Open the pull request against `main`** and fill in the template. The rights
   checklist in it is mandatory, not decorative.
2. **CI must pass** — JSON syntax, schema validation, ID uniqueness, required
   fields, rights-status validity, presence of `rights.md`, README/metadata
   consistency. `tools/metadata/validate_catalog.py` runs the same checks locally.
3. **Review.** One maintainer approval is required. Text contributions also need a
   second reader (transcription, translation or collation), credited by name.
4. **Revisions.** Reviewers may ask for smaller commits, better sourcing, or a
   downgrade of a claim from verified to reported. Accept the downgrade; it is
   usually right.
5. **Merge.** Squash-merge for record and documentation changes, preserving the
   commit body. The `CHANGELOG.md` entry is added by the maintainer at release, not
   by each contributor.

Typical review time is measured in days to weeks, not hours. This is an unfunded
project; please be patient rather than pinging repeatedly.

## 5. Review criteria

A reviewer will ask, in roughly this order:

1. **Is the object identifiable?** Institution, shelfmark, and a persistent
   identifier or URL. Without these, the record cannot be checked and will not be
   merged.
2. **Is every claim sourced?** Dates, extents, provenance, attributions and
   bibliography need a source. "Common knowledge" is not a source in this field,
   where common knowledge is frequently a nineteenth-century error.
3. **Is the rights position recorded, and honestly?** A rights record that asserts
   more than the evidence supports is worse than one that says "unknown".
4. **Is the uncertainty visible?** `verification.level`, `verification.pending`,
   `[unclear]` markers, dated bibliography entries.
5. **Is machine output labelled?** Model, version, date, purpose, review level.
6. **Is the text actually the manuscript's?** Not a modern edition's text with the
   manuscript's shelfmark attached.
7. **Does it break anything?** Schema validity, existing ids, existing links.

## 6. Transcription standards

Full detail in `documentation/transcription-guidelines.md`. The essentials:

- **Diplomatic transcription** preserves the manuscript's spelling, abbreviations,
  capitalisation, word division, line breaks and folio boundaries. It is not
  "cleaned up".
- **Normalised transcription** resolves abbreviations and standardises word division
  and punctuation, and is kept in a separate file. Never overwrite the diplomatic
  text with the normalised one.
- **Every text maps to the page.** Folio or page markers at every page break, line
  breaks preserved in diplomatic text.
- **Uncertainty is marked**, using the controlled markers in `AI_POLICY.md` §4.
  Never guess silently. `[unclear]` is a scholarly result; an invented word is
  misconduct.
- **Expansions** are marked (`ꝑ` → `p[er]`) or documented in a table. Do not expand
  silently.
- **A second reader compares the text to the image.** The reviewer's name goes in
  the file header.

## 7. Translation standards

See `documentation/translation-guidelines.md`. The essentials:

- translate **from the diplomatic or normalised transcription**, and say which;
- **technical vocabulary** — *clavicula*, *sigillum*, *oratio*, *consecratio* — is
  translated consistently and, where contested, glossed rather than smoothed over;
- **do not modernise ritual content** into contemporary occult vocabulary, and do not
  import vocabulary from modern published grimoires;
- **untranslatable or ambiguous passages** are translated literally with a note,
  not paraphrased into fluency;
- a **reviewer competent in the target language** checks the translation; the
  reviewer is credited;
- if machine translation was used for a first draft, the file header says so.

## 8. What gets a pull request closed

- Facsimile images without a recorded rights basis permitting redistribution.
- Transcription or translation copied from a modern edition, or from another
  project, without declaration and without a rights basis.
- Machine output presented as human-verified.
- Invented metadata: a plausible date, a plausible author, a plausible shelfmark.
- Merging different witnesses into one unmarked text.
- Secrets, tokens, private correspondence or personal data in any file.
- Bulk-harvested material that bypassed an institution's terms or rate limits.
- Reformatting the whole repository in one unreviewable commit.
- Adding a heavy dependency for a task the standard library already does.

If in doubt, open an issue and ask before writing the code or the text.

## 9. Attribution

Contributors are credited:

- in the file they contributed (`transcribed-by:`, `translated-by:`,
  `reviewed-by:` in the header);
- in `metadata.json` under `contributors`, with role and date;
- in release notes for substantial contributions.

Credit is by the name or handle you choose. Pseudonymous credit is fine. ARCANA does
not require your legal name, your email address, or any affiliation.

## 10. Language of contribution

English is the working language of the repository's documentation and issues, so
that review is possible for everyone. Transcriptions and translations are of course
in their own languages, and issues written in Chinese, French, German, Italian,
Spanish, Arabic or Hebrew will be answered — possibly with machine assistance and a
disclosure of that assistance.

---

*Questions about contributing: open a `general-proposal` issue. Questions about
rights: use the `rights-review` form. Security: see `SECURITY.md`.*
