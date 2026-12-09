# Citation Guidelines

How to cite what ARCANA publishes, and how ARCANA cites what it uses. The second half
matters more: a project that demands precise citation from others must be precise itself.

---

## 1. Citing a manuscript

Cite the **object**, not ARCANA's description of it, whenever the object is what you mean.
This is almost always what you mean.

> Paris, Bibliothèque nationale de France, département des Manuscrits, Français 14783
> (*Clavicule de Salamon*), 15th century, p. 37.

Elements, in order: place · institution · collection · shelfmark · (title) · date · location
within the object.

Rules:

- **Shelfmark in the institution's form.** "Français 14783", not "fr. 14783" unless that is
  the institution's usage.
- **Location within the object**: page or folio, per the numbering established in
  `transcription/README.md` for that manuscript. If the numbering is unsettled, say so.
- **Add the ARK** where the institution assigns one:
  `ark:/12148/btv1b9061405q`.
- **Do not cite ARCANA as the source of a manuscript's date or extent** without checking
  that the record's `verification.pending` does not list that field.

## 2. Citing an ARCANA record

A record is a dataset object with a version. Cite it as one:

> ARCANA, *The Open Digital Library of Esoteric Manuscripts*, record
> `clavicula-salomonis-bnf14783`, v0.1.0 (2026-12-09),
> https://github.com/LuciusGE/ARCANA/tree/main/manuscripts/clavicula-salomonis-bnf14783
> (accessed 2027-03-04).

Required: the record id, the version or release tag, the URL, and the access date. ARCANA
records change; an unversioned citation points at something that no longer exists.

## 3. Citing a transcription

A transcription is a scholarly work with an author and a coverage limit. Both must appear:

> [Transcriber name or handle], diplomatic transcription of Paris, BnF, Français 14783,
> pp. 1–12, in ARCANA v0.1.x, https://… (CC BY 4.0).

Rules:

- **State the coverage.** "pp. 1–12 of 142" prevents the reader from assuming you have the
  whole text.
- **State the verification level** where it matters: a machine draft is not a transcription,
  and citing one as such misattributes its reliability.
- **Credit the transcriber.** ARCANA's CC BY 4.0 makes attribution a licence condition, not
  a courtesy.

## 4. Citing a translation

> [Translator], Chinese translation of *[title]*, pp. 1–12, from the diplomatic
> transcription by [transcriber], ARCANA v0.1.x (CC BY 4.0).

A translation carries two authorships: the historical text's and the translator's. Cite
both. Do not present a translation as though it were the manuscript speaking.

## 5. Citing ARCANA's documentation or policies

> ARCANA, *RIGHTS_POLICY* v1.0 (2026-12-09), https://…/RIGHTS_POLICY.md.

Policies are versioned because they change, and a citation to "ARCANA's policy" without a
version is a citation to nothing in particular.

## 6. How ARCANA cites its own sources

Reciprocal obligations:

| ARCANA publishes | ARCANA must |
|---|---|
| A link to an institution's viewer | Credit the institution by name, and not imply endorsement |
| An image, where permitted | Reproduce the institution's exact required attribution string, verbatim |
| Catalogue facts | Say which catalogue, and when it was read |
| A modern edition's readings or sigla | Declare the debt in the transcription header and in `collation/` |
| A contributor's work | Credit them in the file header, `metadata.json`, and release notes |

**Never** cite a source that was not consulted. **Never** write "see the literature" as
though it were a citation. **Never** reproduce a citation from a secondary source without
marking it `cited-from-secondary` — the practice of copying citations without reading the
item is how fabricated bibliographies accumulate.

## 7. Citing the project as a whole

Machine-readable metadata is in `CITATION.cff`. A human-readable citation:

> The ARCANA Project. *ARCANA: The Open Digital Library of Esoteric Manuscripts*, v0.1.0.
> 2026-12-09. https://github.com/LuciusGE/ARCANA

No DOI is registered. Do not invent one, and do not cite a DOI that a repository interface
may display for an archived snapshot unless you have checked that it resolves.

## 8. A note on what a citation promises

A citation is a promise that the cited thing exists, says what you say it says, and can be
found by the reader. In a field where a great deal of secondary literature repeats claims
traced back to nothing, that promise is the whole value of the citation.

When ARCANA cannot keep it, the record says so: `unverified`, `to-obtain`,
`cited-from-secondary`. Those labels are not embarrassments. They are the difference between
a bibliography and a decoration.
