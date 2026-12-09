# Institution Terms

Per-institution records, with the exact wording read, the URL, and the date.

> **Rule:** a quotation below is what the institution's page said on the date recorded. Terms
> change without notice. Where a page could not be retrieved, that is recorded as the finding —
> not replaced by what the page is generally understood to say.

Every entry distinguishes three things that are routinely conflated:

- **Access** — can you see it?
- **Statement** — what does the institution assert about copyright in the file?
- **Permission** — what may you do with it, under its terms?

---

## 1. Summary table

| Institution | Portal | Statement observed | Permission for redistribution | Read on |
|---|---|---|---|---|
| Bibliothèque nationale de France | Gallica | Not read | `unknown` | — (HTTP 403) |
| Bayerische Staatsbibliothek | digitale-sammlungen.de | Public Domain Mark 1.0 (on object `bsb00137282`) | `unknown` | 2026-12-09 |
| Universitätsbibliothek Basel / e-rara | e-rara.ch | Public Domain Mark (on object) | `unknown` | 2026-12-09 |
| Stiftung der Werke von C. G. Jung / e-rara | e-rara.ch | Public Domain Mark (on object) | `unknown` | 2026-12-09 |
| British Library | bl.uk | Public domain marking exists; terms restrict commercial reuse | `unknown` (object-specific) | 2026-12-09 |
| Biblioteca Apostolica Vaticana | digi.vatlib.it | "All rights reserved… may not be reproduced… without the authorisation" | `not_allowed` (absent authorisation) | 2026-12-09 |
| Library of Congress | loc.gov | Not read | `unknown` | — (HTTP 403) |
| National Library of Israel | nli.org.il | Not read | `unknown` | — (HTTP 403) |
| Europeana | europeana.eu | Not read | `unknown` | — (HTTP 403) |
| e-codices | e-codices.ch | Not read | `unknown` | — (connection timeout) |
| Wellcome Collection | wellcomecollection.org | Licence not exposed in catalogue API response for the item checked | `unknown` | 2026-12-09 |
| Folger Shakespeare Library | catalog.folger.edu | Not read (catalogue only) | `unknown` | — |

**Nothing in this table is a green light.** The most permissive entry above is "a public domain
mark was observed", which per `RIGHTS_DECISION_MATRIX.md` R3/R4 does **not** authorise ARCANA to
redistribute files.

## 2. Bibliothèque nationale de France (Gallica)

- Terms page recorded as a target: `https://gallica.bnf.fr/accueil/fr/html/conditions-dutilisation-de-gallica`
- Reproduction and reuse: `https://www.bnf.fr/en/reproduction-documents`
- **Status: not read.** Requests to `gallica.bnf.fr` returned HTTP 403 (edge protection) on
  2026-12-09, both for the terms page and for object pages.
- Consequence: every BnF object in ARCANA is `unknown` for redistribution, and the pilot
  manuscript remains `METADATA_AND_LINK_ONLY`.
- The eight questions to put to BnF are recorded in
  `../manuscripts/clavicula-salomonis-bnf14783/rights.md` §4 and mirrored in
  `reviews/BNF-FR14783.md`.

## 3. Bayerische Staatsbibliothek (digitale-sammlungen.de)

Read 2026-12-09 on `https://www.digitale-sammlungen.de/en/details/bsb00137282`:

- The object page displays **"Public Domain Mark 1.0 Universal"** (both the German
  "Universell" and the English "Universal" forms appear in the page).
- The page offers a **PDF download** and exposes a IIIF Presentation manifest:
  `https://api.digitale-sammlungen.de/iiif/presentation/v2/bsb00137282/manifest`
- Download and attribution conditions are published at
  `https://www.digitale-sammlungen.de/en/download-options` — **not yet read**.
- **Conclusion held:** the work is public domain by the institution's own statement; the
  permission to redistribute the *files* is `unknown` until the download-options page is read.
  A Public Domain Mark asserts status, not a grant (`RIGHTS_DECISION_MATRIX.md` R4).

This is the clearest available case in the corpus of the distinction ARCANA is built around:
the institution has said something strong about copyright and nothing (yet, to us) about
permission for republication.

## 4. e-rara (Swiss digitised rare books)

Read 2026-12-09:

- `https://www.e-rara.ch/bau_1/content/titleinfo/27751740` — *De praestigiis daemonum… Libri V*,
  Universitätsbibliothek Basel; page displays **Public Domain Mark**; DOI
  `10.3931/e-rara-99943`.
