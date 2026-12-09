# Transcription Guidelines

Standard for producing text from manuscript images in ARCANA. Applies to every manuscript
record; per-manuscript deviations are recorded in that manuscript's
`transcription/README.md`.

---

## 1. Two products, kept apart

| Product | Question it answers | File |
|---|---|---|
| **Diplomatic transcription** | What is on the page? | `transcription/diplomatic.md` |
| **Normalised transcription** | What does the page say, in resolvable words? | `transcription/normalized.md` |

The diplomatic text is primary. The normalised text is derived, reversible against the
diplomatic text, and never replaces it. A single file cannot serve both purposes: the
compromises needed to make a text readable destroy exactly the evidence a philologist
needs, and the compromises needed to keep the evidence make the text unreadable.

## 2. What the diplomatic transcription preserves

1. **Spelling** as written, including internal inconsistency between pages and hands.
2. **Abbreviation** as written, with expansion marked — never inserted silently.
3. **Word division** as written: words run together stay run together; words broken across
   a line stay broken, with the break marked.
4. **Capitalisation** as written, including capitals in mid-sentence and lowercase at the
   start of sentences.
5. **Line breaks**, because they are evidence about the exemplar and the layout.
6. **Scribal interventions**: corrections, deletions, insertions, expunctions, marked as
   such.
7. **Page boundaries**, at every page.
8. **Rubrics, incipits, explicits, marginalia, catchwords**, distinguished from the main
   text.

Not preserved: letterform shapes (palaeography), ruling, mise-en-page beyond line breaks,
decoration as image. Those belong in the physical description and in `images/`.

## 3. Character-level conventions

### 3.1 Letterforms to resolve, not transcribe as glyphs

| Manuscript | Transcribe as | Note |
|---|---|---|
| Long s (ſ) | `s` | Not `f`; the confusion is common and consequential |
| `u` / `v` | as written | Do not normalise to modern usage in the diplomatic text |
| `i` / `j` | as written | Same |
| `c` with cedilla, `ç` | `ç` | |
| Tironian note `⁊` | `et` (or `and` in vernacular) with a note | Not `7`; the digit confusion is a frequent error |
| `ꝓ`, `ꝑ`, `ꝗ` | see §3.2 | |
| Ampersand `&` | `&` or `et`, consistently, stated in the file header | |
| Numerals | as written | Roman numerals as written; do not convert in the diplomatic text |

### 3.2 Abbreviations

The most common marks, with the caveat that **every hand uses them differently** and a
table is a starting point, not an authority:

| Mark | Common resolution | Caveat |
|---|---|---|
| Vowel with a stroke above (ā, ē, ī, ō, ū) | `an`/`en`, `am`/`em`, `in`, `on`, `un` — typically a nasal | Ambiguous between n and m; context decides, and the choice is noted |
| `p` with a stroke through the descender (ꝑ) | `per` or `par` | Frequently `per`; not always |
| `p` with a bar above (ꝓ) | `pro` | |
| `q` with a stroke through the descender (ꝗ) | `qui` | |
| `q` with a tilde (q̃) | `que` | Also `quam`, `quod` in some hands |
| `÷` | `est` | In vernacular French manuscripts; not universal |
| `n` + stroke, `n̅` | `non` / `nostre` | Context decides; note the resolution |
| Suspension with a final point or flourish | the full word | The resolution is an inference and is marked |

**Rule:** the diplomatic text shows `p[er]`, not `per`. The bracketed letters are supplied
by the transcriber and must be visible as supplied. Anything else silently converts
evidence into assertion.

**Rule:** when a resolution is genuinely ambiguous, transcribe the mark and annotate the
possibilities rather than choosing. `p[er/ar]` is acceptable and honest.

### 3.3 Uncertainty markers

Closed set, used consistently (identical to `AI_POLICY.md` §4):

