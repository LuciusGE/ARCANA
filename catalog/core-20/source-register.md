# Source Register

Every URL used in the Phase I review, what it was used for, and what actually happened when it
was requested on 2026-12-09.

> **Two things this file is for.** First, so that a reader can check any claim back to its
> source. Second, so that the next reviewer knows which pages are worth trying again and which
> need a different route — a browser, a different network, or an email.

Status codes: `200` read; `403` blocked by edge protection; `202` challenge page; `301`
redirect not followed; `timeout` no response.

---

## 1. Retrieved and used

| URL | Status | What it established |
|---|---|---|
| https://www.digitale-sammlungen.de/en/details/bsb00137282 | 200 | Object title `Ars notoria - BSB Clm 30010`; shelfmark Clm 30010; **Public Domain Mark 1.0** displayed; PDF download offered; IIIF manifest URL present |
| https://api.digitale-sammlungen.de/iiif/presentation/v2/bsb00137282/manifest | — | Manifest URL as it appears on the object page; manifest contents not fetched |
| https://www.digitale-sammlungen.de/en/download-options | not read | Attribution and download conditions — **the page that would decide redistribution** |
| https://www.e-rara.ch/bau_1/content/titleinfo/27751740 | 200 | Weyer 1563, UB Basel; Public Domain Mark; DOI 10.3931/e-rara-99943 |
| https://doi.org/10.3931/e-rara-99943 | 302 → resolves | Confirms the DOI points at the e-rara object |
| https://www.e-rara.ch/cgj/content/titleinfo/3179372 | 200 | Rosarium 1550, Stiftung C. G. Jung; Public Domain Mark; DOI 10.3931/e-rara-10570 |
| https://doi.org/10.3931/e-rara-10570 | 302 → resolves | DOI confirmed |
| https://www.bl.uk/terms | 200 | Clause 6.5 (no commercial re-use without written authorisation); clause 8.2 (reader responsible for assessing copyright) |
| https://digi.vatlib.it/ | 200 | "Copyright © Vatican Library All rights reserved… Neither the text nor the images may be reproduced, in any form, without the authorisation of the Vatican Library" |
| https://api.wellcomecollection.org/catalogue/v2/works/xs3kfk3p | 200 | Title of the 1568 Weyer; workType Books; **item licence field returned null** |
| https://wellcomecollection.org/works/xs3kfk3p | not opened | The human-facing object page; reached only through the catalogue API, so its licence panel was not read |
| https://www.bphv.eu/en/content/picatrix | 200 | Latin witness list: BnF lat. 10272 (s. XV), BnF lat. 7340, Arsenal 1033, BL Sloane 1302/1305/3679, BAV Reg. lat. 1283a, Ambrosiana M. 28 sup., Praha XI a. 19 — **third party, not an official catalogue** |
| https://ptolemaeus.badw.de/work/27 | 200 | Research portal page for the Tetrabiblos; research infrastructure, not a holding institution |
| https://rightsstatements.org/vocab/InC/1.0/ | 200 | Confirms the concept URI form and title "In Copyright" |
| https://rightsstatements.org/vocab/NoC-NC/1.0/ | 200 | "No Copyright - Non-Commercial Use Only" |
| https://rightsstatements.org/vocab/CNE/1.0/ | 200 | "Copyright Not Evaluated" |
| https://rightsstatements.org/vocab/NKC/1.0/ | 200 | "No Known Copyright" |
| https://creativecommons.org/publicdomain/mark/1.0/ | 200 | Public Domain Mark 1.0 — a statement, not a CC0 waiver |
| https://creativecommons.org/licenses/by/4.0/legalcode.txt | 200 | CC BY 4.0 official text (18,657 bytes) — stored in `LICENSES/CC-BY-4.0.txt` |
| https://creativecommons.org/publicdomain/zero/1.0/legalcode.txt | 200 | CC0 1.0 official text (7,048 bytes) — stored in `LICENSES/CC0-1.0.txt` |

## 2. Blocked or unread — recorded as findings

