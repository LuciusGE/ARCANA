# SOURCE POLICY

Phase V depends on networked information, so the discipline of sourcing becomes the project's main
defence. This policy governs every claim that enters `catalog/`, `digital-resources/`,
`scholarship/` or `entities/`.

---

## 1. Source grades

| Grade | Definition | Examples in this repository |
|---|---|---|
| **A** Primary institutional source | The holding institution's own catalogue record, digital object page, or published terms | BnF reuse statement; BSB object page |
| **B** Authoritative scholarly source | Peer-reviewed publication, academic press, university research project | Pingree's edition (as a target) |
| **C** Established bibliographic source | National bibliography, union catalogue, maintained scholarly database | WorldCat, CERL, OpenAlex |
| **D** Secondary reference source | Specialist encyclopaedia, museum page, subject portal | Bibliotheca Philosophica Virtualis |
| **E** General web source | Blogs, forums, commercial pages | — |
| **F** Unverified | Anything not yet checked | — |

## 2. What each grade may support

| Claim | Minimum grade |
|---|---|
| Composition date | A or B |
| Authorship / attribution | A or B |
| Shelfmark, extent | A |
| Witness relation, stemma | B |
| Historical person's identity and dates | B (A for institutional records) |
| Transmission history | B |
| Scholarly consensus | **two independent B sources**, not two websites repeating one another |
| Availability of a download | A (the object page itself) |
| Rights and redistribution | A only |

D and E support **leads**. A lead is a pointer for future verification, never a citation of fact.

## 3. Fact and interpretation, kept apart

Every substantive statement is recorded under one of:

```
verified_fact        — established from grade A/B, cited
scholarly_interpretation — a scholar's reading, attributed to them
traditional_attribution  — what the text or the community claims, framed as a claim
editorial_assessment     — ARCANA's working judgement, marked as the project's
unresolved_question      — the evidence does not settle it
```

A statement whose status is unclear is not published; it goes into `open_questions`.

## 4. Every web source gets a record

`sources/` records: id, title, organisation, URL, access date, page date (if any), grade,
related work ids, the claims it supports, and verification status. **A bare URL is not a source
record**, because URLs rot and unnamed pages cannot be reassessed.

## 5. Access is not permission

Four separate facts, recorded separately for every digital object:

1. can it be viewed? 2. can the file be downloaded? 3. may it be **redistributed**? 4. may it be used
commercially?

A free download satisfies 1–2 and neither 3 nor 4. This is why `digital-resources/` carries
`access_type` and `download_status` as distinct fields, and why the rights verdict lives in
`rights/register/`, not here.

## 6. Aggregators

Internet Archive, HathiTrust, Europeana, Google Books and DPLA are **pointers**. Their copies carry
their own terms; their existence proves upload, not permission. An object's rights position is taken
from the holding institution alone.

## 7. Staleness

Every record carries `last_checked`. A link not checked within six months is displayed as
`stale_check_required` rather than silently reasserted as working. A dead link is recorded as
`broken_link` — never deleted, never marked valid.

## 8. Prohibited

Fabricating a catalogue record, a DOI, a shelfmark, a scholar, a consensus, or a download link;
treating a search snippet as a read source; citing a work not consulted without marking
`to_obtain` / `cited_from_secondary`; describing a paywalled edition as open access; copying a
modern edition or translation into the repository.