- `https://www.e-rara.ch/cgj/content/titleinfo/3179372` — *Rosarium philosophorum…*, Stiftung
  der Werke von C. G. Jung, Zürich; page displays **Public Domain Mark**; DOI
  `10.3931/e-rara-10570`.
- Both pages carry a "Nutzungsbedingungen" (terms of use) link. **Those terms were not read**;
  the pages were retrieved but the linked conditions were not followed.
- **Conclusion held:** `unknown` for redistribution; `METADATA_AND_LINK_ONLY` in the register,
  with the PD Mark recorded as a statement, not as permission.

## 5. British Library

Read 2026-12-09, `https://www.bl.uk/terms`:

> "…are the copyright of the British Library Board, or are materials which are in the public
> domain or made available under a Creative Commons licence. Where content is marked as public
> domain, the Library believes it to be in…"

> "6.5 Readers shall not re-use Content for any commercial purposes unless expressly prior
> authorised in writing by the Library and then subject to such further terms as the Library
> may re…"

> "8.2 It shall be the responsibility of Readers to accurately assess the copyright status of
> Content prior to undertaking copying or photography."

Two consequences:

1. **The Library does not warrant status for you.** Clause 8.2 places the assessment on the
   reader — which is precisely why ARCANA performs and records its own assessments rather than
   relying on a portal label.
2. **Commercial reuse is restricted by contract, not by copyright.** This collides with
   ARCANA's own CC BY 4.0 output licence, which permits commercial reuse by others. The
   conflict is recorded per object (`RIGHTS_DECISION_MATRIX.md` §7); it is not resolved by
   choosing the convenient side.

Related reading recorded as a target, not yet read:
`https://bl.libguides.com/copyright/copying-at-the-british-library`.

## 6. Biblioteca Apostolica Vaticana (digi.vatlib.it)

Read 2026-12-09, `https://digi.vatlib.it/`:

> "Copyright © Vatican Library All rights reserved. The contents of this site are protected by
> copyright. Neither the text nor the images may be reproduced, in any form, without the
> authorisation of the Vatican Library, 00120, Vatican City."

This is the most explicit statement in the corpus, and it is a `not_allowed` for image
reproduction absent written authorisation. Consequences:

- Any Vatican object is at best `HOLD_FOR_PERMISSION`.
- A permission request is the correct next step, and the review draft in `reviews/` records
  what to ask.
- Transcription publication is **not** forbidden by that sentence, which speaks of text and
  images on the site; it is therefore `unknown`, not `not_allowed`. The distinction matters and
  is recorded rather than flattened.

## 7. Library of Congress (loc.gov)

- Recorded targets: `https://www.loc.gov/item/20007812/` (Agrippa, 1533) and
  `https://www.loc.gov/item/2012663406/` (Malleus, 1494).
- **Status: not read.** Requests returned HTTP 403 on 2026-12-09.
- LOC publishes a "Rights & Access" statement per item. When readable, that statement governs;
  and as the task brief correctly notes, a U.S. federal institution's rights note is not a
  global authorisation.
- Consequence: both objects are `unknown`, `HOLD_FOR_PERMISSION`.

## 8. National Library of Israel (nli.org.il)

- Recorded target: `https://www.nli.org.il/en/discover/judaism/jewish-bookshelf/zohar`
- **Status: not read** (HTTP 403, 2026-12-09).
- NLI digitised objects carry per-item rights statements; none was read, so nothing is
  concluded about the Zohar witnesses, Sefer Yetzirah editions or Sefer Raziel printings.

## 9. Europeana / e-codices / Folger / Wellcome

| Institution | What was attempted | Result |
|---|---|---|
| Europeana | Portal availability | HTTP 403, 2026-12-09 |
| e-codices | Object page for Zürich, ZB Ms. Rh. 172 | Connection timeout, 2026-12-09 |
| Folger | Catalogue record 378386 | HTTP 202 (challenge page), 2026-12-09; no content read |
| Wellcome | Catalogue API `works/xs3kfk3p` | 200; item licence field returned `null`, so no licence was read |

For all four, the register value is `unknown`, with the access failure recorded as the reason.
An aggregator's boilerplate is never used as a substitute for the holding institution's terms.

## 10. What must happen before any of these become `allowed`

1. The terms page is read, and the operative sentences are quoted here with a date.
2. The object's own statement is read and distinguished from the terms (§1 table, two columns).
3. The specific act is named (redistribution? transcription publication? AI training?) and
   matched against the quoted sentences.
4. Where the terms are silent on that act, a written question is sent, and the object stays
   `HOLD_FOR_PERMISSION` until a reply is recorded.

Only then does a cell turn green — and only that cell.
