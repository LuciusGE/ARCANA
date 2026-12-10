# Terminology Policy

The glossary is the project's longest-lived asset and its easiest to corrupt. This document sets the
rules that keep a historical term from becoming a modern slogan.

---

## 1. Why a controlled vocabulary, and why it is not a dictionary

A glossary entry records **what a term meant where it is attested**, and what ARCANA will render it
as. It is not a definition of the concept in general, and it is not a translation memory: the same
Latin term can carry different senses in two texts of the same century, and a glossary that collapses
them makes both unreadable.

## 2. Identifiers

`TERM-000001` — assigned once, never reused, never renumbered. A Chinese or English label is **never**
an identifier: labels change with scholarship, ids do not.

## 3. Required fields

`term_id`, `original_form`, `normalized_form`, `original_language`, `original_script`,
`transliteration`, `chinese_preferred_label`, `english_preferred_label`, `alternative_labels`,
`historical_meaning`, `contextual_meaning`, `linguistic_origin`, `source_work_ids`,
`source_object_ids`, `source_page_ids`, `related_terms`, `broader_concepts`, `narrower_concepts`,
`bibliography`, `certainty`, `review_status`.

**Empty is allowed; invented is not.** A term whose Chinese rendering is not established gets
`chinese_preferred_label: null` and a note, rather than a plausible-looking coinage.

## 4. Classification

Multi-valued, from: `ritual_magic`, `ceremonial_magic`, `alchemy`, `astrology`,
`hermetic_philosophy`, `kabbalah`, `angelology`, `demonology`, `divination`,
`planetary_correspondence`, `magical_symbol`, `religious_terminology`,
`medieval_scholastic`, `manuscript_terminology`.

A term belongs to several categories more often than to one. Do not average it into the tidiest.

## 5. Languages

Labels are supported for Latin, French, English, German, Greek, Hebrew, Arabic and Simplified
Chinese. For about half the entries some fields are legitimately empty. A field filled to look
complete is worse than an empty one, because a reader cannot tell which is which.

## 6. Variants are data

Historical spellings, dialect forms, transliterations and competing scholarly renderings are recorded
as `alternative_labels` with a source each. **They are never silently merged into a modern standard
form.** The whole point of the entry is that a fifteenth-century scribe wrote something specific.

## 7. The rule that governs translation use

> The glossary provides **suggestions**, not a substitution table.

A translator consults the entry, chooses a rendering for the passage, and records the choice on the
segment (`glossary_terms` with the sense applied). Where the passage demands a different rendering,
the divergence is written down. Automatic find-and-replace across a ritual text is not translation;
it is a way of making two different instructions look identical.

## 8. Certainty

`verified` (attested in a source ARCANA has read) · `strongly_supported` · `probable` ·
`conjectural` · `unknown` · `disputed`.

`disputed` requires both positions stated with sources. This corpus has several terms — *clavicula*
itself among them — whose period sense is argued about, and the entry must show the argument rather
than settle it.

## 9. SKOS export

`../knowledge-graph/concepts.ttl` serialises the glossary as SKOS: `skos:Concept`,
`skos:prefLabel` (one per language), `skos:altLabel`, `skos:definition`, `skos:scopeNote`,
`skos:broader`, `skos:narrower`, `skos:related`, `skos:inScheme`. Language tags are BCP 47
(`zh-Hans`, `en`, `la`, `fr`, `de`, `grc`, `he`, `ar`). `validate_glossary.py` checks that no
language has two preferred labels on one concept.

## 10. Provenance of a definition

Every `historical_meaning` cites at least one of: a dictionary or glossary of the period (Du Cange,
Lewis & Short, FEW, a period lexicon), a cited edition's apparatus, or an attested context in a
manuscript ARCANA has read. Absent all three, the field is `null` and `certainty` is `unknown`.

**Modern occultist literature is not a source for a period meaning.** It may be cited as reception
history, labelled as such, in a `scopeNote` — never as the definition.

## 11. Current state

24 seed terms, all attested in the project's own working texts or its catalogue apparatus, each with
certainty and at least one bibliography entry. `terminology_status` is `seed` for ARCANA-001 and
`none` elsewhere. No entry is `reviewed`.
