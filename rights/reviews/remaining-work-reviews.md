# Remaining Work — Reviews

Everything the rights review of 2026-12-09 could not finish, written so that the next person
can finish it without re-doing the reading.

This file is the project's rights to-do list. It is deliberately organised by **what is
missing**, not by manuscript, because the same missing page blocks several objects at once.

---

## 1. State of play

| Object ID | Institution | Conclusion | Confidence | Blocking fact |
|---|---|---|---|---|
| `bnf-fr14783` | BnF | `METADATA_AND_LINK_ONLY` | low | Gallica returned HTTP 403; no terms read |
| `bsb-clm30010` | BSB Munich | `METADATA_AND_LINK_ONLY` | medium | PD Mark seen; download/attribution conditions unread |
| `erara-e99943` | UB Basel (e-rara) | `METADATA_AND_LINK_ONLY` | medium | PD Mark seen; "Nutzungsbedingungen" unread |
| `erara-e10570` | Stiftung C. G. Jung (e-rara) | `METADATA_AND_LINK_ONLY` | medium | Same; foundation-held, not university-held |
| `vat-reglat1283a` | BAV | `HOLD_FOR_PERMISSION` | medium | Site forbids reproduction without authorisation |
| `bl-sloane3648` | British Library | `HOLD_FOR_PERMISSION` | low | Catalogue record not opened; digitisation status unknown |
| `bl-harley3469` | British Library | `HOLD_FOR_PERMISSION` | low | Object page not opened; commercial reuse restricted by terms |
| `loc-20007812` | Library of Congress | `HOLD_FOR_PERMISSION` | low | HTTP 403; "Rights & Access" unread |
| `loc-2012663406` | Library of Congress | `HOLD_FOR_PERMISSION` | low | HTTP 403; rights note unread |
| `zbz-rh-172` | ZB Zürich (e-codices) | `HOLD_FOR_PERMISSION` | low | Connection timed out; object rights statement unread |
| `wellcome-xs3kfk3p` | Wellcome Collection | `HOLD_FOR_PERMISSION` | low | Catalogue API returned no licence for the item |
| `bl-sloane1302` | British Library | `HOLD_FOR_PERMISSION` | low | Shelfmark from a third-party list, unconfirmed |

**No object in the register currently has `IMAGE_REDISTRIBUTION_ALLOWED`.** That is the honest
result, not an oversight: no institution's own terms page has yet been read and quoted.

## 2. The five pages that would unlock the most

Ranked by how many rows they would move.

| # | Page / action | Rows affected | Effort |
|---|---|---|---|
| 1 | Gallica terms of use (`gallica.bnf.fr/accueil/fr/html/conditions-dutilisation-de-gallica`) — read and quote | `bnf-fr14783`, and every future BnF object | Low (one page, from an unblocked network) |
| 2 | BSB download options (`digitale-sammlungen.de/en/download-options`) | `bsb-clm30010`, and every future BSB object | Low |
| 3 | e-rara "Nutzungsbedingungen" (linked from each object page) | `erara-e99943`, `erara-e10570`, all e-rara objects | Low |
| 4 | Library of Congress item pages for `20007812` and `2012663406` | 2 rows | Low (network / human browser) |
| 5 | e-codices object page for `Ms. Rh. 172` plus its rights statement | `zbz-rh-172`, and the e-codices policy generally | Low |

None of these require an email. All five require a browser session from a network that is not
blocked, or a human reading the page and reporting the operative sentences.

## 3. Requests that must be sent, and cannot be replaced by reading

Some questions are not answered anywhere on the web, because the institution has not been
asked. These are drafts; send them, record the reply in the object's review, and update the
register.

### 3.1 Bibliothèque nationale de France — images, derived text, HTR

> Objet : demande d'autorisation — traitement et publication savante d'un manuscrit numérisé
>
> Madame, Monsieur,
>
> Je conduis ARCANA, un projet de recherche ouvert (github.com/LuciusGE/ARCANA) consacré à la
> transcription et à l'étude de textes historiques. Nous travaillons sur le manuscrit Français
> 14783 (ark:/12148/btv1b9061405q), dont le texte est depuis longtemps dans le domaine public.
>
> Nous souhaitons savoir :
> 1. si les conditions d'utilisation de Gallica autorisent la publication, sous licence libre et
>    à des fins non commerciales, d'une transcription savante de ce manuscrit ;
> 2. si la rediffusion des fichiers images dans un dépôt public est autorisée, et à quelles
>    conditions ;
> 3. si le traitement automatisé des images (reconnaissance d'écriture manuscrite, y compris via
>    des plateformes tierces) est autorisé, et si la réponse diffère pour un traitement local ;
> 4. quelles conditions s'appliquent à l'accès en masse, à IIIF et à la constitution d'un corpus ;
> 5. quelle mention de source est exigée.
>
> Nous ne publierons aucune image tant que ces questions ne seront pas éclaircies, et nous
> consignerons votre réponse dans nos registres publics.
>
> Respectueusement,