| URL | Status | Consequence |
|---|---|---|
| https://gallica.bnf.fr/ark:/12148/btv1b9061405q | 403 | Pilot object's page, rights statement and extent cannot be confirmed |
| https://gallica.bnf.fr/accueil/fr/html/conditions-dutilisation-de-gallica | 403 | BnF terms unread; every BnF act stays `unknown` |
| https://gallica.bnf.fr/ark:/12148/btv1b10855360r | not fetched (403) | The second ARK for the same shelfmark, carried in the filename of the maintainer-supplied PDF and printed nowhere inside the file. Recorded so that the identifier is traceable even though Gallica cannot be reached |
| https://www.bnf.fr/en/reproduction-documents | not read | BnF reproduction policy unread |
| https://www.loc.gov/item/20007812/ | 403 | Agrippa 1533: title, imprint, Rights & Access unread |
| https://www.loc.gov/item/2012663406/ | 403 | Malleus 1494: imprint and rights note unread |
| https://www.nli.org.il/en/discover/judaism/jewish-bookshelf/zohar | 403 | Zohar topic page unread; no object identified |
| https://www.europeana.eu/ | 403 | Aggregator; would not have been a rights basis in any case |
| https://www.posenlibrary.com/entry/sefer-raziel-book-raziel | 403 | Sefer Raziel entry unread |
| https://www.e-codices.ch/en/list/one/zbz/Ms-Rh-0172 | timeout | Ms. Rh. 172 contents and rights statement unread |
| https://catalog.folger.edu/record/378386 | 202 | Challenge page; Atalanta Fugiens record unread |
| https://searcharchives.bl.uk/catalog/040-002116038 | not opened | Sloane 3648 record unread — **digitisation status unknown** |
| https://searcharchives.bl.uk/catalog/041-003419951 | not opened | Royal 17 A XLII record unread |
| https://www.bl.uk/manuscripts/FullDisplay.aspx?ref=Harley_MS_3469 | not opened | Harley 3469 viewer address follows the Library's long-standing pattern but was **not** confirmed to resolve; recorded as an unverified object URL, not as an available digitisation |
| https://colenda.library.upenn.edu/catalog/81431-p3cf9k77v | 301 | Redirect not followed; object and edition unconfirmed |
| https://gredos.usal.es/handle/10366/45848 | 301 | Redirect not followed |
| https://digitalcommons.usm.maine.edu/jud_sefer_raziel/1/ | not opened | Licence (reported CC BY-NC-ND 4.0) unverified |
| https://www.esotericarchives.com/solomon/heptamer.htm | 200 (not read in depth) | Third-party research site; **not a rights basis**; its transcription and translation carry their own copyright |
| https://thehermeticum.com/texts/corpus-hermeticum/ | not opened | Third-party compilation; not a rights basis |
| https://artsandculture.google.com/asset/splendor-solis/_AH6a-MiAplZRg | not opened | Third-party platform; rights vary by territory; not the Library's statement |
| https://cds.lib.brown.edu/cds-project/furnace-and-fugue | not opened | Modern digital scholarly edition; independent copyright in translation, notes and recordings |

## 3. What the pattern shows

Of roughly two dozen holding-institution attempts, a minority could be read. The inaccessible
ones cluster in three groups:

1. **Edge protection** (403 from Cloudflare or equivalent): BnF Gallica, Library of Congress,
   National Library of Israel, Europeana, Posen Library.
2. **JavaScript / challenge walls** (202): Folger catalogue.
3. **No response**: e-codices.

None of these is a rights position. They are access failures, and they are recorded as such —
which is precisely why ten of the twenty works carry `catalogue_only` or `no_resource_found`
rather than a confident status.

**The route that would work** is a browser session from an unblocked network, or a written
enquiry to the institution. Both are listed in
`../../rights/reviews/remaining-work-reviews.md` §2 and §3, ranked by how many register rows each
would move.

## 4. Rule for adding to this register

Every new URL goes here with: the status code observed, the date, and **what it established**.
A URL that established nothing is still recorded — the fact that a page could not be read is
information the next reviewer needs, and deleting it from the record is how a project ends up
re-attempting the same dead ends.
