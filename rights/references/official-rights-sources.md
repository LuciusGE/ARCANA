# Official Rights Sources

The sources ARCANA treats as authoritative, with what each is authoritative *for*, and whether
it was actually retrieved during the 2026-12-09 review.

> A source is listed here only if it is the rights holder's own publication or a standards body's
> own vocabulary. Aggregators, blogs, and "copyright explained" pages are not listed, and are
> never used as a rights basis.

---

## 1. Controlled vocabularies and standards

| Resource | URL | Authoritative for | Retrieved |
|---|---|---|---|
| RightsStatements.org | https://rightsstatements.org/ | A controlled vocabulary of statements about the copyright status of digital objects | Yes (individual concept pages) |
| RightsStatements concept URIs | `https://rightsstatements.org/vocab/<Code>/1.0/` | The URI form itself | Yes — `InC`, `NoC-NC`, `CNE`, `NKC` confirmed to resolve and to carry the expected titles |
| Creative Commons licences | https://creativecommons.org/licenses/ | Licence texts and URIs | Partly (licence texts are in `../LICENSES/`) |
| CC0 1.0 | https://creativecommons.org/publicdomain/zero/1.0/ | A rights-holder waiver of rights | Yes — official text in `LICENSES/CC0-1.0.txt` |
| CC BY 4.0 | https://creativecommons.org/licenses/by/4.0/ | Attribution licence | Yes — `LICENSES/CC-BY-4.0.txt` |
| Public Domain Mark 1.0 | https://creativecommons.org/publicdomain/mark/1.0/ | A **statement** that a work is believed free of copyright restrictions — **not** a CC0 waiver | Yes (HTTP 200; text not mirrored) |
| Public domain tools overview | https://creativecommons.org/public-domain/ | The distinction between CC0 and the Public Domain Mark | Yes |

**Codes in use, verified 2026-12-09:** `InC` (In Copyright), `NoC-NC` (No Copyright —
Non-Commercial Use Only), `CNE` (Copyright Not Evaluated), `NKC` (No Known Copyright). Other
codes exist in the vocabulary (`InC-EDU`, `InC-NC`, `NoC-OKLR`, `NoC-US`, `Und`, …) and must be
verified at the vocabulary before use — never composed from memory. CI rejects URIs that do not
match `https://rightsstatements.org/vocab/<Code>/1.0/`.

**Two things the vocabulary does not do**, which reviews must not assume it does:

1. It says nothing about contract terms. A `NKC` object can still be governed by terms that
   forbid redistribution.
2. It grants nothing. There is no permission in a status statement.

## 2. Holding institutions

| Institution | Terms / rights page | Retrieved 2026-12-09 | Notes |
|---|---|---|---|
| Bibliothèque nationale de France | https://gallica.bnf.fr/accueil/fr/html/conditions-dutilisation-de-gallica | **No — HTTP 403** | Also https://www.bnf.fr/en/reproduction-documents (not read) |
| British Library | https://www.bl.uk/terms | Yes | Clause 6.5 (commercial reuse), 8.2 (reader's responsibility) quoted in `../INSTITUTION_TERMS.md` |
| British Library copyright guide | https://bl.libguides.com/copyright/copying-at-the-british-library | No | Recorded target |
| Bayerische Staatsbibliothek | https://www.digitale-sammlungen.de/en/download-options | No (page recorded, not read) | Object page with PD Mark was read |
| Biblioteca Apostolica Vaticana | https://digi.vatlib.it/ | Yes | Explicit authorisation requirement quoted |
| Library of Congress | https://www.loc.gov/ | **No — HTTP 403** | Item pages unread |
| National Library of Israel | https://www.nli.org.il/ | **No — HTTP 403** | — |
| e-rara | https://www.e-rara.ch/ | Object pages yes; terms no | PD Mark observed on two objects |
| e-codices | https://www.e-codices.ch/ | **No — connection timeout** | — |
| Wellcome Collection | https://wellcomecollection.org/ | API only | Item licence field returned null |
| Europeana | https://www.europeana.eu/ | **No — HTTP 403** | Aggregator; never a rights basis for a holding institution's object |
| Folger Shakespeare Library | https://catalog.folger.edu/ | No (challenge page) | — |

## 3. What is deliberately absent

- **No "copyright for libraries" blog posts, no Wikipedia, no AI-generated summaries.** They are
  useful for orientation and useless as evidence.
- **No aggregator boilerplate** (Europeana, Google Books, Internet Archive, HathiTrust) as a
  substitute for the holding institution's own statement. An aggregator's terms govern the
  aggregator's copy; they do not grant rights over the institution's files.
- **No third-party transcriptions or OCR sites** as a rights basis, however convenient.
- **No inferred URLs.** Where a deep link could not be confirmed, the register records a portal
  URL with an explicit note, rather than a plausible-looking path.

## 4. How to check a new source before using it

1. **Is it the rights holder?** If not, it is a discovery source, not a rights source.
2. **Is it about *this object*?** A general policy page settles less than it appears to.
3. **Does it state a permission, or a status?** These are different, and only the first
   authorises anything.
4. **Can you quote the operative sentence?** If not, you have a summary, and a summary is not
   evidence.
5. **Did you record the date?** Terms change; undated evidence cannot be reviewed.

## 5. Re-check cadence

| Source | Cadence |
|---|---|
| Institution terms pages | Annually, and on every re-review |
| Object rights statements | On re-review, and whenever the object is re-digitised |
| RightsStatements vocabulary | On schema change only (code list is stable) |
| CC licence texts | On dispute only |
