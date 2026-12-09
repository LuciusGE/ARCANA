# catalog/editions/

Object-level index: the specific printed editions, manuscripts and digital objects that the
Phase I works are known through.

**`editions.json` is generated** by `tools/metadata/build_core20_outputs.py` from
`catalog/core-20/core-20.json` and `rights/register/rights-register.json`. Do not edit it by
hand; edit the source and regenerate.

## What counts as an edition here

| `object_type` | Meaning | Example |
|---|---|---|
| `printed_edition` | A named printing, or a modern edition/translation | Mathers 1889; the 1563 Basel Weyer |
| `digital_surrogate` | A digital object whose page was read and whose availability was confirmed | `bsb-clm30010` |
| `catalogue_reference` | A URL that points at an object which could not be confirmed, or a portal rather than a specific object | `vat-reglat1283a` |

The distinction between `digital_surrogate` and `catalogue_reference` is not cosmetic. The first
is something ARCANA has looked at; the second is something ARCANA has a lead on. Presenting the
second as the first is how a catalogue acquires dead links and false claims about availability.

## Current state

`edition_count` is 41 at generation time: 28 named printings/editions and 13 digital or
catalogue-level objects. Of those 13:

- **3** have a read object page with a rights statement observed (`bsb-clm30010`,
  `erara-e99943`, `erara-e10570`);
- **2** have a catalogue-level API or viewer response but no licence (`wellcome-xs3kfk3p`,
  `bnf-fr14783` — the latter is recorded but unreachable);
- **8** are references whose object page could not be confirmed or was blocked.

Every one of the 13 appears in `rights/register/rights-register.json`, except those explicitly
recorded with `register_object_id: null`, which are leads awaiting a specific object. The
register, not this file, carries the rights conclusions.

## Fields

| Field | Notes |
|---|---|
| `edition_id` | For printings: `<work_id>-print-NN`. For digital objects: the resource id, which equals the register's `object_id` where a review row exists. |
| `work_id` | The work this object transmits. |
| `object_type` | See the table above. |
| `institution`, `shelfmark` | Null for printings, which are identified by imprint rather than by a copy — unless a specific copy has been located, in which case it gets its own digital object record. |
| `label` | Human-readable identification. |
| `date`, `place`, `language` | As far as established. |
| `url` | The object URL, not a portal, wherever a portal was all that could be confirmed. |
| `register_object_id` | Pointer into the rights register. Null means: no rights row, therefore no conclusion, therefore no publication. |
| `rights_conclusion` | Copied from the register for convenience. It is a summary; the register governs. |
| `evidence_status` | `verified`, `standard_reference`, `unverified` — how well the identification is supported. |

## Why a printing is not a copy

"Weyer, 1563, Basel" identifies a **printing**. The copy ARCANA can actually look at is a
specific book in a specific library, digitised at a specific time. Two libraries holding the same
printing have two digital objects, two rights positions, and two rows.

This is why `erara-e99943` (Basel, 1563) and `wellcome-xs3kfk3p` (a 1568 printing) are separate
objects, and why the Malleus records distinguish the 1487 Speyer and 1494 Nuremberg printings
rather than treating "the Malleus" as one thing.

## Adding an object

1. Identify it: institution, shelfmark, permalink or DOI, and what exactly it is (a scan of which
   printing, or of which manuscript).
2. Add it to the work's `digital_resources` in `core-20.json` with a unique `resource_id`, an
   honest `access_status` and `verification_status`.
3. Run a rights review (`rights/RIGHTS_REVIEW_TEMPLATE.md`), add a row to the register, and set
   `object_id` and `rights_review_status` accordingly.
4. Regenerate: `python3 tools/metadata/build_core20_outputs.py`.
5. Run `python3 tools/metadata/validate_catalog.py --strict`.

Step 3 is not optional. An object in this file without a register row is an object whose rights
position is `unknown` by definition, and CI will flag the inconsistency if the work's
`rights_overview` claims otherwise.
