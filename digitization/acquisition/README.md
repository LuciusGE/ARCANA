# acquisition/

How files are obtained: from whom, under what permission, on what date, with what result.

Three artefacts, and they answer different questions:

| File | Answers |
|---|---|
| `acquisition-protocol.md` | *How* an acquisition is performed, in order, with the rules that make it repeatable |
| `source-register.json` | *What sources exist* — every institution, portal and API used, with its terms URL and what it can give |
| `acquisition-log.csv` | *What was actually done* — one row per acquisition attempt, successful or not |

A fourth artefact lives elsewhere: the per-object permission itself is in
`../../rights/register/rights-register.json`. This folder never decides permission; it records that
permission was checked and what came of the check.

## The order is not negotiable

```
 1. read the register row for the object
 2. confirm the specific act is allowed (or allowed_with_conditions, conditions met)
 3. write the log entry: what you are about to fetch, from where, under which permission
 4. fetch
 5. append the result to the same log entry: HTTP status, bytes, checksum
```

Step 3 before step 4 is the whole point. A log written afterwards records what happened; a log
written before records what was authorised, and the difference between those two documents is the
difference between an audit trail and a diary.

## What "acquisition" covers

- fetching a IIIF manifest and reading its structure
- fetching page images (whole object, or a sample)
- fetching a PDF
- recording the institutional metadata that came with them
- computing checksums
- recording failures, partial deliveries, and count mismatches

What it does **not** cover: preprocessing (that is `../image-processing/`), recognition (that is
`../transcription/` and `../models/`), and publication.

## Source register vs acquisition log vs manifest

| Question | File |
|---|---|
| "Which institutions may I approach, and on what terms?" | `source-register.json` |
| "Did we actually fetch this, when, and what came back?" | `acquisition-log.csv` |
| "What do we now hold, page by page?" | `../manifests/page-manifest.json` |

Conflating them produces the usual mess: a log that doubles as a source list, a manifest that
quietly omits the failures, and no way to tell whether a missing page was never delivered or was
deleted later.

## Current state (2026-12-10)

| Source | Reachable | Objects acquired |
|---|---|---|
| Bayerische Staatsbibliothek (digitale-sammlungen.de, IIIF v2) | **yes** | 1 (`bsb-clm30010`, 3-page sample) |
| e-rara | yes (object pages) | 0 — terms unread, no download permission |
| Wellcome Collection (catalogue API) | yes (metadata only) | 0 |
| Bibliothèque nationale de France (Gallica) | **no — HTTP 403** | 0 |
| Library of Congress | **no — HTTP 403** | 0 |
| National Library of Israel | **no — HTTP 403** | 0 |
| e-codices | **no — timeout** | 0 |
| Europeana | **no — HTTP 403** | 0 (and it would be a pointer, not a source) |

One acquisition out of twelve attempted objects is a poor ratio and an accurate one. It is also
the reason the pipeline's first real test was on a Bavarian manuscript rather than on the project's
own pilot: the pilot's institution is unreachable from this environment, and proceeding without it
is better than loosening the rule that says so.
