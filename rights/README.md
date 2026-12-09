# rights/

The rights review system. This folder is where ARCANA records **what it is allowed to do
with each specific digital object**, and why.

It is not a licence summary. A licence file says what a rights holder offers; this system
records what a particular project may actually do with a particular file, on a particular
date, on the strength of particular evidence.

---

## The problem this system solves

In a corpus of five-hundred-year-old books, almost every rights mistake comes from one of
four conflations:

1. **"The work is old, so the file is free."** The text may be public domain; the
   photograph of it usually is not, and is governed by the holding institution's terms.
2. **"It is free to view, so it is free to republish."** Access is not redistribution.
   A viewer URL is not a licence.
3. **"The institution says Public Domain, so everything is permitted."** A Public Domain
   Mark asserts something about copyright. It says nothing about contract terms, database
   rights, or a partner institution's conditions.
4. **"It is one licence, applied once."** The same object may be readable, downloadable,
   OCR-able, AI-processable and republishable under four different answers.

So ARCANA does not assign one rights label to a manuscript. It assigns a **matrix**: for
each digital object, each specific act is separately determined, with evidence, or left
explicitly `unknown`.

## Structure

| Path | Purpose |
|---|---|
| `RIGHTS_REVIEW_GUIDE.md` | How to conduct a review: method, order of work, evidence standards |
| `RIGHTS_REVIEW_TEMPLATE.md` | The review form, applicable to any object, not just the current twenty |
| `RIGHTS_DECISION_MATRIX.md` | The acts ARCANA distinguishes, and how a decision is reached |
| `RIGHTS_JURISDICTION_NOTES.md` | France, EU, US, China: what to check, and what is *not* concluded |
| `INSTITUTION_TERMS.md` | Per-institution terms as actually read, with quotes and dates |
| `register/rights-register.csv` | One row per digital object (spreadsheet view) |
| `register/rights-register.json` | The same rows, machine-readable, schema-validated |
| `register/rights-register.schema.json` | Schema for the JSON register |
| `reviews/` | One narrative review per object or per open question |
| `references/` | Official sources, vocabulary, glossary |

Two registers, one source of truth: the JSON is authoritative, the CSV is generated from it
and checked against it by CI. A row may not exist in one and not the other.

## Vocabulary: three separate scales

Mixing these is the failure mode the system exists to prevent.

**1. Status of the underlying work** (does copyright subsist in the text?)

```
public_domain_confirmed  copyright_protected  mixed_or_partial  unknown
```

**2. Status of the digital object** (what has the institution asserted about the file?)

```
allowed  allowed_with_conditions  not_allowed  unknown  not_applicable
```

**3. Permission for a specific act** (may ARCANA do this thing, here, now?)

```
allowed  allowed_with_conditions  not_allowed  unknown  not_applicable
```

`unknown` blocks the act. `allowed_with_conditions` requires the conditions to be written
down in the same row, not summarised as "see terms".

These are ARCANA's internal research classifications. They are **not** international legal
categories and must never be presented as such (`RIGHTS_JURISDICTION_NOTES.md`).

## Standards used, and not conflated

| Standard | What it asserts | What it does not assert |
|---|---|---|
| **RightsStatements.org** | A statement about the copyright status of a digital object, from a controlled vocabulary (`https://rightsstatements.org/vocab/…/1.0/`) | Nothing about contract terms, and nothing about permission for a specific act |
| **Creative Commons licences** (`CC0`, `CC BY`, …) | A grant of permission by a rights holder, under stated conditions | Not a statement of copyright status; not applicable where the holder has not granted anything |
| **Public Domain Mark 1.0** | A statement that a work is believed to be free of copyright restrictions worldwide | Not a CC0 waiver by the holder; no permission is granted where the holder is not the one marking it |
| **Institution terms of use** | Contractual conditions binding on users, independent of copyright | Not a licence to third parties; may forbid what copyright would allow |

A row may therefore carry a RightsStatements URI *and* an institution terms URL *and* a CC
licence URI, and ARCANA records all three. Where the RightsStatements vocabulary is used, the
URI must come from the official vocabulary — `https://rightsstatements.org/vocab/<Code>/1.0/`,
codes verified against the site (e.g. `InC`, `InC-EDU`, `InC-NC`, `NoC-NC`, `NoC-OKLR`,
`NoC-US`, `CNE`, `Und`, `NKC`). CI rejects URIs that do not match that pattern. No URI is
ever composed from memory.

## Decision codes

Every reviewed object receives exactly one operational conclusion:

| Code | Meaning |
|---|---|
| `METADATA_AND_LINK_ONLY` | Catalogue facts and a link to the institution. No text, no image |
| `PROCESSING_ALLOWED_NO_REDISTRIBUTION` | Local OCR/HTR/AI processing permitted; no publication of derived files |
| `TEXT_PUBLICATION_ALLOWED` | ARCANA's own transcription or translation may be published |
| `IMAGE_REDISTRIBUTION_ALLOWED` | Facsimile files may be published in the repository |
| `HOLD_FOR_PERMISSION` | A permission request is outstanding; nothing is published meanwhile |
| `NOT_SUITABLE` | The object cannot be used under ARCANA's standards (e.g. terms explicitly forbid reproduction and no route exists) |

`HOLD_FOR_PERMISSION` is not a failure. It is the correct, honest state for most of this
corpus, and it is where the pilot manuscript still sits.

## Confidence

| Level | Requires |
|---|---|
| `high` | A rights statement or licence on the object itself, read from the official page, plus terms read from the institution, with dates |
| `medium` | A clear institutional statement read directly, but applying to a class of objects rather than this one |
| `low` | Only secondary description, or a policy that plausibly applies but was not confirmed for this object |

**Age is not evidence.** A fifteenth-century manuscript does not get `high` confidence
because it is old. It gets `high` only when someone has read the institution's own statement
about that object.

## Current state

| Object | Institution | Conclusion | Confidence |
|---|---|---|---|
| `bnf-fr14783` | BnF | `METADATA_AND_LINK_ONLY` | `low` |
| `bsb-clm30010` | BSB Munich | `IMAGE_REDISTRIBUTION_ALLOWED` (PD Mark verified) — *pending ARCANA's own confirmation that PD Mark covers redistribution of the files, not merely the work* | `medium` |
| `erara-e99943` (Weyer 1563) | Basel UB | `METADATA_AND_LINK_ONLY` pending terms reading | `low` |
| `erara-e10570` (Rosarium 1550) | Stiftung C. G. Jung | `METADATA_AND_LINK_ONLY` pending terms reading | `low` |

That table is short because it is true. The rest of the twenty works have identified objects
whose rights position has **not** been established, and the register says `unknown` for them
rather than guessing.

## Rules that apply to everything here

1. **Not finding a prohibition is not permission.** Where the institution's site is silent,
   the value is `unknown`, with the note `Unknown — clarification required`.
2. **No evidence, no conclusion.** A review row without an `evidence_urls` entry is a
   `review_status: pending` row, regardless of what the reviewer believes.
3. **Every object gets its own review.** A licence on one scan does not transfer to another
   scan of the same book, and a reprint is not the same object as the edition it reprints.
4. **Reviews are dated and superseded, never erased.** Terms change; the history of the
   determination is part of the evidence.
5. **Nothing in this folder is legal advice.** It is a research-grade compliance record kept
   by a project without legal counsel.
