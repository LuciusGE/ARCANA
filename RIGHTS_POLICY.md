# RIGHTS_POLICY

**ARCANA — The Open Digital Library of Esoteric Manuscripts**

Version 1.0 · applies from 2026-12-09 · supersedes nothing

> **This document is a project policy, not legal advice.** It sets out how ARCANA
> decides what it may publish. It does not determine anyone's legal position, and
> it deliberately stops short of conclusions on questions that require a lawyer or
> the holding institution to answer. Where ARCANA has not been able to verify a
> rights position, the record says so and the material stays out of the
> repository.

---

## 1. Why this policy exists

The historical works ARCANA studies are, in most cases, centuries old. The
*digital files* through which those works are now accessible usually are not.
A fifteenth-century grimoire can be entirely free of copyright while the
photographs of its pages, the catalogue record describing it, the modern critical
edition of it and the database that indexes it are each subject to separate
rights held by separate people and institutions.

Open-access projects fail most often at exactly this point: they treat "the
original work is old" as "everything about it is free". ARCANA treats that
inference as an error and requires it to be resolved, layer by layer, for every
manuscript before any file is published.

This policy has two goals, and they are not in tension:

1. publish as much genuinely reusable material as the rights actually allow;
2. never publish material whose rights status is unresolved, and never imply
   permission that has not been granted.

## 2. The seven rights layers

Every manuscript record must account for all seven layers. A single layer marked
`rights-unknown` blocks publication of the material in that layer — and only that
layer.

| # | Layer | What it covers | Who usually holds it | ARCANA's default position |
|---|---|---|---|---|
| 1 | **Original historical work** | The text, composition and intellectual content created by the historical author(s) | No one (public domain) in the great majority of ARCANA's period of interest; exceptions exist for very late or posthumously published texts | Presumed public domain only when the term has demonstrably expired; otherwise `in-copyright` or `rights-unknown` |
| 2 | **Digital surrogate of the manuscript** | Photographs, scans, IIIF images of the physical object | The holding institution and/or the photographer | Never assumed reusable. Governed by institutional terms, not by the age of the object |
| 3 | **Modern edition / collation / commentary** | Scholarly editions, critical apparatus, introductions, notes | Editor, publisher, or their assignees | `in-copyright` unless the edition is itself out of copyright or explicitly openly licensed |
| 4 | **Modern translation** | Any translation published after the original work | Translator and publisher | `in-copyright` until the translation's own term expires. Never inherits the source work's public-domain status |
| 5 | **Database / catalogue rights** | The structured catalogue record, index or dataset from which ARCANA took data | The compiling institution (sui generis database right in the EU/EEA; contract terms elsewhere) | Facts may be reused; the institution's compilation and terms must be respected and attributed |
| 6 | **Images and illustrations within the manuscript** | Miniatures, diagrams, seals, drawings, and any separately authored visual component | Usually public domain with the underlying work, but third-party photographic plates in modern books are not | Treated with the same caution as layer 2 |
| 7 | **AI-assisted output** | Machine transcription, machine translation, model-derived description | Contested; varies by jurisdiction | ARCANA claims no exclusive rights in AI drafts, publishes the model provenance, and requires human verification before any text is presented as an edition |

Layer 7 is discussed further in `AI_POLICY.md`; this policy only fixes the
principle that **an AI output has no higher rights status than its inputs** and
must never be used to launder an unresolved rights position.

## 3. Rights status vocabulary

Nine values are permitted in the `rights_status` and `digital_object_rights.status`
fields. The machine-readable identifiers below are the ones used in JSON records;
the schema (`catalog/schema/rights.schema.json`) rejects anything else.

| ID (machine value) | Display name | Meaning in ARCANA | May ARCANA redistribute the file? |
|---|---|---|---|
| `public-domain` | Public Domain | Copyright term has demonstrably expired in the relevant jurisdiction, or the work never attracted copyright | Yes, for the work itself. **Still check layer 2 before publishing scans** |
| `cc0` | CC0 | Rights holder has waived rights via CC0 1.0 | Yes |
| `cc-by` | CC BY | Reusable with attribution, including commercially | Yes, with attribution |
| `cc-by-sa` | CC BY-SA | Reusable with attribution, derivative works under the same terms | Yes, with attribution and share-alike; note the obligation in `rights.md` |
| `cc-by-nc` | CC BY-NC | Reusable for non-commercial purposes only | Only where the use is non-commercial; state the restriction prominently |
| `cc-by-nd` | CC BY-ND | Reusable verbatim only, no derivatives | Only unmodified; no transcription or annotation may be derived from it |
| `in-copyright` | In Copyright | Rights subsist and are held by an identifiable party | No, except quotation permitted by law with attribution |
| `rights-unknown` | Rights Unknown | No determination has been made, or evidence is insufficient | **No.** Metadata-level description only (see rule 5) |
| `institution-terms` | Institution-specific Terms | Governed by the holding institution's own conditions, which may be more or less restrictive than copyright | Only as those terms allow, recorded in `rights.md` with the terms URL and date consulted |

