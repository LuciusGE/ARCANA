# Rights Review Guide

How to conduct a rights review in ARCANA, in the order the work actually goes.

Written so that a reviewer who has never done this can produce a review another reviewer can
check. Everything here is methodology; the fields are in `RIGHTS_REVIEW_TEMPLATE.md`, the
acts that must be decided individually are in `RIGHTS_DECISION_MATRIX.md`.

---

## 0. Before you start

Three things determine whether a review is possible at all:

1. **A specific digital object.** "The 1563 Weyer" is a work. The object is a particular
   scan, in a particular repository, with a particular identifier. Reviews attach to objects.
2. **The institution's own terms page.** Not a Wikipedia summary of them, not a blog post,
   not an aggregator's boilerplate.
3. **The object's own rights statement**, if it has one — a RightsStatements URI, a CC
   licence, or a sentence saying who to ask.

If any of the three is missing, the review is still worth doing: it becomes a review of *why
it cannot be completed*, which is a useful artefact. Write it down and open the question.

## 1. Identify the object, not the work

| Question | Why it matters |
|---|---|
| Which manifestation is this? Manuscript, incunabulum, later printing, modern reprint, microfilm, digital facsimile? | Rights differ at every step; a 1563 printing and a 1960 reprint of it are different objects |
| Which copy of it? | A specific shelfmark, not "a copy in Munich" |
| Who made the surrogate? | The institution, a partner, a commercial vendor, a Google Books scan, a private photographer |
| Which identifier resolves to it? | ARK, DOI, URN, IIIF manifest, catalogue record number — record the one that actually resolves |

A work with twelve witnesses has twelve objects. A work with one witness may still have
three objects: the 1563 printing, a 1960 facsimile of it, and a 2019 scan of the facsimile.

## 2. Decide the underlying work's status first, but do not stop there

The work's status answers a narrow question: does copyright subsist in the *text*?

- Composition date and first publication date, from a source that states its evidence.
- Author's death date, if the work has an author — and whether that author is established,
  attributed, or legendary. An attribution to Solomon has no bearing on any term of
  protection.
- Whether the object is a translation (protected in its own right), a critical edition
  (protected editorial matter), or a reproduction of a text (neither).
- Whether the work was published at all: **unpublished manuscripts follow different rules in
  several jurisdictions**, and "medieval therefore public domain" is an assumption, not a
  finding. Record `unknown` where the publication history is unclear.

Most of this corpus will be `public_domain_confirmed` for the text. That is the easy part and
it decides almost nothing about what ARCANA may publish.

## 3. Then decide the digital object — this is where reviews are won and lost

Read the institution's terms, then the object's statement. Keep them separate:

| Layer | Source | Typical content |
|---|---|---|
| Object rights statement | The item page (`rightsstatements.org` URI, "Public Domain Mark 1.0", "CC BY 4.0") | What the institution asserts about copyright in the file |
| Institution terms of use | The site's terms / reproduction policy page | What users may and may not do, under contract |
| Partnership or donor conditions | Sometimes a third page | Additional restrictions the institution itself must respect |

The third layer is the one that surprises people. A digitised object in a national library's
portal may belong to a partner institution, a donor, or a publisher, and carry conditions the
portal's own terms do not describe.

**Record all three, with URLs and access dates.** Where they conflict, the more restrictive
governs ARCANA's behaviour, and the conflict is recorded rather than resolved.

## 4. Answer the acts one by one

The matrix in `RIGHTS_DECISION_MATRIX.md` lists seventeen acts, from "view online" to "use as
training data". Each gets its own value. In practice the answers cluster:

- **Viewing and linking** are almost always `allowed`, because linking is not reproduction.
- **Downloading** is often `allowed` but frequently `allowed_with_conditions` (personal
  research only, no redistribution).
- **Redistribution** is the act that fails most often, and the one ARCANA cares about most.
- **AI processing** splits into two very different acts: *inference* (running a model over
  the file) and *training* (putting the file into a model's weights). A permission for the
  first is not a permission for the second, and terms that permit research use frequently
  prohibit the second.
- **Commercial reuse** is usually the most restricted, and ARCANA's own licensing (CC BY 4.0
  for its own output) sits awkwardly against a `CC BY-NC` source. Record the conflict; do not
  paper over it.

## 5. Evidence standards

For each non-`unknown` value, the row needs evidence that a second person could check:

```text
evidence_urls: [
  "https://www.digitale-sammlungen.de/en/details/bsb00137282 (item page; PD Mark 1.0 shown; read 2026-12-09)",
  "https://www.digitale-sammlungen.de/en/download-options (download and attribution conditions; read 2026-12-09)"
]
```

Rules:

- **Quote the sentence, not the gist.** In `reviews/`, quote the operative sentence from the
  terms verbatim. A paraphrase loses exactly the qualification that matters.
- **Date every reading.** Terms pages change without notice; the date is what makes the
  evidence historical rather than decorative.
- **Say when a page could not be read.** An HTTP 403, a Cloudflare challenge, a JavaScript
  wall is a finding. Record it and set `unknown`; do not substitute what the page probably
  says.
- **Never infer permission from silence.** The absence of a prohibition is the single most
  common source of wrong conclusions in digital humanities projects. Write
  `Unknown — clarification required`.

## 6. Handicapped reviews

Real reviews are frequently blocked. Handle it explicitly:

| Situation | What to record |
|---|---|
| Site unreachable (403, timeout, geoblocking) | `unknown` for everything that page would have settled; note the HTTP status and date; conclusion `HOLD_FOR_PERMISSION` |
| Terms exist but do not mention AI | `unknown` for `ai_inference_permission` and `ai_training_permission`, with the note that the terms are silent, not permissive |
| Object page shows a licence, terms page contradicts it | Record both, take the restrictive reading, flag `needs_institutional_clarification` |
| Only a third-party scan exists (Internet Archive, Google Books, an enthusiast's site) | `unknown` at best; the third party is not the rights holder and its upload is not evidence of permission |
| Institution requires written authorisation | `HOLD_FOR_PERMISSION`; draft the request in `reviews/` so it can actually be sent |

## 7. Conclusions

One code per object (`rights/README.md`). The temptation is to choose the most useful code;
choose the **defensible** one. `METADATA_AND_LINK_ONLY` is a complete, publishable outcome and
is the correct conclusion for most of this corpus, including the pilot manuscript.

## 8. Review artefact

Every completed review produces:

1. a row in `register/rights-register.json` (and the CSV mirror);
2. a narrative file in `reviews/` if the case involved a judgement, a quotation, or an open
   question worth more than a note field;
3. a `rights.md` in the manuscript folder **if and only if** the object is registered as a
   manuscript in `manuscripts/` — the register covers objects that are not (yet) manuscript
   records.

## 9. Re-review triggers

A review is a snapshot, not a property. Re-review when:

- the institution publishes new terms (check annually);
- the object is re-digitised, moved to a new platform, or its identifier changes;
- ARCANA's own use changes — e.g. moving from local processing to publishing text;
- 180 days have passed with a value of `unknown` (`RIGHTS_POLICY.md` §3 expiry rule);
- a rights holder or institution contacts the project.

## 10. What this guide does not do

It does not make a reviewer a lawyer, and it does not produce a legal opinion. Where a
question genuinely requires legal judgement — the term applicable to an unpublished
anonymous work, the interaction of a database right with a text-and-data-mining exception —
the reviewer records `Legal review required` and moves on. A project of this size cannot
resolve those questions, and pretending otherwise would be the least honest thing in the
repository.
