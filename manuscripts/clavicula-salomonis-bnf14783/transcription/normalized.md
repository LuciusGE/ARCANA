# Normalised transcription — BnF, Français 14783

```
provenance: none
status: not-started
derived-from: transcription/diplomatic.md (which is also empty)
coverage: 0 pages of 142 (as reported)
reviewer: none
```

> **This file contains no text.** It defines what a normalised transcription of this
> manuscript would be, and how it would be derived. It is not a reading text.

---

## 1. What normalisation does — and does not do

A normalised transcription makes the diplomatic text usable for reading, searching and
translation. It is a **derived** document: every change it makes is reversible against
the diplomatic text, and it never replaces it.

| Operation | Allowed | Note |
|---|---|---|
| Expand abbreviations | Yes | Silently, once the expansion is established; the diplomatic file keeps the marked expansion |
| Regularise word division | Yes | `dont` / `d ont` → `dont`, with the original recoverable |
| Add modern punctuation and capitals | Yes, sparingly | Do not impose sentence structure the manuscript does not support |
| Correct scribal errors | **No** | Keep the error; annotate it. `[sic]` in diplomatic, a note in `../annotations/` |
| Modernise spelling | **No** | That is a different operation (`modernised text`), not performed by this project |
| Translate | **No** | Translation belongs in `../translations/` |
| Fill lacunae | **No** | Ever |
| Re-order or reorganise material | **No** | If the manuscript's order is disturbed, describe that; do not repair it |

The line between "normalise" and "rewrite" is the line between a tool and a forgery.
When in doubt, leave the manuscript's reading and annotate.

## 2. Rules for this manuscript specifically

To be settled **before** normalisation begins, because each changes the output:

1. **Language period.** The record codes the language as Middle French (`frm`). Whether
   normalisation targets Middle French conventions or a lightly modernised French must be
   decided explicitly, stated in the file header, and applied consistently.
2. **Abbreviation inventory.** Which abbreviation system the hand uses — and whether it
   is stable across the manuscript — has not been established. The inventory is built
   from the diplomatic transcription, not assumed from the period.
3. **Numbers and symbols.** Sigilla, names and numeral forms are frequently not words.
   Decide whether they are transcribed, described, or represented; do not silently drop
   them, since in a ritual manual they may be the operative content.
4. **Rubrics and marginalia.** Distinguished typographically in the normalised text, and
   never merged into the running text without marking.

## 3. Container format

```markdown
# Normalised transcription — BnF, Français 14783

<!--
provenance: derived-normalised
derived-from: transcription/diplomatic.md @ <commit or date>
normalisation-policy: <one sentence: what was regularised and what was not>
coverage: e.g. "pp. 1-12 of 142"
reviewer: <handle or 'none'>
verification: none | spot-checked | fully-collated
-->

### p. 1
<normalised text>

### p. 2
```

The `derived-from` field is mandatory. A normalised text that does not name the
diplomatic text it came from cannot be checked.

## 4. Status

Nothing has been normalised, because nothing has been transcribed. The order is fixed:
diplomatic first, normalised second, translation third. Skipping the first step is how a
project ends up with a fluent text that no one can verify against the manuscript.

See `../rights.md` for why derived text is not published at all yet: the rights position
on BnF surrogates is unresolved, and the question of derived text (question 1) has not
been answered by the institution.
