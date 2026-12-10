# EDITORIAL_POLICY

The spine of Phase IV. Every other document in `editorial/` elaborates one of these rules; where one
contradicts this page, this page wins and the other is corrected.

---

## 1. Four commitments

**1.1 Provenance.** Every statement that a reader could mistake for a fact must carry a source a
second person can check, or be marked as the editor's own reasoned judgement.

**1.2 Uncertainty is content.** A text without uncertainty markers on a difficult passage is not a
clean text; it is an unexamined one. Markers are retained through translation and annotation.

**1.3 No fabrication, of any kind.** Not a word of a manuscript, not a citation, not a scholar's
name, not a shelfmark, not a page number, not a date, not a "variant" that no witness actually reads.

**1.4 Honest status.** Every artefact declares its own state in a machine-checkable field. A draft
that says `draft` is useful; a draft that looks finished is a liability.

## 2. The prohibition that matters most

> **No translation is made from an image. A translation is made from a transcription.**

Translating by eye from a page photograph produces a text that cannot be checked, cannot be
corrected, and cannot be distinguished from an invention. The brief calls this out; it is also the
reason this phase has no manuscript translation. The base text does not exist yet.

Corollary: a translation must name the transcription version it used, by commit or date. A
translation that cannot name its base is not a translation of anything in particular.

## 3. Status vocabularies (closed sets)

| Artefact | Values |
|---|---|
| Translation readiness | `A` `B` `C` `D` `E` (`policies/translation-policy.md` §2) |
| Translation quality | `draft` `editorially_reviewed` `scholarly_reviewed` |
| Segment uncertainty | `certain_translation` `probable_translation` `ambiguous_translation` `editorial_interpretation` `untranslated` `illegible_source` |
| Annotation certainty | `verified` `strongly_supported` `probable` `conjectural` `unknown` `disputed` |
| Term certainty | the same six |
| Collation state | `not_investigated` … `critical_edition_published` (eight values) |
| Review status | `pending` `in_review` `reviewed` |

`scholarly_reviewed` may be used only when a person with the relevant language or palaeographic
competence has actually read the work, and is named. If only the project maintainer has reviewed it,
the value is `editorially_reviewed` and the record says "single reviewer".

## 4. The four-way distinction

Wherever a claim about meaning is made, ARCANA distinguishes:

1. **what the text says** — the manuscript's own assertion, quoted or cited;
2. **what historical readers understood** — attested reception, with sources;
3. **what modern scholarship argues** — cited, with disagreement shown, not resolved;
4. **what ARCANA classifies** — the project's working label, marked as such.

Collapsing these is the commonest failure in writing about this corpus: a sixteenth-century ritual
instruction becomes "a practice", a modern interpretation becomes "the historical meaning", and a
project's taxonomy becomes "what the tradition believed".

## 5. Evidence grades

Every bibliography entry carries one of: `primary_source`, `official_catalogue`,
`scholarly_publication`, `academic_database`, `specialist_reference`, `secondary_website`,
`unverified_source`.

Only the first five may support a factual claim in an annotation or a glossary definition. A
`secondary_website` may support a *pointer* ("this text is discussed at …") and nothing more.

## 6. What may never be published

1. A translation whose base text is a machine draft.
2. A variant reading attributed to a witness that was never transcribed.
3. An annotation asserting a historical fact without a source.
4. A glossary definition assembled from modern occultist usage and presented as period meaning.
5. A person record merging a legendary figure with a historical one.
6. A knowledge-graph relation with no evidence field.
7. Any text whose rights row is `unknown` for the publication act (`../rights/`).

## 7. AI boundaries

AI may draft, extract, align, suggest and normalise. It may not decide, certify, or fill a gap in the
evidence. Every AI-touched artefact records: model, version, date, task type, prompt template id,
source text version, and the human who edited it (`editorial-transparency.md`).

The rule of thumb: **if the output would be different had no human read it, a human has not read it.**

## 8. The empty-row rule

A table may contain a row for every work — the brief asks for twenty — but a row may not contain a
value that nothing supports. Where a value is unknown, the cell says `—` or `null` and the reason
lives in the record.

This is why `translation_languages` is empty for all twenty works rather than filled with `zh-Hans`:
the language was *intended*, and an intention is not a translation.

## 9. Enforcement

`editorial/scripts/` validates: segment and entity id uniqueness, source id resolution, schema
conformance, language tags, entity existence on both ends of every relation, the no-machine-draft-asbase rule, and the publication/rights consistency check. `.github/workflows/validate-editorial.yml`
runs them.

None of these checks can make a translation *good*. They can make a fabricated one *fail*, which is
the only part automation is entitled to do.
