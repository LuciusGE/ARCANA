# Translation Guidelines

Standard for translations published in ARCANA. Applies to every target language; the
per-language folder's `README.md` adds language-specific requirements.

---

## 1. What a translation is for here

A translation in ARCANA exists so that a reader who cannot read the original can
**study the text**, not so that the text can be enjoyed smoothly.

That purpose sets the priorities:

| Priority | Consequence |
|---|---|
| Accuracy of technical and ritual content | Terminological consistency outranks elegance |
| Visible uncertainty | Unclear readings stay unclear in translation |
| Recoverability | A reader can find the original word behind any translated term |
| Historical register | The period's vocabulary, not the modern movement's |

Fluency is a means to intelligibility, not a value in itself. A translation that reads
beautifully because it resolved three ambiguities and smoothed two repetitions has failed.

## 2. Source text

- Translate from the **diplomatic transcription**, named by commit or date in the header.
- Translating from the normalised text is permitted **only** where the normalisation policy
  is stated and the diplomatic text remains available for checking. Say which you used.
- Translating from a modern edition is **not** a translation of this manuscript. If an
  edition's text is used, the record needs an `edition` record, the debt must be declared,
  and the translation is of the edition, not of the object.

## 3. Register and vocabulary

### 3.1 Do not import modern occult vocabulary

This is the defining hazard of this corpus. English-language grimoire publishing since the
nineteenth century, and Chinese-language 神秘学 publishing more recently, have developed
vocabularies that are **not** period vocabularies:

| Modern term | Why it is wrong | Use instead |
|---|---|---|
| "sigil" (as a modern magical technology) | A twentieth-century concept retrojected | "seal", "figure", "character" as the source term warrants |
| "charging", "empowerment" | Modern practice vocabulary | "consecration" where *consecratio* |
| "energy" | Post-Enlightenment physical metaphor | "virtue", "power", "property" per *virtus* |
| "entity", "being" | Modern metaphysical classification | "spirit" per *spiritus* |
| "spell" (generic) | Flattens distinct genres | "conjuration", "prayer", "operation", per the source |
| 现代中文"法术""能量""灵体等级" | 同上，属当代神秘学语汇 | 按原文术语直译并加注 |

If a term has no period equivalent, keep the original with a gloss. A bracketed original is
honest; a fluent modern equivalent is a mistranslation with good manners.

### 3.2 Terminology consistency

1. Build a **glossary per manuscript**, in `translations/<lang>/`, before translating more
   than a few pages.
2. One source term → one target term, across the whole translation. Inconsistency in a
   ritual manual is not stylistic variety; it is a change of instruction.
3. Where the source itself varies, the translation varies in the same places, and a note
   says so.
4. Record contested renderings with the alternatives considered. The glossary is a
   scholarly object, not a style sheet.

### 3.3 Names

Divine names, spirit names and technical terms transliterated in the original are
**preserved in their original spelling**, with a transliteration and, where relevant, a
note on the form. Do not re-spell them into a modern system, and do not translate them.

### 3.4 Numbers, times, measures

- Keep the period's system, with a modern equivalent in a note if it aids the reader.
- Do not silently convert hours, days or measures: the choice of time is often the
  operative content, and converting it can change what the instruction means.

## 4. Uncertainty in translation

- `[unclear]`, `[illegible]`, `[lacuna]` appear in the translation in the target language,
  in the same places.
- Do not resolve an ambiguity by choosing the reading that produces a better sentence.
  Translate the ambiguity: give the literal reading and a note.
- Where a construction is untranslatable, translate literally and gloss. A literal
  translation with a note is scholarship; a paraphrase that reads well is a different text.

## 5. Machine assistance

Permitted as a **draft**, under `AI_POLICY.md`:

1. a model may produce a first pass;
2. a human edits it, and owns the result;
3. the header records `machine-draft: yes`, the model and its version;
4. a machine draft is never merged as a translation, only as a labelled draft;
5. the reviewer checks the final text against the source, not against the machine draft.

For a text of this kind, machine translation is a way of getting a rough map of a page
quickly. It is not a way of producing a translation, and any project that treats it as one
will publish confident nonsense about ritual procedure.

## 6. Review

- A reviewer **competent in the target language and able to read the source** is required.
- The reviewer checks a stated proportion of the text and says which proportion.
- The reviewer is named in the header and in `metadata.json` → `contributors`.
- The translator cannot be the sole reviewer of their own translation.

## 7. Required header

```markdown
<!--
source-text: transcription/diplomatic.md @ <commit>
source-language: frm
target-language: zh
translator: <handle>
reviewer: <handle>
machine-draft: yes | no
machine-model: <name, version> | n/a
verification: none | spot-checked | fully-collated
coverage: "pp. 1-12 of 142"
glossary: translations/zh/glossary.md @ <commit>
-->
```

A file without this header is not citable and is not merged.

## 8. Licensing

- ARCANA's own translations are published under **CC BY 4.0**, by the translator's
  agreement.
- A translator grants rights only in their own translation, never in the underlying text.
- If the source text's rights position does not permit publication, the translation cannot
  be published either, regardless of the translator's willingness.
- A translation of a modern edition's text inherits that edition's restrictions and is not
  published.

## 9. Checklist before submitting a translation

- [ ] Translated from a named, versioned source text.
- [ ] Glossary present and applied consistently.
- [ ] No modern occult vocabulary imported.
- [ ] Uncertainty markers preserved in the same places.
- [ ] Names and technical terms kept in original spelling.
- [ ] Coverage stated.
- [ ] Header complete.
- [ ] Reviewer named and has checked the text.
- [ ] Rights position permits publication of the translation.
