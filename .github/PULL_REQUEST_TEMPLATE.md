# Pull request

<!--
One logical change per pull request. If this PR mixes a schema change with a
transcription, split it: reviewers cannot review two kinds of change at once, and
a rights problem in one half blocks the other.
-->

## What this changes

<!-- One or two sentences. What is different after this PR? -->

## Type of change

- [ ] New manuscript record
- [ ] Correction to an existing record (metadata, status, date, attribution)
- [ ] Transcription (diplomatic / normalised)
- [ ] Translation
- [ ] Collation or annotation
- [ ] Rights record (`rights.md`) or rights determination
- [ ] Schema or controlled vocabulary change
- [ ] Policy or governance document
- [ ] Documentation or method
- [ ] Tooling

## Records affected

<!-- Manuscript ids, or "none" for documentation/tooling changes. -->

| Record id | What changed |
|---|---|
|  |  |

## Evidence and sources

<!--
For metadata: where does each new or changed value come from? A catalogue URL, a
printed catalogue with page, an inspection of the object.
For text: which images, at which URLs, read on which date?
"I checked" is not evidence a reviewer can repeat; give them something to repeat.
-->

## Rights checklist — mandatory

- [ ] I have read `RIGHTS_POLICY.md`.
- [ ] The record's `rights.md` addresses all seven layers, or this PR does not touch a record.
- [ ] **No facsimile image is included** unless `rights.md` records a basis that permits
      redistribution. (A free download is not such a basis.)
- [ ] No text from a modern edition, critical edition or published translation is included
      without a declared debt in the transcription header and in `collation/`.
- [ ] No institutional terms statement, watermark or credit line has been removed, cropped
      or altered.
- [ ] The institution is not described as a partner, sponsor or endorser.
- [ ] No secret, token, credential, private correspondence or personal data is included.

## Provenance checklist — for text contributions

- [ ] The file header is complete: provenance, coverage, verification level.
- [ ] Coverage is stated, and it is true (this file does not claim more pages than it has).
- [ ] Uncertainty markers (`[unclear]`, `[illegible]`, `[lacuna]`, `[supplied]`) are used,
      and used honestly.
- [ ] If machine output is involved: model, version, date, purpose and review level are recorded.
- [ ] A second reader has compared the text to the image, and is named in the header.
- [ ] `transcription_status` / `translation_status` in `metadata.json` match what actually exists.

## Validation

- [ ] `python3 tools/metadata/validate_catalog.py --strict` passes locally.
- [ ] `catalog/catalog.json` is updated and consistent with the record.
- [ ] `CHANGELOG.md` — not needed per PR; the maintainer adds it at release.

```
paste validator output here
```

## Anything a reviewer should be suspicious of

<!--
Optional but valued. Which page was hardest? Which field are you least sure about?
Which reading would you bet against? Naming your own weak points gets them checked,
which is the entire purpose of review.
-->