| Marker | Meaning |
|---|---|
| `[unclear]` | Letters present but not resolvable |
| `[unclear: 3 words]` | Unresolved run of approximate length |
| `[illegible]` | Damage, stain, trim, erasure |
| `[lacuna]` | Physical loss of support |
| `[supplied]` | Editorial addition, justified in a note |
| `[conspectus]` | Reading from a parallel witness, named in a note |
| `⟨…⟩` | Scribal correction or insertion |
| `{…}` | Scribal deletion |
| `[sic]` | Error reproduced and flagged |

`[unclear]` is a legitimate scholarly result. Its absence from a difficult page is
suspicious: it usually means the transcriber guessed.

## 4. Folio and page alignment

Every transcription is addressable by page. Two conventions, one per file, declared in the
header:

**Folio numbering (preferred for manuscripts):**

```markdown
### fol. 12v
```

**Page numbering (when the institution numbers pages):**

```markdown
### p. 37
```

Rules:

- one heading per page, in order, with no pages skipped inside the covered range;
- recto/verso as `r`/`v`; never `a`/`b` unless the institution uses them, in which case
  say so;
- if the institution's numbering differs from the manuscript's own foliation, record both:
  `### fol. 12v (institution: p. 24)`;
- line numbers are added only where an apparatus refers to them, and then consistently.

A page reference that cannot be reproduced on the object is not a reference.

## 5. Coverage and provenance

Every transcription file begins with a header. **Coverage is mandatory**: a file covering
12 of 142 pages is a legitimate contribution, and a file that does not say so is
misleading.

```markdown
<!--
provenance: human-transcribed | machine-draft | machine-draft-human-corrected
model: <name, version>        (required if machine output is involved)
generated: YYYY-MM-DD
corrected-by: <handle or 'none'>
corrected-on: YYYY-MM-DD
coverage: "pp. 1-12 of 142"   (required)
verification: none | spot-checked | fully-collated
numbering: page | folio
-->
```

These fields map onto `ai_assistance.stages[]` in `metadata.json`. The two must agree.

## 6. TEI-XML mapping

Markdown is the interim format because it produces reviewable diffs. TEI P5 is the target.
The Markdown conventions are chosen to convert mechanically:

| Markdown | TEI P5 |
|---|---|
| `### fol. 12v` | `<pb n="12v"/>` |
| line break | `<lb/>` |
| `p[er]` | `<orig>p</orig><ex>er</ex>` (or `<abbr>`/`<expan>`) |
| `[unclear]` | `<unclear>…</unclear>` |
| `[supplied]` | `<supplied>…</supplied>` |
| `⟨…⟩` | `<add>…</add>` / `<corr>…</corr>` |
| `{…}` | `<del>…</del>` |
| `[sic]` | `<sic>…</sic>` |
| `[conspectus]` | `<rdg>` in `<app>`, with `<wit>` |
| rubric | `<hi rend="rubric">` |

The TEI header must carry the manuscript's `msIdentifier` (repository, shelfmark, ARK) and
an `editorialDecl` pointing at this document. A `<text>` element containing text that is
not the manuscript's is a defect, whatever its markup.

## 7. The rule that matters most

**Never write what you cannot see.**

Every other rule here is a convention that can be revised. This one cannot. A transcription
containing one silently invented word is not 99% accurate; it is unreliable, because the
reader has no way to identify the invented word. A page marked `[unclear]` in six places is
more useful than a fluent page that reads well and is wrong in six places.

## 8. Before starting work on a new manuscript

- [ ] Rights position permits publishing derived text (`rights.md`).
- [ ] Images are adequate for transcription (`documentation/workflow.md` ④).
- [ ] Numbering system established (§4).
- [ ] Hands and script described, at least provisionally.
- [ ] Abbreviation inventory begun from the manuscript itself, not from a period handbook.
- [ ] Sample of five pages transcribed by hand before any HTR is attempted.
- [ ] A second reader identified.
