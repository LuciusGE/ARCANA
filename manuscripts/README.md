# manuscripts/

One folder per **physical object**.

A manuscript is a book on a shelf, not a text. The *Clavicula Salomonis* is a text
that survives in dozens of manuscripts; this repository catalogues the individual
objects, each with its own shelfmark, its own scribe, its own damage, its own
recensions of the text. There is no folder here called "the Clavicula Salomonis".

That rule is the reason the folder structure looks repetitive. It is the repetition
that keeps ARCANA from presenting one witness as the work.

## Anatomy of a record

```
manuscripts/<id>/
├── README.md            entry point for a human; states what is and is not done
├── metadata.json        the authoritative structured record
├── bibliography.md      sources about this object, each entry with a status
├── rights.md            seven-layer rights review (see RIGHTS_POLICY.md)
├── transcription/
│   ├── README.md        status of transcription work for this manuscript
│   ├── diplomatic.md    faithful to the page: spelling, abbreviation, layout
│   └── normalized.md    resolved text: expansions, word division, punctuation
├── translations/
│   ├── README.md        which languages, by whom, in what state
│   ├── zh/              one folder per target language
│   └── en/
├── annotations/         notes keyed to folio and line
├── collation/           variants against other witnesses
└── images/              facsimiles only if rights are cleared; otherwise README
```

Every subfolder has a `README.md` even when it holds nothing else. Git does not keep
empty directories, and a folder whose purpose is undocumented is a folder that the
next contributor will misuse.

## ID format

```
<work-or-title-slug>-<institution-slug><shelfmark-slug>
```

Example: `clavicula-salomonis-bnf14783` — the conventional Latin short title, the
institution abbreviation, the bare shelfmark number.

Full rules, including how to slug unusual shelfmarks, are in `DATA_POLICY.md` §2.1.
The short version: lowercase ASCII, hyphens, no spaces, no diacritics, and **never
changed after publication**.

## Current records

| ID | Object | Institution | Text status |
|---|---|---|---|
| `clavicula-salomonis-bnf14783` | *Clavicule de Salamon*, Français 14783 | Bibliothèque nationale de France | not started |

One record is not a library. It is a pilot, and its purpose is to test whether the
data model survives contact with a real catalogue entry before a second and third
record are added from a different institution.

## Adding a manuscript

1. Read `RIGHTS_POLICY.md` first. A manuscript whose rights cannot be assessed is
   still worth recording — as a metadata-only record.
2. Open the `new-manuscript` issue form. It asks for the institution, the shelfmark,
   a persistent identifier, and what you actually have (an image? a catalogue
   description? the physical book?).
3. Create the folder and `metadata.json`, run `python3 tools/metadata/validate_catalog.py`,
   and only then add the index entry.
4. Write `rights.md` before adding any text or image file.
5. Do not mark `transcription_status` as anything other than `not-started` unless
   text actually exists in `transcription/`.

## What does not belong here

- A text without an object — that belongs in `research/` as a discussion, not in
  `manuscripts/`.
- A modern edition — that is an `edition` record, and a copy of its text is not a
  transcription of a manuscript (`RIGHTS_POLICY.md` rule 3).
- A scan whose terms you have not recorded.
- A speculative reconstruction of a lost manuscript, presented as if it existed.
