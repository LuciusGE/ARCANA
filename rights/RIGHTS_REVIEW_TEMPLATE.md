# Rights Review Template

Copy this form for every new object. It is designed for any historical text and any digital
surrogate — not for the twenty works currently catalogued — and the fields map one-to-one
onto `register/rights-register.json`.

Fill every field. Where a value is not known, write `unknown` and say what would settle it.
Do not leave a field blank and do not write `n/a` where you mean "I did not check".

---

```markdown
# Rights review — <object id>

**Review ID:** `rr-<object-id>-<yyyy-mm-dd>`
**Reviewer:** <name or GitHub handle>
**Review date:** <YYYY-MM-DD>
**Review status:** draft | in-review | complete | superseded
**Supersedes:** <review id or —>
**Next review due:** <YYYY-MM-DD or —>
**Confidence:** high | medium | low

---

## A. Object identification

| Field | Value |
|---|---|
| Work ID | ARCANA-0NN (the text) |
| Object ID | <stable id for this manifestation, e.g. bsb-clm30010> |
| Standardised title | |
| Original-language title | |
| Alternative titles | |
| Author | |
| Author status | established \| attributed \| disputed \| unknown |
| Author dates | b. — d. — (source: ) |
| Composition date | <display> (certainty: certain \| approximate \| conjectural \| undetermined) |
| Publication date (this object) | <display>; <for a printing: place, printer, publisher> |
| Language(s) | |
| Script(s) | |
| Document type | manuscript \| printed-book \| roll \| fragment \| facsimile \| reprint \| other |
| Holding institution | |
| Collection | |
| Shelfmark | |
| Permanent identifier | ARK / DOI / URN / IIIF id — the one that resolves |
| Official record URL | |
| Digital object URL | <the viewer page, if different from the record> |
| IIIF manifest | <URL or —> |
| Review date | <YYYY-MM-DD> |

**What this object actually is, in one sentence.** (Distinguishes it from the work, from other
copies, and from any modern reprint: "a digital facsimile of the 1563 Basel printing held at
…, digitised by … in …".)

---

## B. Underlying work status

| Question | Answer | Source |
|---|---|---|
| Is copyright in the text subsisting? | public_domain_confirmed \| copyright_protected \| mixed_or_partial \| unknown | |
| Author's death date verified? | yes/no — | |
| If anonymous or collective: how is it treated? | | |
| Composition and first publication dates verified? | | |
| Is this object a **translation**? | yes/no; if yes, translator, date, edition | |
| Is this object a **critical edition or collation**? | yes/no; if yes, editor, date, publisher | |
| Is there editorial matter protected separately (introduction, notes, apparatus)? | | |
| Are there third-party rights (donor, partner, photographer, publisher)? | | |
| Jurisdictional complications (unpublished work, foreign authorship, term extensions) | | |

**Conclusion for the text:** `public_domain_confirmed` / `copyright_protected` /
`mixed_or_partial` / `unknown`
**Basis:** (one or two sentences, with the specific source)

> ARCANA's internal classification. Not a legal category (`RIGHTS_JURISDICTION_NOTES.md`).

---

## C. Digital surrogate rights

| Field | Value |
|---|---|
| Digitising institution | |
| Partner or donor | <or —> |
| Download page | <URL or —> |
| File formats offered | PDF / JP2 / TIFF / JPEG / none |
| Extent of the digital object | <pages or images> |
| Rights statement (verbatim) | "<quote>" |
| RightsStatements.org URI | `https://rightsstatements.org/vocab/<Code>/1.0/` or — |
| Creative Commons licence | CC0 / CC BY 4.0 / … / Public Domain Mark 1.0 / — |
| Licence URI | `https://creativecommons.org/…` or — |
| Non-commercial restriction? | yes / no / unknown |
| No-derivatives restriction? | yes / no / unknown |
| Redistribution permitted? | allowed / allowed_with_conditions / not_allowed / unknown |
| Commercial reuse permitted? | allowed / allowed_with_conditions / not_allowed / unknown |
| Attribution required? | yes / no / unknown |
| Required attribution text (verbatim) | |
| Bulk download restrictions | |
| Notes on the surrogate (watermarks, stamps, colour targets, resolution) | |

### C.1 Three separate questions — answer all three, separately

