# Annotation Policy

Notes with sources. Eight categories, one certainty scale, and a structural requirement that every
note can be found again.

---

## 1. What an annotation is

A comment attached to a specific place, making a claim a reader can check. Not a paraphrase (that is
a translation), not a correction (that is the transcription or the collation), not an essay (that is
`research/`).

## 2. Eight categories

| Category | Covers | Legitimate claim |
|---|---|---|
| `linguistic` | historical spelling, etymology, abbreviation, grammar, obsolete sense | "The form *fiançailles* here carries the legal sense of a binding pledge, not the modern betrothal sense" |
| `historical` | dating, milieu, religious and social setting, transmission | "The watermark group places the paper in the 1470s" |
| `personality` | authors, attributed figures, scribes, translators, scholars | "The attribution to Solomon is a claim made by the text, not a colophon statement" |
| `place` | production place, printing city, holding institution, mentioned places | "BnF, département des Manuscrits, Français 14783" |
| `esoteric_term` | ritual, alchemical, astrological, kabbalistic, angelological vocabulary | see `terminology-policy.md` |
| `symbol` | sigilla, circles, diagrams, astrological signs, their relation to the text | "The figure occupies the lower half of p. 37r and is not referred to in the adjacent text" |
| `textual` | variants, difficult readings, lacunae, later additions, hand changes | "The superscript correction is in a second ink" |
| `cross_reference` | relations to other manuscripts, texts, traditions | "The sequence resembles the *Clavicula* tradition's operation order, without being identical" |

A note may carry a secondary category. It may not carry none.

## 3. Structure

```json
{
  "annotation_id": "ANN-000001",
  "work_id": "ARCANA-001",
  "object_id": "bnf-fr14783-pdf",
  "page_id": "p0002",
  "segment_id": "bnf-fr14783-pdf-p0002-s01",
  "category": "historical",
  "language": "zh-Hans",
  "title": "…",
  "content": "…",
  "source_references": ["BIB-000003"],
  "historical_claims": ["…"],
  "certainty": "strongly_supported",
  "author": "…",
  "review_status": "draft",
  "created_at": "2026-12-10",
  "updated_at": "2026-12-10"
}
```

`page_id` and `segment_id` must both resolve. A note that cannot be located is a note that cannot be
checked, and `validate_annotations.py` rejects it.

## 4. Certainty

| Value | Use |
|---|---|
| `verified` | Checked against a primary source or the object itself |
| `strongly_supported` | Multiple consistent secondary sources, or an explicit primary statement |
| `probable` | One good source, or a strong inference from the object |
| `conjectural` | Reasoned inference with no direct evidence — must say what it is reasoning from |
| `unknown` | The question is real and the evidence absent |
| `disputed` | Scholarship disagrees — **both positions must be stated with sources** |

`verified` on a historical claim requires the claim to be about something inspectable. "This
manuscript was copied in France" cannot be `verified` from a catalogue description; it is at best
`strongly_supported`.

## 5. The four-way discipline

Every interpretive note separates: what the text says / what period readers understood / what modern
scholarship argues / what ARCANA classifies (`../EDITORIAL_POLICY.md` §4). A note that says "in
medieval magic, X meant Y" without a citation is doing all four at once and is not acceptable.

## 6. Symbols and diagrams

The rule for this corpus. A sigillum is:

1. retained as an image region, with its page and position recorded;
2. described in words, factually, without naming its "meaning";
3. linked to any adjacent text that instructs its use;
4. given historical interpretation **only** with a cited source;
5. left `conjectural` or `unknown` where the scholarship is silent.

**A figure is never encoded as a string of characters**, and its "name" is never taken from a modern
website. Where the manuscript itself names it, that name is quoted and the note says so.

## 7. Review

- Every note has an `author` and a `review_status`.
- `review_status: reviewed` requires a second person or an explicit "single reviewer" note.
- Notes citing a source whose `citation_status` is `unverified` may not themselves be `reviewed`.

## 8. Current state

Annotations exist only for the pilot's four demonstration segments (BnF catalogue description). No
manuscript page carries a note, because no manuscript page carries a text.
