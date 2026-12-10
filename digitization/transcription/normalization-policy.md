# Normalization Policy

Layer 3: what may be regularised, how, and how the result stays answerable to layer 2.

---

## 1. Purpose

A normalised text is for reading, searching and translating. It is **derived**: every change it makes
is a change a reader can see and reverse against the diplomatic text.

It is not a modern edition. It does not correct the author, complete the scribe, or smooth the
syntax.

## 2. Permitted operations

| Operation | Permitted | Recording |
|---|---|---|
| Expand abbreviations | Yes | Expansion list per manuscript, stated in the header |
| Regularise word division | Yes | Original division recoverable via layer 2 |
| Add word spacing | Yes | As above |
| Supply modern punctuation | Yes, sparingly | Never restructure a sentence the manuscript does not punctuate |
| Regularise capitalisation | Yes, in a declared mode | Mode named in the header |
| Resolve `u`/`v`, `i`/`j` | Yes, in a declared mode | Mode named in the header; diplomatic text unchanged |
| Modernise spelling | **No** | That is a different artefact, and ARCANA does not produce it |
| Correct scribal errors | **No** | Keep the error, annotate it |
| Fill lacunae | **No** | Ever |
| Reorder material | **No** | If the order is disturbed, describe that; do not repair it |
| Translate | **No** | `translations/` |

## 3. Reversibility

Reversibility is the constraint that keeps this layer honest. It is satisfied in one of two ways:

- **Mechanically**, where the transformation is invertible and a script can prove it (spacing,
  declared case folding);
- **By record**, where it is not (abbreviation expansion): the expansion list, the rule set and the
  diplomatic text together allow a reader to reconstruct the original reading.

A normalised text whose normalisation cannot be reversed in either way is a new text, not a layer.

## 4. The header

```markdown
<!--
layer: normalized
derived-from: transcription/diplomatic.md @ <commit sha>
normalisation-policy: v1.0 (this file)
modes: expand_all_abbreviations=yes; case=lowercase_initial_only; uv=as_written; punctuation=editorial_minimal
abbreviation-list: <path or inline table>
pages: p0001-p0012
reviewer: <handle or 'none'>
-->
```

`derived-from` names a **commit**, not a filename. A normalised text built from an older version of
the diplomatic file is a real and common situation, and it must be visible rather than rediscovered
later.

## 5. Publication order

The diplomatic text is the primary object and is published first. A normalised text is published
only alongside it, never instead of it, and with the derivation stated.

This is not pedantry. A normalised text is easier to read, so it gets quoted; if the diplomatic text
is not published next to it, the quotation is of an interpretation presented as the manuscript.

## 6. TEI representation

Where TEI is produced, the two layers are expressed with `<choice>` rather than by duplicating the
document:

```xml
<choice>
  <abbr>p</abbr>
  <expan>per</expan>
</choice>
```

Structural regularisation uses `<orig>`/`<reg>`:

```xml
<choice><orig>dont</orig><reg>d ont</reg></choice>
```

`validate_tei.py` flags an `<expan>` with no `<abbr>` in the same document, because that pattern
usually means expansions replaced the original spelling rather than accompanying it.

## 7. Current state

No normalised text exists. Nothing has been transcribed, so there is nothing to normalise, and a
normalised text without a diplomatic parent would be a text with no source — which is precisely the
artefact this policy exists to prevent.