| # | Question | Answer |
|---|---|---|
| 1 | Is the **work** in the public domain? | |
| 2 | Does the institution **label the file** as public domain (e.g. Public Domain Mark)? | |
| 3 | Do the institution's **terms permit ARCANA to republish** the file? | |

A `yes` to 1 and 2 does not imply a `yes` to 3. Where 3 is unanswered, the object is
`HOLD_FOR_PERMISSION` and no file is published.

---

## D. Permitted acts

Values: `allowed` · `allowed_with_conditions` · `not_allowed` · `unknown` · `not_applicable`.
Every value other than `unknown` needs evidence in §E or §F.

| Act | Value | Condition / basis |
|---|---|---|
| View online | | |
| Download for personal research | | |
| Keep a local copy | | |
| OCR | | |
| HTR | | |
| AI inference on the images (recognition, transcription, translation) | | |
| AI-assisted transcription published by ARCANA | | |
| AI training or fine-tuning on the files | | |
| Publish a transcription | | |
| Publish a normalised text | | |
| Publish a translation (incl. Chinese) | | |
| Publish the AI correction log | | |
| Upload the complete scan | | |
| Mirror the original PDF | | |
| Bulk image harvesting | | |
| Commercial reuse | | |
| Redistribute images in a public repository | | |

**The two AI acts are not one act.** Inference (a model reads the file, nothing is retained)
and training (the file becomes part of a model) are separately licensed, separately forbidden,
and frequently treated differently by institutions. Record them separately even when both are
`unknown`.

---

## E. Institutional terms

| Field | Value |
|---|---|
| Terms of use URL | |
| Terms read on | <YYYY-MM-DD> |
| Object-level rights statement URL | |
| Bulk access / API policy | <URL or —> |
| IIIF policy | <URL or —> |
| AI / TDM policy | <URL or —; if silent, write "silent — unknown, not permissive"> |
| Attribution requirement | |
| Additional permission required for reuse? | yes / no / unknown |
| Commercial licence available? | yes / no / unknown — <URL> |
| Contact for permissions | <address or form URL, if published> |

**Verbatim quotations** (the operative sentences, not the gist):

> "…"
> — <URL>, read <YYYY-MM-DD>

**Where the site is silent on an act:** `Unknown — clarification required`.
Silence is not permission. This is the most important line in the form.

---

## F. Jurisdictional check

| Jurisdiction | Question | Answer | Note |
|---|---|---|---|
| France | Term; anonymous/posthumous works; reproduction of works in public collections | | |
| European Union | Term harmonisation; Art. 14 faithful reproduction; TDM Arts. 3–4 | | |
| United States | Unpublished works; foreign works; originality in faithful reproduction | | |
| China | Term; related rights; database protection | | |

Mark anything requiring legal judgement as `Legal review required`. Do not import one
jurisdiction's conclusion into another. This section is a checklist, not an opinion
(`RIGHTS_JURISDICTION_NOTES.md`).

---

## G. Conclusion

**Operational conclusion:** `METADATA_AND_LINK_ONLY` · `PROCESSING_ALLOWED_NO_REDISTRIBUTION`
· `TEXT_PUBLICATION_ALLOWED` · `IMAGE_REDISTRIBUTION_ALLOWED` · `HOLD_FOR_PERMISSION` ·
`NOT_SUITABLE`

| Field | Value |
|---|---|
| Conclusion | |
| Basis (one sentence) | |
| Conditions attached to ARCANA's use | |
| Evidence URLs (dated) | |
| Confidence | high / medium / low |
| Open questions | |
| Permission request to send? | yes/no — draft in `reviews/` |

**Reviewer's note.** What was difficult, what was assumed, what a second reviewer should
check first.
```

---

## Filling notes

- **Confidence is about evidence, not about the age of the book.** A 1487 imprint with an
  unread terms page is `low`. A 1900 reprint with a verified CC BY licence is `high`.
- **One object, one conclusion.** If two acts fall into different codes, choose the code that
  permits the least, and record the more permissive act in §D as the reason to revisit.
- **The register is the summary; this form is the record.** A row may not claim more than the
  form supports.
- **A review that concludes `unknown` everywhere is a valid review** if the institution's site
  could not be read. Say so, with the HTTP status and the date.
