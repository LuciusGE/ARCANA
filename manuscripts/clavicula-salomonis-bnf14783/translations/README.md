# Translations — BnF, Français 14783

**Status: no translation exists in any language.** `translation_status: not-started`.

| Language | Folder | Status | Translator | Reviewer |
|---|---|---|---|---|
| Chinese (zh) | [`zh/`](zh/README.md) | not-started | — | — |
| English (en) | [`en/`](en/README.md) | not-started | — | — |

These folders are prepared, not populated. Each contains its own guidance on
terminology and on what a translation of this text has to get right.

## Why translate from a transcription and not from the images

A translation must have a stated source. Translating directly from the images produces a
text whose readings cannot be checked line by line against anything, and whose errors
cannot be located. ARCANA translates from the diplomatic transcription, and states which
version of it:

```markdown
<!--
source-text: transcription/diplomatic.md @ <commit>
source-language: frm (Middle French)
target-language: zh
translator: <handle>
reviewer: <handle, competent in target language>
machine-draft: yes | no
machine-model: <name, version> | n/a
verification: none | spot-checked | fully-collated
coverage: e.g. "pp. 1-12 of 142"
-->
```

A translation without this header is not citable and will not be merged.

## Rules

1. **Translate from the diplomatic text**, and name it. Where the diplomatic reading is
   uncertain (`[unclear]`), the translation shows the uncertainty rather than resolving
   it by choosing a meaning.
2. **Do not import modern occult vocabulary.** The English of modern grimoire publishing,
   and the Chinese of contemporary 神秘学 publishing, both carry meanings the fifteenth
   century did not have. Translate the period's terms, then explain them.
3. **Keep key terms visible.** Where a term is contested or untranslatable — *clavicula*,
   *sigillum*, *consecratio*, *experimentum* — give the original in brackets on first use.
4. **Do not smooth.** A repetitious, formulaic, syntactically odd original is evidence
   about how the text was used. Fluency is not the goal; intelligibility is.
5. **Reviewer required.** A translation is published only after a reviewer competent in
   the target language has checked it against the source text. The reviewer is named.
6. **Machine translation is a draft, never a translation.** If a model produced the first
   pass, the header says so, and a human edits and owns the result. See `AI_POLICY.md`.
7. **Licensing.** ARCANA's own translations are published under CC BY 4.0, by the
   translator's agreement, once the rights position in `../rights.md` allows publication
   at all. A translator cannot grant rights over the underlying text, and ARCANA does not
   claim them.

## Why two languages, and only two, for now

Chinese and English are the project's working languages: English because the repository
and the scholarship are largely in it, Chinese because the project's intended audience
includes Chinese-reading students and researchers who currently reach this corpus only
through secondary summaries.

Other languages are welcome — French above all, since the source is French. A French
translation would be a different and arguably more useful object than either of these,
and the folder structure allows it: `translations/<lang>/`.

## What would be published first

A short, clearly bounded extract — one coherent passage, fully transcribed, translated
and reviewed — is worth more than a rough translation of the whole. Coverage is stated
per file. `translation_status` advances only when text exists.
