# Editorial Quality Control

Automated checks can make a fabricated translation fail. They cannot make a good one. This document
separates the two and says who does what.

---

## 1. Division of labour

| Layer | Does | Cannot do |
|---|---|---|
| Automation (`../scripts/`, CI) | Structural consistency: ids resolve, segments map to pages, sources exist, statuses are legal, no machine draft is presented as reviewed | Judge whether a rendering is right |
| Human editorial review | Compare every segment to the source; check terminology; check that ambiguity survived | Certify scholarship it does not have |
| Scholarly review | Language and palaeographic competence; historical argument | — |

## 2. Automated checks, and what each defends against

| Check | Defends against |
|---|---|
| Segment id uniqueness and format | Two translations of one passage drifting apart |
| Segment → page id resolution | A translation that cannot be located in the object |
| Every source segment translated or marked | Silent omission of difficult passages |
| Duplicate original text detection | A paragraph translated twice and counted twice |
| `machine_draft` base detection | A published translation resting on unverified text |
| Glossary term id resolution | A term invented at the point of use |
| Language tag validity (BCP 47) | `zh-CN` vs `zh-Hans` chaos; two preferred labels in one language |
| Entity existence on both relation ends | Graph edges pointing at nothing |
| Every relation has an evidence field | Relations asserted by vibes |
| Bibliography id resolution | Citations to entries that do not exist |
| Publication status vs rights row | Publishing while `unknown` |
| Round-trip: `translation.md` ↔ `translation-segments.json` | The prose and the data telling different stories |

## 3. Editorial review, per artefact

**Translation.** Compare each segment to the source text. Check: nothing added, nothing deleted,
repetition preserved, ambiguity preserved, technical terms consistent with the glossary or divergence
recorded, proper names in original form, no modern vocabulary substituted for period vocabulary.

**Annotation.** Every historical claim carries a source. Inference is marked. Disputed questions show
both positions. No claim about "what medieval people believed" without a citation.

**Glossary.** The definition matches the cited source; the label is not a coinage presented as
established; variants are listed rather than merged; certainty reflects the evidence, not the
enthusiasm.

**Collation.** Every variant is checked against both images; machine alignment is treated as a
hypothesis; no variant is recorded for a witness without a transcription.

## 4. Statuses and who may set them

| Status | Who may set it | Condition |
|---|---|---|
| `draft` | Anyone | Work exists, no review |
| `editorially_reviewed` | The editor, after a full pass | Every segment compared; discrepancies fixed or recorded |
| `scholarly_reviewed` | A named specialist | Actual reading by someone with the competence; if the maintainer is the only reader, it stays `editorially_reviewed` |

CI will not promote anything. It only refuses illegal states.

## 5. Sampling

For a translation longer than ten segments, editorial review covers **100% of segments** — a sample is
not sufficient because the failures are not randomly distributed: they cluster in the difficult
passages, which are exactly the ones a sampler would skip.

For annotations, 100% of `historical_claims` are checked for a source; a 20% sample is acceptable for
`linguistic` notes of the same category.

## 6. What "quality" does not mean here

- It does not mean fluency. A fluent translation with three resolved ambiguities has failed.
- It does not mean completeness. Three verified pages beat thirty drafted ones.
- It does not mean passing CI. CI checks consistency; a consistent fabrication passes every structural
  test ever written.

## 7. Current state (2026-12-10)

| Artefact | Count | Reviewed |
|---|---|---|
| Translated segments | 4 (demonstration, catalogue description) | `draft` — single reader |
| Annotations | 4 | `draft` |
| Glossary terms | 24 | `pending` |
| Variants | 0 | — |
| CER/WER reports | 0 | — |

The honest summary: **nothing in Phase IV has passed a second reader, because there is no second
reader.** The records say so individually rather than aggregating into a misleading "reviewed"
percentage.