`rights-unknown` is not a neutral placeholder to be left in place forever. It is
a **blocking state** that opens a rights-review task and carries an expiry: if a
record has been `rights-unknown` for more than 180 days, the record must either be
downgraded to a metadata-only description or opened as a `rights-review` issue.

## 4. Hard rules

These are enforceable rules, not aspirations. Violations block a pull request.

### Rule 1 — Free download is not permission to republish

A public institution offering a free download grants access, not redistribution.
Access terms, website conditions of use, and copyright are three different
things, and satisfying one satisfies none of the others.

### Rule 2 — A public-domain work does not make its scans public domain

The expiry of copyright in a medieval text says nothing about the photographic
surrogate of a particular manuscript. ARCANA records layer 1 and layer 2
separately and treats a `public-domain` layer 1 as *no evidence at all* about
layer 2.

### Rule 3 — Modern critical editions, translations and annotations are not public domain

A nineteenth-century printed edition may be out of copyright; a 2019 critical
edition of the same text is not. Copying a modern editor's apparatus, emendations,
numbering, section divisions or notes into an ARCANA transcription is a copyright
act, and it also misrepresents someone else's scholarship as the manuscript's own
structure. Where ARCANA's editorial divisions follow a modern edition, the debt
must be declared in `collation/README.md` and in the transcription header.

### Rule 4 — No full facsimile uploads while rights are unresolved

If layer 2 is `rights-unknown` or `in-copyright` without a permissive institutional
term, ARCANA publishes **no** images of that manuscript — not "a few sample
pages", not "low-resolution thumbnails", not "just the title page". Sample pages
are still reproductions.

### Rule 5 — Bibliographic description is always permitted, and is the fallback

A metadata-only record is legitimate open scholarship. Where images or text cannot
be published, ARCANA publishes:

- the title and alternative titles as they appear in the source catalogue;
- the holding institution, collection and shelfmark;
- the persistent identifier (ARK, DOI, handle) and the official access URL;
- the date, language, script and physical description as recorded by the
  institution, marked with its provenance;
- a link to the institution's own viewer rather than a copy of its images.

This is the default state for any new record until rights review clears more.

### Rule 6 — Bulk acquisition must respect the source's interfaces and terms

No scraping that ignores `robots.txt`, rate limits, API quotas or terms of use. No
mirroring of IIIF image services. Where a bulk or API route exists, use it as
documented. Where it does not, ask. Automatically harvested material is not
"automatically licensed" — harvesting changes the mechanism, not the rights.

### Rule 7 — Every record keeps its rights evidence, date and source link

Each manuscript folder contains a `rights.md` recording what was checked, when, by
whom, against which URL or document, and what remains open. A rights determination
without a date and a source is not a determination.

### Rule 8 — Attribution travels with the material

Every redistributed item carries its source attribution in the form the institution
requests, and ARCANA's own contribution is described separately. Do not merge the
two into one line that implies the institution endorses ARCANA.

### Rule 9 — Third-party terms do not silently become ARCANA's terms

If ARCANA republishes material under an institutional licence, that material does
not become CC BY 4.0 merely because it sits in an ARCANA folder. The `rights.md`
of that manuscript states the governing terms, and those terms prevail over
`LICENSES/README.md` for that material.

### Rule 10 — Takedown requests are honoured first and argued later

If a rights holder or institution objects to material in ARCANA, the material is
removed or restricted within seven days, and the disagreement is discussed
afterwards. See §10.

## 5. Rights review workflow

