# Clavicule de Salamon — Bibliothèque nationale de France, Français 14783

**ARCANA pilot record · status: metadata only · no transcription, no translation, no images**

---

## What this record is

The first manuscript registered in ARCANA, and the test case for the project's data
model. It describes one physical object — a fifteenth-century French manuscript of the
*Clavicula Salomonis* tradition held by the Bibliothèque nationale de France — and
nothing more.

| | |
|---|---|
| **Title as recorded** | *Clavicule de Salamon* |
| **Conventional Latin title** | *Clavicula Salomonis* |
| **Institution** | Bibliothèque nationale de France (BnF) |
| **Collection** | Français |
| **Shelfmark** | Français 14783 |
| **Date** | 15th century *(as reported, not verified)* |
| **Language** | French — coded `frm` (Middle French) in the record |
| **Extent** | 142 pages *(as reported, not counted)* |
| **Persistent identifier** | `ark:/12148/btv1b9061405q` |
| **Official access** | https://gallica.bnf.fr/ark:/12148/btv1b9061405q |
| **ARCANA id** | `clavicula-salomonis-bnf14783` |

Machine record: [`metadata.json`](metadata.json) · Rights: [`rights.md`](rights.md) ·
Sources: [`bibliography.md`](bibliography.md)

## What has actually been done

- [x] Object identified with institution, collection, shelfmark and ARK.
- [x] Record created in the ARCANA schema and indexed in `catalog/catalog.json`.
- [x] Rights position recorded as **unresolved**, with the questions to BnF written
      down (`rights.md`).
- [x] The distinction between *reported* and *verified* data made explicit field by
      field (`metadata.json` → `verification.pending`).

## What has not been done

- [ ] **No transcription.** Not a single folio. `transcription_status: not-started`.
      `transcription/diplomatic.md` and `normalized.md` are conventions and a status
      plan, not text.
- [ ] **No translation** into Chinese, English or any other language.
      `translation_status: not-started`.
- [ ] **No images.** No facsimile files are in this repository. The rights position on
      BnF digital surrogates is unresolved, and `RIGHTS_POLICY.md` rule 4 forbids
      publishing them meanwhile.
- [ ] **No collation** against other witnesses, and no attempt to characterise the
      recension.
- [ ] **No physical inspection.** No dimensions, material, binding, hand description
      or condition recorded, because none has been observed.
- [ ] **No chapter or section structure asserted.** The manuscript's internal
      divisions have not been read and are therefore not described here. Anything
      claiming to list its contents at this stage would be invented.

If you are looking for a transcription of this manuscript, ARCANA does not have one.
That is stated here rather than implied by an empty file.

## Accessing the manuscript

ARCANA publishes the identifier and the link, not a copy:

- Gallica (BnF digital library): https://gallica.bnf.fr/ark:/12148/btv1b9061405q
- ARK: `ark:/12148/btv1b9061405q`

Access conditions, image quality, download options and permitted reuse are set by
BnF, not by ARCANA. Read BnF's own terms; do not assume that a free download is a
redistribution right.

## The attribution problem, stated plainly

The text is traditionally attributed to King Solomon. That attribution is legendary.
It appears in `metadata.json` as `attributed_author`, never as `author`, because:

- no witness of the *Clavicula Salomonis* tradition has an established authorship;
- the attribution is a historical claim made *by* the texts and their scribes, and is
  itself one of the more interesting things about them;
- catalogues and secondary literature routinely restate the legendary attribution in
  the grammar of fact, and the confusion propagates from there.

ARCANA records the attribution as a claim about the tradition. It does not record it
as a fact about the book.

## Why this manuscript first

It is a real object with a real catalogue record, real rights ambiguity and a real
textual tradition — which makes it a fair test. A data model that survives one BnF
record is not proven; a data model that has to say "we do not know" in twelve places
and still remain usable is at least asking the right questions.

The next records will come from a different institution, in a different language
tradition, precisely to find where this schema breaks.

## Citing this record

Cite the object, not ARCANA's description of it, wherever the object is what you mean:

> Paris, Bibliothèque nationale de France, Français 14783 (*Clavicule de Salamon*),
> 15th century. ark:/12148/btv1b9061405q.

Cite ARCANA only for the record itself, and say which version:

> ARCANA, record `clavicula-salomonis-bnf14783`, v0.1.0 (2026-12-09),
> https://github.com/LuciusGE/ARCANA/tree/main/manuscripts/clavicula-salomonis-bnf14783.

Do not cite this record for a date, an extent or a content summary without reading
`verification.pending` first: those fields are *reported*, not *verified*.

## Update 2026-12-10: the PDF arrived

A Gallica PDF for this shelfmark was supplied by the project maintainer and examined. It changes the
record in four ways, none of them a claim of completion:

1. **The shelfmark is confirmed from the object itself** — page 1 of the PDF reads
   *"Source gallica.bnf.fr / Bibliothèque nationale de France. Département des Manuscrits. Français 14783"*.
2. **The extent is now measured, not merely reported**: 152 PDF pages, of which pages 1–2 are BnF's
   cover sheet and reuse statement and pages 3–152 are images of the object. That gives **150 image
   pages against the catalogue's 142**, a difference of 8 that is recorded and *not* explained
   (covers, binding shots, guards and counting conventions are all candidates).
3. **The identifier does not match.** The PDF is `ark:/12148/btv1b10855360r`; this record was built
   on `ark:/12148/btv1b9061405q`. Two objects are now registered for one shelfmark, and their
   relationship is unverified because Gallica remains unreachable from here.
4. **The rights question is partly answered, by BnF's own words** on page 2: non-commercial and
   academic reuse is free with the source mention; commercial reuse requires a paid licence. Text
   publication is therefore permitted under conditions; **images are still not published**, because
   redistribution is not named and Gallica's database right is asserted.

What has *not* changed: **no transcription exists**, no page has been OCR'd (no engine is available),
and the delivered resolution — about 1024 px wide, ~72 dpi at page size — sits below the 300 ppi
threshold this project requires for diplomatic transcription. The PDF makes the manuscript readable;
it does not make it transcribable at scholarly quality, and those are different things.

Full record: `rights.md` §9 · review `rights/reviews/BNF-FR14783.md` §12 · register rows
`bnf-fr14783`, `bnf-fr14783-pdf` · manifests `digitization/manifests/`.
