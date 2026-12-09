# terminology/

Glossaries and term identification for the corpus, and the record of decisions taken about
how terms are rendered in transcription and translation.

This folder is the first that will fill, because **a glossary is needed before the first
translation can be reviewed** (`documentation/translation-guidelines.md` §3.2).

## Why terminology gets its own folder

The vocabulary of this corpus is unstable in a specific way: the same Latin term can mean
different operations in different texts; vernacular scribes invent calques; names of
spirits and seals are spelled differently in every witness; and modern secondary literature
has layered its own vocabulary on top.

Three consequences:

1. **A translation without a glossary drifts.** The same word is rendered three ways across
   twenty pages, and in a ritual manual that is not a style problem — it is an ambiguity
   about what to do.
2. **A term cannot be translated once and for all.** *Consecratio* in a fifteenth-century
   French manual is not *consecratio* in a twelfth-century theological treatise.
3. **Modern equivalents are usually wrong.** "Energy", "sigil", "entity", "spell" carry
   meanings that did not exist in the period (`documentation/translation-guidelines.md` §3.1).

## Structure

```
terminology/
├── README.md
├── glossary-la.md          Latin terms across the corpus
├── glossary-frm.md         Middle French terms
├── glossary-ar.md          Arabic terms (with transliteration conventions)
├── glossary-he.md          Hebrew terms
└── notes/                  term-by-term discussions where a decision needed argument
```

Glossaries are created when there is something to put in them. Empty glossary files with
column headers are worse than absent ones, because they suggest work that has not happened.

## Glossary format

```markdown
| Term | Language | Attested in | Proposed rendering (zh / en) | Basis | Status |
|---|---|---|---|---|---|
| *clavicula* | la | <ms id>, <folio> | 钥匙 / key | diminutive of *clavis*; used of the text as an instrument | provisional |
```

Required columns: the term, its language, where it is attested (a real manuscript and
folio, or a cited edition), the proposed rendering, the basis for the choice, and a status
(`provisional` / `agreed` / `contested` / `rejected`).

**"Attested in" must be real.** A glossary entry citing a manuscript and folio that do not
contain the term is a fabricated citation with extra steps.

## Conventions

- **Transliteration:** state the system once, in the glossary header, and follow it. Arabic
  and Hebrew terms need a stated scheme (e.g. a named academic transliteration), not ad-hoc
  spelling.
- **Original spellings are preserved** in transcriptions; glossaries record the standard
  form and its variants.
- **Do not normalise names.** A spirit name spelled three ways in three witnesses is three
  data points, not three errors.
- **Contested renderings stay contested.** Record the alternatives and the argument; do not
  resolve by fiat to keep the glossary tidy.

## Current state

No glossaries yet. The pilot manuscript requires them before any translation can begin, and
they must be built from its own pages rather than from a period handbook — which requires
the transcription that does not yet exist.