*(French, because BnF's terms and staff operate in French; the English equivalent should be
prepared if the reply suggests it.)*

### 3.2 Biblioteca Apostolica Vaticana — authorisation for images

> Oggetto: richiesta di autorizzazione per la riproduzione di immagini — Reg. lat. 1283a
>
> The site states that neither text nor images may be reproduced without the Library's
> authorisation. ARCANA therefore requests authorisation, or a statement of the conditions under
> which scholarly, non-commercial reproduction would be permitted, for the digitised images of
> Reg. lat. 1283a (Picatrix, Latin).

If refused, the row becomes `NOT_SUITABLE` and the work's catalogue entry remains, with the
Vatican witness described but not reproduced.

### 3.3 British Library — digitisation status and reuse of a specific manuscript

> Please confirm (a) whether Harley MS 3469 (Splendor Solis) and Sloane MS 3648 are currently
> available as digitised images through the Library's manuscript viewer, (b) what rights
> statement applies to those images, and (c) whether the non-commercial restriction in clause
> 6.5 of the Library's terms applies to scholarly publication of transcriptions and of images in
> an open repository.

### 3.4 Wellcome Collection — licence for a specific item

> The catalogue API for work xs3kfk3p returned no licence field. Please confirm the licence
> applying to the digitised images of this copy and the credit line required.

### 3.5 e-rara / ZB Zürich / e-codices

> Confirm the terms of use applying to the digital images of Ms. Rh. 172, and whether
> redistribution of the image files in a public repository is permitted, or only viewing and
> citation.

## 4. Questions ARCANA must answer for itself, not ask anyone

These are internal policy questions that no institution can settle.

1. **The CC BY 4.0 conflict.** ARCANA publishes its own output under CC BY 4.0, which permits
   commercial reuse. Several sources will be non-commercial (`RIGHTS_DECISION_MATRIX.md` §7).
   Until a per-object answer exists, derived output from those sources is not published. A
   project-wide decision — e.g. a separate non-commercial output licence for such objects — is
   needed and is not made here.
2. **Whether `unknown` may ever be published on.** Current rule: no. Any exception needs an
   explicit governance decision (`GOVERNANCE.md` §4.2).
3. **Whether ARCANA will mirror files at all.** Current posture: link, do not mirror. That
   posture is cheap and defensible; abandoning it would require a rights basis per object.
4. **The 180-day rule.** `RIGHTS_POLICY.md` §3 requires `rights-unknown` records to be
   downgraded or opened as issues within 180 days. Eleven of twelve rows expire in that sense by
   June 2027; `next_review_date` is set accordingly.

## 5. What a future reviewer should do first

1. Read this file, then `INSTITUTION_TERMS.md`, then the object's row.
2. Pick item 1–5 in §2 and actually read the page. Quote the operative sentence into
   `INSTITUTION_TERMS.md` with today's date.
3. Update the row: values, `evidence_urls`, `review_status`, `review_confidence`, `notes`.
4. Re-derive the `conclusion_code` — it is an output, not an input.
5. If the row moves, update the corresponding `catalog/core-20/individual/…md` rights summary,
   because the catalogue must not claim more than the register supports.

## 6. Records that do not exist yet, and should not be invented

For eight of the twenty works, no digital object has been verified at all
(`02`, `04`, `05`, `08`, `09`, `10`, `11`, `12`, `13`, `16`, `20` in whole or part — see the
individual files). For these there is no register row, because a row requires a specific object
with a resolving identifier. Creating a row for "the manuscript in some library" would produce
a rights determination about nothing.

When a specific object is identified, it gets: an entry in `catalog/editions/editions.json`, a
row in the register, and — if it is a manuscript ARCANA catalogues at object level — a folder
under `manuscripts/`. Not before.
