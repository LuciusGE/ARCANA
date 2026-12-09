# Jurisdictional Notes

Four jurisdictions, one checklist, no legal opinions.

> **Everything in this file is a research checklist, not advice.** ARCANA has no legal
> counsel. Where a question requires legal judgement, the review records
> `Legal review required` and stops. Nothing here may be cited as ARCANA's position on a
> specific file, and nothing here may be transplanted from one jurisdiction to another.

---

## 0. The mistake this file is written to prevent

The failure mode in digital humanities rights work is not ignorance of the law. It is the
**transplant**: reading that a term is "life + 70" in one country, concluding that a
manuscript is therefore free everywhere, and publishing a scan hosted by an institution in a
third country under a fourth country's assumptions.

Copyright terms are broadly harmonised in the EU and differ elsewhere; contract terms are
governed by the institution's own law and website conditions; and the act of publishing on
GitHub has its own jurisdictional footprint. These are three different analyses.

## 1. France

**Relevant framework.** *Code de la propriété intellectuelle* (CPI).

| Question | What to check | Status in ARCANA's reviews |
|---|---|---|
| Term of protection for authors' rights | General term; whether any special provision applies to the object | `unknown` unless a source states it for this object |
| Anonymous, pseudonymous and posthumous works | Whether the object engages those provisions at all | Not applied. For a fifteenth-century anonymous text this is a question of fact, not an assumption to be made by the project |
| Works held in public collections | Institution reproduction policies and any provisions they rely on | Read per institution (`INSTITUTION_TERMS.md`) |
| Unpublished manuscripts | Whether the object was ever "published" in the relevant sense | **Open.** Medieval manuscripts are unpublished in the copyright sense, and the consequences differ by jurisdiction |
| Database rights | CPI provisions on the *sui generis* right in databases | Recorded as relevant to catalogue reuse; not applied |
| Contract terms | The institution's conditions of use, independent of copyright | Always recorded; often the binding constraint |

**ARCANA's practice for French institutions:** record the work status only if a source states
it; never infer permission for the surrogate; ask the institution the specific questions in
the review form. The pilot manuscript (BnF, Français 14783) sits at `METADATA_AND_LINK_ONLY`
with eight questions open, and that is the correct state, not a temporary failure.

## 2. European Union

| Instrument | What it does | What it does **not** do |
|---|---|---|
| Directive 2006/116/EC (term), as amended | Harmonises the term of authors' rights; general term 70 years *post mortem auctoris* | Does not make all old works free of *contract* restrictions |
| Directive (EU) 2019/790, Art. 14 | Provides that faithful reproductions of works of visual art in the public domain should not themselves be protected by copyright | Does not settle whether a manuscript page is a "work of visual art", nor how it was transposed in each member state. **ARCANA does not assume it applies** |
| Directive (EU) 2019/790, Arts. 3–4 (TDM) | Permits certain reproductions for text and data mining, with conditions and an opt-out for Art. 4 | Does not grant redistribution rights over the mined corpus, nor over model outputs, nor over the images |
| Directive 96/9/EC (databases) | *Sui generis* right for substantial investment in obtaining, verifying or presenting a database's contents | Does not protect individual facts; does not authorise bulk extraction against terms |

**The Art. 14 question, stated honestly.** It is widely discussed in digitisation policy and
frequently cited as settling the "scan of a public-domain painting" problem. Whether a
manuscript page counts as a work of visual art, how the provision was implemented in the
relevant member state, and how it interacts with a library's own terms are all unresolved for
ARCANA's purposes. Any review relying on it records `Legal review required`.

**The TDM question.** Arts. 3–4 are about *making reproductions for mining*. They are not a
publishing licence. A project may lawfully mine and still have no right to publish the
resulting text; the two questions are separate in the register (`ai_training_permission` vs
`transcription_publication_permission`).

## 3. United States

| Question | What to check | ARCANA's position |
|---|---|---|
| Term for published works | Title 17, general term and renewal history for the specific edition | Not applied to European objects |
| Unpublished works | Title 17 provisions on unpublished works and their term | Relevant to manuscript facsimiles; not resolved |
| Foreign works | Whether restoration or a bilateral arrangement affects the object | Not assessed |
| Originality in faithful reproduction | Case law declining to find originality in faithful photographic reproductions of two-dimensional public-domain works — *Bridgeman Art Library, Ltd. v. Corel Corp.*, 36 F. Supp. 2d 191 (S.D.N.Y. 1999) | **Background only.** It addresses copyright; it does not displace contract terms, access conditions, or the law of another jurisdiction |
| Contract and access terms | Site terms, click-through conditions, API agreements | Always operative, regardless of the copyright analysis |
| Fair use | Whether a specific use is fair use | Not relied on: it is a defence, litigated case by case, and a project cannot plan on winning it |

**A U.S. copyright analysis does not license an ARCANA publication of a European
institution's scan.** Where an object is hosted in Europe, the institution's terms govern
ARCANA's behaviour, and ARCANA does not import a U.S. conclusion into that decision.

## 4. China

| Question | What to check | ARCANA's position |
|---|---|---|
| Term of protection | Copyright Law: general term for authors' rights, and the treatment of anonymous works | Not applied to European objects; relevant if Chinese institutions' material is added |
| Related rights | Rights of publishers, performers, and the treatment of typographical arrangements | Relevant to reproductions of modern Chinese editions |
| Database protection | Whether a compilation attracts protection | Relevant to bulk reuse of Chinese catalogues |
| Contract terms | Institutional terms of use | Always operative |
| Cross-border use | Which law governs publication on a foreign platform | **Open.** Not resolved by the project |

ARCANA's Chinese-language readership and translation programme make this jurisdiction
material, and the honest state is that ARCANA has not analysed it. Any future Chinese-language
source or Chinese-institution object triggers a review that records `Legal review required`.

## 5. The four questions a review must always separate

1. **Does copyright subsist in the text, in this jurisdiction?**
2. **Does copyright or another right subsist in the digital file, in this jurisdiction?**
3. **What do the institution's terms permit, under the law governing those terms?**
4. **What is ARCANA actually doing** — viewing, processing, publishing text, publishing
   images, training a model — and in which jurisdiction does that act occur (the user's, the
   host's, the institution's, all three)?

Question 4 is the one projects skip, and it is the one that decides the case.

## 6. Where the analysis must stop

Record `Legal review required` and do not decide, when the question is:

- the term applicable to an unpublished anonymous work;
- whether a specific facsimile is "original" enough to attract protection;
- whether a database right subsists in a particular catalogue;
- whether an exception (quotation, TDM, teaching, preservation) covers a specific act;
- whether publishing on a U.S.-hosted platform changes the governing law for a European
  object;
- anything where the answer differs by member state.

A project of this size cannot answer these, and a wrong confident answer is worse than a
recorded open question — because the open question invites the right expert, while the wrong
answer closes the file.