```
        ┌─────────────────────────────┐
        │ Candidate manuscript found  │
        └──────────────┬──────────────┘
                       ▼
        ┌─────────────────────────────┐
        │ Identify holding institution│
        │ + persistent identifier     │
        └──────────────┬──────────────┘
                       ▼
        ┌─────────────────────────────┐
        │ Read the institution's terms│
        │ of use / reproduction terms │
        │ (record URL + date)         │
        └──────────────┬──────────────┘
                       ▼
     ┌─────────────────┴──────────────────┐
     ▼                                    ▼
 terms clearly permit              terms unclear / restrictive
 publication for research          or absent
     │                                    │
     ▼                                    ▼
 record each of the 7 layers      publish metadata-only record
 in rights.md                     (rule 5) + open rights-review issue
     │                                    │
     ├── all layers cleared ──► publish text/images, state terms
     │                                    │
     └── any layer unresolved ──► publish that layer only if cleared;
                                   otherwise metadata-only
```

Review is performed by a **Rights Reviewer** (see `GOVERNANCE.md`). The reviewer
must not be the same person who transcribed or translated the material where that
is avoidable; independence is the point of the role.

## 6. The rights record (`rights.md`)

Each manuscript folder contains `rights.md`, machine-checkable against
`catalog/schema/rights.schema.json`. The record must contain the seven layers, the
evidence, the open questions and the reviewer.

### Template

Copy this block into a new `rights.md` and fill every row. Write `not assessed`
rather than leaving a cell blank; an empty cell is indistinguishable from a
forgotten one.

```markdown
## Rights review record

| Field | Value |
|---|---|
| Review ID | `rr-<manuscript-id>-<yyyy-mm-dd>` |
| Manuscript ID | `<id>` |
| Reviewer | `<name or GitHub handle>` |
| Review date | `YYYY-MM-DD` |
| Review status | `draft` / `complete` / `superseded` |
| Next review due | `YYYY-MM-DD` or `none` |

### Layer-by-layer determination

| Layer | Status | Evidence (URL / document) | Consulted on | Notes |
|---|---|---|---|---|
| 1 Original work | `public-domain` | | | |
| 2 Digital surrogate | `institution-terms` | | | |
| 3 Modern edition | `not assessed` | | | |
| 4 Modern translation | `not assessed` | | | |
| 5 Database / catalogue | `institution-terms` | | | |
| 6 Images within manuscript | `not assessed` | | | |
| 7 AI-assisted output | `n/a` | | | |

### Permitted publications

- Metadata only: `yes`
- Transcription text: `unknown`
- Translation text: `unknown`
- Facsimile images: `no`

### Open questions for the institution

1. …
2. …

### Attribution string required by the source

> …

### Reviewer's note

…

### Change log of this record

| Date | Change | By |
|---|---|---|
| | | |
```

A record with an empty *Evidence* column for any layer above `not assessed` is
incomplete and the corresponding layer must be treated as `rights-unknown`.

## 7. Jurisdictional notes — questions, not conclusions

ARCANA operates across jurisdictions and does not resolve conflicts between them.
The notes below identify the sources a reviewer should consult and the questions
that must be answered by the institution or by counsel. **They are not legal
opinions and must not be cited as ARCANA's position on any specific file.**

### France

- The applicable framework includes the *Code de la propriété intellectuelle*
  (CPI), in particular the general term of protection for authors' rights and the
  provisions on anonymous, pseudonymous and posthumous works. Whether any of these
  provisions is engaged by a particular fifteenth-century manuscript is a question
  of fact and of the institution's own assessment.
- The CPI also contains provisions on the rights of the holder of a cultural
  object and on the reproduction of works held in public collections, which
  institutions apply in their reproduction and photography policies.
- **Open question:** whether a non-commercial, openly licensed scholarly
  transcription of a public-domain manuscript held by a French institution is
  covered by that institution's standard reproduction terms, and on what
  conditions. This must be asked, not assumed.

### European Union

- Term of protection for authors' rights is harmonised by Directive 2006/116/EC
  as amended; the general term is 70 years *post mortem auctoris*.
- Directive (EU) 2019/790 introduced, in Article 14, a provision that faithful
  reproductions of works of visual art in the public domain should not themselves
  be protected by copyright. The directive also contains provisions on text and
  data mining (Articles 3–4) that a transcription project using automated methods
  should read carefully.
- **Open question:** whether, and how, Article 14 has been transposed and applied
  in each member state relevant to a given holding institution, and whether a
  manuscript page counts as a "work of visual art" for that purpose. ARCANA does
  not assert that it does.

### United States

- The applicable framework is Title 17 of the U.S. Code, including the provisions
  on unpublished works and on the term for works of foreign origin.
- U.S. case law has declined to find originality in faithful photographic
  reproductions of two-dimensional public-domain works (see *Bridgeman Art
  Library, Ltd. v. Corel Corp.*, 36 F. Supp. 2d 191 (S.D.N.Y. 1999)). This line of
  authority is relevant background but is **not** a general licence: it addresses
  copyright only, and it does not displace contract terms, access conditions or
  the law of another jurisdiction.
