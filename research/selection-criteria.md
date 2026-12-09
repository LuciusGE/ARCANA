# Selection Criteria

Why these twenty works, and what would justify a twenty-first.

This file exists so that the Core Collection is a **method** rather than a taste. A project that
lists its favourite grimoires and calls them canonical has no defence when someone asks why the
*Picatrix* is in and the *Book of Soyga* is out.

---

## 1. What the Phase I list is for

Phase I is a **test of the infrastructure**, not a canon. Twenty works were chosen so that the
data model, the rights system and the catalogue conventions would be exercised across:

- four language families (Latin, Greek, Hebrew/Aramaic, Arabic) plus vernacular transmission;
- four kinds of textual object (single text, textual complex, compilation, corpus);
- five kinds of rights situation (public-domain with a readable statement, public-domain with an
  unread statement, institution that forbids reproduction, blocked access, no object found);
- two very different scholarly uses (textual editing; social and religious history).

A list of twenty grimoires would have tested none of that.

## 2. The criteria, in order of weight

### 2.1 Textual or historical consequence (weight: highest)

Does the work change what later people wrote, copied, printed or argued about? *Picatrix* is in
because Latin astral magic runs through it. *Malleus maleficarum* is in because two centuries of
prosecution discourse quote it. *Corpus Hermeticum* is in because a fifteenth-century translation
of it reorganised European ideas about ancient wisdom.

Consequence is not the same as fame. Several of these works are famous mainly among modern
enthusiasts and comparatively minor in the scholarship; they are included where their *modern*
reception is itself a legitimate object of study (see 2.5).

### 2.2 Representativeness of a tradition, on that tradition's own terms

Each of the thirteen category ids in `catalog/categories.json` should be exercised by at least
one Phase I work, and no tradition should be represented only through another tradition's
description of it. Islamic esotericism enters as *Ghāyat al-Ḥakīm* in its own Arabic frame, not
merely as "the source of Picatrix". Jewish mysticism enters as *Sefer Yetzirah*, *Zohar* and
*Sefer Raziel*, each with its own textual history — not as "Kabbalah" as a single item.

### 2.3 Textual complexity that the model must handle

Six of the twenty are not single authored books: *Clavicula Salomonis* (textual complex),
*Lemegeton* (compilation), *Corpus Hermeticum* (corpus), *Zohar* (corpus), *Sefer Raziel*
(compilation), *Aurora consurgens* (composite, and bound with other texts). They are in
deliberately: a data model that cannot say "this is a family of texts, not a book" will fail on
this corpus, and it is better to discover that with twenty records than with two thousand.

### 2.4 Availability of a verifiable object

A work with no identifiable manuscript or printing cannot be catalogued at object level. All
twenty have at least a named witness or a named printing. Where the digital object could not be
confirmed, the record says so — availability was a criterion for *inclusion*, not a requirement
for a *conclusion*.

### 2.5 Reception history worth separating from the text

*Lemegeton*, *Heptameron*, *Splendor Solis* and *Rosarium philosophorum* are all cases where the
modern reception has become more consequential than the historical text, and where the two are
routinely confused. Including them forces the catalogue to distinguish a 17th-century English
compilation from the medieval Latin tradition it borrows, and a 20th-century psychological
reading from a 16th-century printing.

### 2.6 Geographic and linguistic spread, within reason

Latin-dominated, as the surviving material is. But the list deliberately includes Greek (via
translation chains), Arabic, Hebrew and Aramaic material, and works transmitted through German,
French, Italian and English. A collection that is 100% Latin Christian would misrepresent even
the Latin tradition, which was never monolingual in practice.

## 3. What was explicitly not a criterion

- **Modern popularity.** Being well known on occult websites is not evidence of historical
  importance, and it is not a selection criterion. Where such a work is included, the reason is
  2.1 or 2.5, stated in its file.
- **Sensationalism.** No work is included for shock value, and no work is described in
  sensational terms. The *Malleus* is a legal-theological treatise and a record of persecution,
  not a curiosity.
- **Completeness of any tradition.** Twenty works cannot represent European learned magic, let
  alone four traditions. Phase I is a sample, and later phases must add the material this one
  leaves out: Byzantine theurgy, Syriac and Coptic material, the enormous Latin *ars notoria*
  manuscript corpus, Ottoman and Persian material, and the Chinese and Japanese traditions that
  the category list anticipates but Phase I does not reach.

## 4. Known biases in this list

Stated plainly, because a selection with unstated biases looks objective and is not:

1. **Digitisation bias.** Works with an accessible digital surrogate were easier to verify. Ten
   of twenty ended at `catalogue_only`; the ones that did not are disproportionately held by
   institutions with open portals (BSB, e-rara, Wellcome).
2. **Scholarly-language bias.** The secondary literature that made verification possible is
   largely in English, German and French. Works whose scholarship is mainly in Hebrew or Arabic
   are represented more thinly.
3. **Print bias among the alchemical works.** *Splendor Solis*, *Rosarium* and *Atalanta* are
   included partly because they were printed with images, which makes them visible and
   documentable. Manuscript-only alchemy is under-represented.
4. **The European frame.** "Eastern Esoteric Traditions" is a category with no Phase I work in
   it. That is a real gap, not an oversight, and it is recorded as an open question rather than
   papered over with a token entry.

## 5. What would justify a twenty-first work

All of the following, not any one:

- it exercises a category, language or text-type that Phase I leaves thin or empty;
- at least one witness or printing can be identified with an institution and a shelfmark;
- its inclusion is defensible in one paragraph without appealing to popularity;
- someone is prepared to maintain the record — a catalogue entry nobody updates becomes a
  liability within a year.

## 6. Phase II candidates, named but not catalogued

Listed so that the gap is visible and so that the next phase does not start from nothing. None of
these has been researched for Phase I; they are intentions, not records:

- Byzantine and Greek theurgical texts (e.g. the *Papyri Graecae Magicae* tradition);
- the *Ars notoria* manuscript corpus beyond one witness;
- Ottoman and Persian esoteric material;
- a Chinese or Japanese ritual text, to open the `eastern-esoteric` category properly;
- a Syriac or Coptic ritual manuscript, to test the script and language vocabulary;
- one work known only through a printed catalogue, to test how the model handles an object that
  cannot be seen at all.

---

*Selection is reviewed at each phase boundary. Changes to the Phase I list require the process in
`GOVERNANCE.md` §4.2 and a rationale recorded in `CHANGELOG.md`.*
