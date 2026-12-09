# Rights Decision Matrix

The seventeen acts ARCANA distinguishes, the order in which they are decided, and the rules
that turn answers into a conclusion.

The point of the matrix is that **"can we use this?" is not a question**. It is seventeen
questions, and they frequently have different answers for the same file.

---

## 1. The acts

| # | Act | Register field | Why it is separate |
|---|---|---|---|
| 1 | View online at the institution | `online_access_status` | Almost always permitted; establishes nothing else |
| 2 | Download for personal research | `download_permission` | A permission to obtain a copy, not to publish one |
| 3 | Keep a local working copy | `local_processing_permission` | Storage conditions sometimes differ from download conditions |
| 4 | OCR (printed text) | `ocr_htr_permission` | Mechanical reading of the file |
| 5 | HTR (handwritten text) | `ocr_htr_permission` | Same field; note the hand case in conditions |
| 6 | AI inference on the images | `ai_inference_permission` | Model reads the file; nothing retained in the model |
| 7 | AI-assisted transcription published by ARCANA | `transcription_publication_permission` | Publishing derived text from a machine draft |
| 8 | AI training / fine-tuning on the files | `ai_training_permission` | The file becomes part of a model. **Not** the same as act 6 |
| 9 | Publish a transcription | `transcription_publication_permission` | ARCANA's own scholarly output |
| 10 | Publish a normalised text | `transcription_publication_permission` | Derivative of 9; same field, note the derivation |
| 11 | Publish a translation | `translation_publication_permission` | Protected by the translator's own rights, and by any source edition's |
| 12 | Publish the AI correction log | `transcription_publication_permission` | Can expose model output on a copyrighted source |
| 13 | Upload the complete scan | `image_redistribution_permission` | The act most often forbidden |
| 14 | Mirror the original PDF | `image_redistribution_permission` | Same field; a mirror is a redistribution |
| 15 | Bulk image harvesting | `bulk_access_permission` | Governed by API/robots/terms, not by copyright |
| 16 | Commercial reuse | `commercial_reuse_permission` | Usually the most restricted; conflicts with ARCANA's CC BY 4.0 output |
| 17 | Redistribute images in the public repository | `image_redistribution_permission` | The operational question for every object in ARCANA |

## 2. Decision order

```
       ┌────────────────────────────────────────────┐
       │ 1. Is there a specific object with a       │
       │    resolving identifier?                   │──no──► review cannot proceed:
       └───────────────┬────────────────────────────┘        record the gap, HOLD
                       │ yes
       ┌───────────────▼────────────────────────────┐
       │ 2. Read the object's rights statement      │──absent──► unknown
       │    (RightsStatements URI / CC / PDM)       │
       └───────────────┬────────────────────────────┘
                       │ present
       ┌───────────────▼────────────────────────────┐
       │ 3. Read the institution's terms of use     │──unreachable──► unknown + note HTTP
       └───────────────┬────────────────────────────┘
                       │ read
       ┌───────────────▼────────────────────────────┐
       │ 4. Answer acts 1–17 individually           │
       └───────────────┬────────────────────────────┘
                       │
       ┌───────────────▼────────────────────────────┐
       │ 5. Apply the restrictive rules (§3)        │
       └───────────────┬────────────────────────────┘
                       │
       ┌───────────────▼────────────────────────────┐
       │ 6. Assign one conclusion code (§4)         │
       └────────────────────────────────────────────┘
```

## 3. Restrictive rules

These override any individual answer, and are the reason the matrix is a matrix.

**R1 — Silence is not permission.** An act the terms do not mention is `unknown`, never
`allowed`. The note reads `Unknown — clarification required`.

**R2 — The most restrictive layer governs.** Object statement, institution terms, partner
conditions, and applicable law are separate; ARCANA behaves as the most restrictive of them
allows, and records the conflict.

**R3 — A statement is not a licence.** A RightsStatements URI describes copyright status. It
grants nothing. Where the institution asserts status but grants no permission, redistribution
is `allowed_with_conditions` at best, and usually `unknown`.

**R4 — A Public Domain Mark is not a CC0 waiver.** PDM asserts that a work is believed free of
copyright restrictions; it is not the rights holder granting permission, and it does not
override contractual terms. Where PDM is present but terms are unread, redistribution stays
`unknown`.

**R5 — Inference ≠ training.** Act 6 and act 8 are decided separately, always, even when the
terms discuss only "AI" or only "text and data mining". Where terms permit research processing
and forbid model training, acts 6 and 8 differ.

**R6 — Third-party uploads prove nothing.** A Google Books, Internet Archive or enthusiast
scan is evidence that someone uploaded a file, not that anyone may republish it. Such objects
are `unknown` at best and are never used as a rights basis.

