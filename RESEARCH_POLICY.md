# RESEARCH POLICY

How ARCANA studies and reports on the literature it catalogues.

---

## 1. The distinction that governs everything

| Object | Question |
|---|---|
| **Work** | What text is this? |
| **Witness** | Which surviving copy of it? |
| **Manuscript** | Which physical object, in which library? |
| **Edition** | Which printing or scholarly constitution? |
| **Digital object** | Which scan, made by whom, under what terms? |
| **Transcription** | Which reading of which page? |
| **Translation** | Which rendering of which reading? |
| **Study** | Which scholar's argument about any of the above? |

Collapsing any two of these produces a false statement. A catalogue record is not a digitisation; a
scan is not a transcription; a transcription is not an edition; an edition is not the work.

## 2. Dating

A composition date is a claim about a text; a manuscript's date is a claim about an object. They are
recorded in separate fields with separate evidence. "The earliest witness is 15th-century" never
becomes "the work dates from the 15th century" without an argument.

## 3. Authorship

Four distinct statuses, never merged: `established`, `attributed`, `pseudepigraphic`, `anonymous`
(plus `disputed`). A legendary attribution is recorded as what the text claims about itself. It is
never entered as `authored_by` — the knowledge graph validator enforces this.

## 4. Evidence weights

| Claim type | Acceptable support |
|---|---|
| Consensus | Two independent scholarly works, cited |
| Majority view | Stated as such, with the dissenting position shown |
| Disputed | Both positions, with sources, and no adjudication by ARCANA |
| Project inference | Marked `editorial_assessment`, with its reasoning |

**Two websites repeating one another is one source, not two.** This is the most common way a
bibliography manufactures a consensus that does not exist.

## 5. Literature review standard

Each dossier's scholarship section must state: what is established, what is argued, what is unknown,
and what was **not found** in this review. "No verified study located" is a finding and is written
as such — never replaced with a plausible-looking citation.

## 6. Neutrality

- The text's claims are reported as claims.
- Period beliefs are reported as what historical people held, with sources.
- Modern explanations are attributed to their authors.
- ARCANA's own classifications are labelled as the project's.
- Distinct traditions are not merged into a single "esoteric system", and similarities are not
  presented as identities.

## 7. Language

Records are bilingual where it matters (Chinese + English labels). Chinese prose is the project's
working language for exposition; quotations from sources remain in their original language with a
translation marked as the project's.

## 8. Refresh

Core works: reviewed every six months (`next_review_date` in each record). Digital resource links:
spot-checked every three to six months. A research record older than its review date is flagged in
`reports/`, not silently trusted.

## 9. Boundaries on AI

AI may search, extract, structure, draft and propose. It may not certify a date, decide an
attribution, declare a consensus, or invent a reference. Every AI-assisted draft is labelled with
model, date and human editor (`editorial/policies/editorial-transparency.md`).