- **Open question:** for material hosted by a European institution, which law
  governs the terms of use, and whether a U.S. reader's expectations change the
  answer. ARCANA assumes the institution's terms govern and acts accordingly.

### Database and catalogue rights

- In the EU/EEA, Directive 96/9/EC provides a *sui generis* right for the maker of
  a database who made a substantial investment in obtaining, verifying or
  presenting its contents. National implementations (in France, the CPI) set the
  term and exceptions.
- In the U.S., the equivalent protection for facts and compilations is thinner;
  contract and access terms typically do the work.
- **ARCANA's practice:** catalogue *facts* (shelfmark, date, dimensions, title as
  recorded) are reused with attribution to the institution. The institution's
  record is never copied wholesale as ARCANA's own dataset, and bulk export is
  only undertaken where the institution's terms or API permit it.

## 8. Images, facsimiles and IIIF

- **Default: link, do not copy.** Publish the institution's viewer URL and the IIIF
  manifest URL. Linking is not reproduction.
- Embedding IIIF images **by reference** (a viewer pointing at the institution's
  image service) is preferred over local copies in every case.
- If local copies are necessary for HTR work, they stay out of the public
  repository (see `.gitignore`) unless `rights.md` explicitly clears redistribution.
- Any local image that is published must carry: institution name, shelfmark,
  image identifier, terms URL, and the exact attribution string the institution
  requires.
- Removing, cropping out or obscuring a rights statement, watermark or credit line
  is prohibited. This is an absolute rule.

## 9. AI-assisted output and rights

ARCANA does not treat machine output as rights-free. In particular:

- A machine transcription of an `in-copyright` modern edition is a derivative of
  that edition and inherits its restrictions, regardless of the model used.
- Text and data mining exceptions (e.g. Directive 2019/790 Arts. 3–4) may permit
  certain reproductions for research, but they do not grant redistribution rights
  over the mined corpus or over the resulting model output. Where an institution's
  terms prohibit AI processing of its images, ARCANA does not process them.
- ARCANA claims no exclusive rights over its own AI-assisted drafts, publishes the
  model provenance for every such draft, and does not present machine output as a
  scholarly edition without documented human verification.

## 10. Corrections, restrictions and takedowns

1. A rights holder, institution, or contributor may open a `rights-review` issue or
   contact the maintainers privately (see `SECURITY.md` for the private channel).
2. On receipt, the maintainer restricts the disputed material **first** — by
   removing the files or replacing them with a metadata-only record — and records
   the action in the manuscript's changelog and in `CHANGELOG.md`.
3. Discussion follows. If the claim is upheld, the restriction becomes permanent and
   the record is re-reviewed. If not, the material may be restored with the
   reasoning recorded in `rights.md`.
4. Target: restriction within seven days of a credible request. No material is
   retained during a dispute merely because the project believes it is right.

## 11. Record-keeping requirements

For each manuscript, the repository permanently retains:

- the `rights.md` record with reviewer, date and evidence;
- the date on which each source URL was consulted (URLs change; the date is
  evidence);
- the exact attribution string required by the institution;
- a changelog of rights determinations, so a later reader can see that a status
  changed and why;
- the identifier of any correspondence with the institution, archived privately
  (never committed: correspondence may contain personal data).

Rights records are never deleted, only superseded. Deleting the history of a
determination is itself a compliance failure.

## 12. Reviewer checklist

Before approving a pull request that adds or changes manuscript material:

- [ ] All seven layers addressed in `rights.md`, none blank.
- [ ] Every evidence cell has a URL or a document reference **and** a date.
- [ ] `rights_status` and `digital_object_rights.status` use the vocabulary in §3.
- [ ] If images are included: terms URL recorded, attribution string present, and
      the terms permit redistribution (not merely viewing).
- [ ] If transcription or translation is included: it is ARCANA's own work, or the
      source is public domain / openly licensed, and the debt is declared.
- [ ] No modern edition's apparatus, numbering or notes reproduced without
      declaration.
- [ ] Source institution not described as a partner, sponsor or endorser.
- [ ] Open questions recorded, not silently resolved.
- [ ] `last_verified` updated and consistent with the review date.

---

*Policy questions: open a `rights-review` issue. This document is reviewed at each
minor release and whenever a jurisdictional question is resolved.*