**R7 — Modern editorial matter is a separate object.** A 2004 critical edition of a
fifteenth-century text carries its own rights; a 2019 translation carries the translator's.
Neither inherits the source text's status, and neither may be reproduced from.

**R8 — Age does not raise confidence.** Confidence comes from having read the institution's
statement about *this object*. A 1487 imprint with unread terms is `low`.

**R9 — Redistribution dominates the conclusion.** If any act in group 13/14/17 is `unknown` or
`not_allowed`, the object cannot receive `IMAGE_REDISTRIBUTION_ALLOWED`, whatever else is
permitted.

## 4. From acts to conclusion

| Situation | Conclusion |
|---|---|
| Object identified; terms unread or unreachable; no file published | `METADATA_AND_LINK_ONLY` |
| Terms permit local processing, forbid publication of derived text | `PROCESSING_ALLOWED_NO_REDISTRIBUTION` |
| Transcription/translation permitted (or clearly ARCANA's own work on a PD base), images not permitted | `TEXT_PUBLICATION_ALLOWED` |
| Redistribution of the files is affirmatively permitted, with conditions recorded | `IMAGE_REDISTRIBUTION_ALLOWED` |
| A permission request is outstanding, or would plausibly succeed | `HOLD_FOR_PERMISSION` |
| Terms explicitly forbid reproduction, no commercial licence route, no scholarly exception applicable | `NOT_SUITABLE` |

Precedence when several apply: `NOT_SUITABLE` > `HOLD_FOR_PERMISSION` > `METADATA_AND_LINK_ONLY`
> `PROCESSING_ALLOWED_NO_REDISTRIBUTION` > `TEXT_PUBLICATION_ALLOWED` >
`IMAGE_REDISTRIBUTION_ALLOWED`. The conclusion is the **least permissive** state the evidence
supports; anything more permissive requires the evidence to be added first.

## 5. Colour coding used in the catalogue

Displayed in `catalog/core-20/` and the register, for humans reading quickly.

| Colour | Meaning | Applies to |
|---|---|---|
| 🟢 Green | A specific act is confirmed permitted, on stated evidence | That act only — not the object, not the work, not other acts |
| 🟡 Yellow | Permitted with conditions, or awaiting a clarification that would probably succeed | The act, with the condition quoted |
| 🔴 Red | Do not publish; rights unknown, or redistribution not permitted | The act, plus a pointer to the open question |

**A green in one cell never makes the row green.** The most common misreading of a rights
register is that a permitted act licenses everything else about the object.

## 6. Worked examples

**A Public Domain Mark object, terms unread** (the BSB, e-rara cases in this repository)

| Act | Value | Why |
|---|---|---|
| View | `allowed` | Public portal |
| Download | `allowed` | Portal offers downloads |
| Local processing | `allowed` | Follows from download, for research |
| Publish transcription | `unknown` | Terms unread; PDM says nothing about derived text |
| Publish images | `unknown` | PDM asserts status, not permission; R3/R4 |
| AI training | `unknown` | Terms silent; R1, R5 |

Conclusion: `METADATA_AND_LINK_ONLY` until the terms page is read — even though the object
carries a public-domain mark. This is the case that most often gets decided wrongly.

**An object whose terms forbid reproduction** (Vatican Digital Library, by its own statement)

| Act | Value | Why |
|---|---|---|
| View | `allowed` | Public site |
| Publish images | `not_allowed` | Site states text and images may not be reproduced without authorisation |
| Publish transcription | `unknown` | Not addressed by the statement; requires clarification |
| Local processing | `unknown` | Same |

Conclusion: `HOLD_FOR_PERMISSION` if a scholarly case can be made, otherwise `NOT_SUITABLE`.

**A metropolitan library with a stated non-commercial clause** (British Library terms 6.5)

| Act | Value | Why |
|---|---|---|
| View / download for research | `allowed` | Reader terms |
| Commercial reuse | `not_allowed` | "shall not re-use Content for any commercial purposes unless expressly prior authorised in writing" |
| Publish images | `unknown` | Requires object-level determination; the clause restricts commercial reuse, not all reuse |

Conclusion: depends on the object; `allowed_with_conditions` where attribution and
non-commercial conditions can be met, and ARCANA cannot guarantee non-commerciality of
downstream use — which is itself recorded as a conflict between the source terms and
ARCANA's CC BY 4.0 output licence.

## 7. The conflict ARCANA has not solved

ARCANA publishes its own output under CC BY 4.0, which permits commercial reuse. Several
sources will be `CC BY-NC` or institutionally non-commercial. A transcription of such a source
cannot be released under CC BY 4.0 without exceeding what the source permits for the
underlying material.

Until this is resolved for a given object, the object's derived output is **not published**
(`RIGHTS_POLICY.md` rule 9). The conflict is recorded per object rather than solved globally,
because the honest answer differs by institution and by act.
