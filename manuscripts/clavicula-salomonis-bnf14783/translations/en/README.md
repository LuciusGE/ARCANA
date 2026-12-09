# English translation — BnF, Français 14783

**Status: no translation exists.** This file sets out the terminology policy and the
constraints. It contains no translated text.

## 1. The specific hazard in English

English is the language in which this corpus has been most thoroughly — and most
unreliably — translated. A nineteenth-century translation (Mathers, 1889) shaped the
vocabulary of every subsequent English rendering, and that vocabulary is not neutral:

- it **selects** one recension and presents it as "the" text;
- it **harmonises** variant readings into a single readable narrative;
- it **imports** Victorian occult terminology (*the Art*, *the Operations*, *the
  Spirits*) that the manuscripts do not uniformly use;
- it **completes** passages the manuscripts leave unclear.

An ARCANA translation must not inherit that vocabulary by default. Where an English term
is unavoidable, it is chosen because the Latin or Middle French term means that, not
because Mathers used it.

## 2. Rules

1. **Translate from the diplomatic transcription**, named by commit in the header.
2. **Do not use Mathers-derived terminology** without checking it against the source
   term. Where a term is contested, give the original in brackets on first use.
3. **Do not harmonise.** If the manuscript is inconsistent, the translation is
   inconsistent in the same places, and a note explains why.
4. **Do not complete unclear passages.** `[unclear]` stays `[unclear]`.
5. **Do not modernise ritual content** into contemporary pagan, Wiccan or chaos-magick
   vocabulary. That vocabulary belongs to different movements with different histories.
6. **A reviewer is required**, named in the header, competent in Middle French or Latin
   as well as English.

## 3. Terminology (provisional — to be revised as transcription proceeds)

| Source term | Provisional English | Note |
|---|---|---|
| *clavicula* | key / little key | The diminutive matters: it is a small key, a handle for opening something, not a master key. Decide once and apply consistently in the title. |
| *sigillum* | seal | Not "sigil" in the modern magical sense; the object is a seal impressed or drawn. |
| *character* | character / figure | Often a drawn mark rather than a letter; context decides. |
| *consecratio* | consecration | Ecclesiastical register; not "charging" or "empowerment". |
| *oratio* | prayer | Distinguish from *conjuratio*. |
| *conjuratio* | conjuration | Retains the sense of binding by oath; "summoning" alone loses it. |
| *experimentum* | experiment / operation | In this period, a procedure carried out, not a controlled trial. |
| *spiritus* | spirit | Avoid "entity", "being" — modern metaphysical imports. |
| *virtus* | virtue / power | The operative property of a thing, not modern "energy". |
| *nomen* | name | Preserve the original spelling of divine and spirit names. |

**Prohibited:** vocabulary taken from modern grimoire publishing, role-playing games,
or popular occultism, where no period equivalent exists. Keep the original and gloss it.

## 4. Required file header

```markdown
<!--
source-text: transcription/diplomatic.md @ <commit>
source-language: frm (Middle French)
target-language: en
translator: <handle>
reviewer: <handle>
machine-draft: yes | no
machine-model: <name, version> | n/a
verification: none | spot-checked | fully-collated
coverage: e.g. "pp. 1-12 of 142"
-->
```

## 5. Naming

```
translations/en/<manuscript-id>-en.md
translations/en/<manuscript-id>-en-pp001-012.md
```

## 6. Status

- Nothing translated. `translation_status: not-started`, `translation_languages: []`.
- Nothing can be translated yet: there is no transcription to translate from, and the
  rights position on derived text is unresolved (`../../rights.md`, question 1).

If you are an English-speaking reader looking for a translation of this manuscript:
ARCANA does not have one, and neither, so far as this project knows, does anyone else.
That absence is itself a reason the manuscript is worth working on.
