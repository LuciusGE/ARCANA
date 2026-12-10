# Citation Policy

What counts as a source, what may be claimed with it, and the seven ways a bibliography is faked.

---

## 1. Grading

| Grade | Meaning | May support |
|---|---|---|
| `primary_source` | The object itself, or a transcription of it made by ARCANA | A claim about that object |
| `official_catalogue` | The holding institution's own catalogue record | Identification, extent, dating *as reported* |
| `scholarly_publication` | A monograph, article, critical edition with a verifiable imprint | Historical and philological claims |
| `academic_database` | A maintained scholarly database (a manuscript census, a prosopography) | Identification and relations, with the database's own caveats |
| `specialist_reference` | A dictionary, lexicon, or reference work of the field | Term meanings, name forms |
| `secondary_website` | A project site, blog, enthusiast page | **A pointer only** — "discussed at …" |
| `unverified_source` | Cited by someone else; item not seen | Nothing. It may appear in a bibliography only as a to-do |

Only the first five may back a factual statement in an annotation, a glossary definition, or a
knowledge-graph relation.

## 2. What always needs a citation

Dates · authorship and attribution · shelfmarks · extents · term meanings · any claim about what a
historical community believed or did · every relation in the knowledge graph · every number in a
quality report (with its method).

What does not: the project's own editorial decisions, which are labelled as such instead.

## 3. The seven ways a bibliography is faked

Named so they can be recognised, because all seven are common and all seven look like scholarship:

1. **The plausible article.** A title, journal and year that read correctly and do not exist.
2. **The invented DOI.** A DOI-shaped string that resolves to nothing.
3. **The borrowed citation.** Copied from another bibliography, never seen, cited as read.
4. **The search-result citation.** A snippet treated as the item.
5. **The page that is not there.** A real book cited to a page range that does not discuss the point.
6. **The upgraded source.** A blog post described as a "study"; a catalogue description described as
   "scholarship".
7. **The ghost scholar.** An expert whose endorsement is implied and never given.

ARCANA records `citation_status` on every entry precisely so that 3 and 4 can be labelled instead of
laundered. `cited_from_secondary` is an honest status; an unmarked borrowed citation is not.

## 4. Form

Author, *Title*, place: publisher, year, pages. For articles: author, "title", *Journal* vol (year),
pages. Digital: stable identifier (ARK, DOI, URN) preferred over any URL; the URL and access date are
recorded alongside, because identifiers outlive links.

## 5. Quotation practice

- Quote the operative sentence, not a summary, whenever the argument turns on wording — especially for
  rights statements and cataloguer's notes.
- Mark omissions with `[…]`, never silently.
- A quotation in a modern edition carries that edition's rights (`RIGHTS_POLICY.md` rule 3).
- A translation of a quotation is ARCANA's, and is marked as such.

## 6. Current state

`editorial/references/bibliography.json` holds the entries this phase actually used. Most are
`official_catalogue` or `secondary_website`; several are `to_obtain` or `cited_from_secondary`, and
are labelled that way rather than promoted. There is no entry in the file that ARCANA has not either
read or explicitly marked as unread.
