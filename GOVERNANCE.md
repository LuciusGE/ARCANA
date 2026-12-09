# GOVERNANCE

**ARCANA — The Open Digital Library of Esoteric Manuscripts**

Version 1.0 · adopted 2026-12-09

---

## 1. Starting position, stated honestly

ARCANA is currently a **single-maintainer project in initial development**. It has
one maintainer, no funding, no institutional affiliation, no advisory board and no
named team of reviewers. No person or institution is listed in this document as a
member of the project, because inventing a convincing-looking committee would be
both dishonest and useless: governance documents are worth reading only when they
describe who actually decides.

What this document therefore specifies is:

1. how decisions are made **now**, with one maintainer and an open issue tracker;
2. what roles must exist as the project grows, and what each role may decide;
3. the concrete thresholds at which the governance model changes.

## 2. Principles

- **Transparency.** Decisions are made in issues and pull requests, not in private
  messages. If a decision was made privately, its reasoning is written down
  afterwards.
- **Reversibility.** Prefer decisions that can be undone. A metadata field can be
  corrected; a bulk upload of restricted images cannot be un-published.
- **Evidence over seniority.** A sourced correction from a first-time contributor
  outweighs an unsourced assertion from the maintainer.
- **Rights first.** No governance process can override `RIGHTS_POLICY.md`. A
  maintainer who wants to publish something the rights record does not permit must
  first change the rights record, in public, with evidence.
- **No implied endorsement.** Nothing in this project may be described as endorsed
  by a library, museum, university or funding body until a written agreement exists
  and is recorded here.

## 3. Roles

### 3.1 Maintainer

**Current holder:** `@LuciusGE` (repository owner).

Responsibilities:

- final review and merge authority on all pull requests;
- releases, versioning, `CHANGELOG.md`;
- protecting the rights framework: blocking any merge that fails a rights check;
- schema and policy changes, with public reasoning;
- responding to rights complaints and coordinating restrictions (see
  `RIGHTS_POLICY.md` §10);
- keeping this document true as the project changes.

Powers: merge, close, revert, restrict material, appoint additional reviewers.

Limits: cannot grant rights ARCANA does not hold; cannot declare a partnership that
does not exist; cannot merge a change that fails CI by disabling the check without a
public explanation.

### 3.2 Rights Reviewer

**Current holder:** vacant. Until appointed, the maintainer performs this role and
records that fact in each `rights.md`.

Responsibilities:

- read and record institutional terms of use, reproduction policies and API terms;
- complete the seven-layer determination for each manuscript;
- maintain the evidence trail (URLs, dates, archived copies of terms pages);
- flag records whose rights position has expired or changed;
- refuse publication where the evidence is insufficient.

Powers: may block any publication of material on rights grounds, independently of
the maintainer. A rights block can be lifted only by the same reviewer, or by the
maintainer with written evidence added to `rights.md`.

### 3.3 Editorial Reviewer (transcription / translation)

**Current holder:** vacant. Until appointed, the maintainer recruits a competent
second reader per contribution and credits them in the file header.

Responsibilities:

- compare a transcription against the facsimile, line by line, for the portion
  reviewed;
- assess a translation for accuracy and terminological consistency;
- record the review level achieved (`spot-checked` / `fully-collated`) honestly.

Powers: may downgrade a claim of verification. Their recorded level of review is
what the project publishes — the contributor cannot overrule it.

### 3.4 Contributor

Anyone who opens an issue or pull request. Rights: to have contributions reviewed
within a reasonable time; to be credited as chosen; to disagree publicly with a
decision and have that disagreement recorded; to withdraw a contribution before
merge.

Responsibilities: to follow `CONTRIBUTING.md`; to source claims; to disclose machine
assistance; to respect `RIGHTS_POLICY.md`; not to submit material they have no right
to submit.

### 3.5 Translator

A contributor with a specific, checkable competence: a named target language. A
translator's name appears on the translation they produced and on nothing else.

## 4. How decisions are made

### 4.1 Ordinary decisions — lazy consensus

For routine changes (a metadata field, a documentation fix, a new record that passes
CI and rights review): the maintainer merges when CI passes and no objection has been
raised. Silence is consent for routine work only.

### 4.2 Substantive decisions — explicit approval

The following require an explicit maintainer decision recorded in the issue, with
reasoning:

- changes to `RIGHTS_POLICY.md`, `AI_POLICY.md`, `DATA_POLICY.md`, this document;
- changes to any JSON Schema (they break downstream users);
- adding a controlled-vocabulary value;
- adopting a new tool or dependency in `tools/`;
- changes to the licence layer map in `LICENSES/README.md`;
- removing or withdrawing a record;
- appointing a Rights Reviewer or Editorial Reviewer.

### 4.3 Changes that need a public proposal first

Open an issue titled `RFC: …` and leave it open at least 14 days before merging:

- restructuring the repository layout;
- changing identifier conventions (ids are immutable; a convention change affects
  every future record);
- introducing a work-level entity model;
- any automated acquisition or crawling component;
- any hosting or storage decision that creates a dependency on a commercial service.

### 4.4 Disagreement and deadlock

With one maintainer there is no deadlock, only dissent — which must be recorded. A
contributor who disagrees with a decision may ask that their objection be appended
to the relevant issue or file. Objections are never deleted.

If a Rights Reviewer and the maintainer disagree, the **more restrictive** position
applies until the question is resolved with evidence. Restriction is cheap;
republishing someone else's material wrongly is not.

## 5. Conflicts of interest

A person must disclose, in the relevant issue, any of the following before taking
part in a decision:

- employment by, or a contract with, a holding institution whose material is at
  issue;
- a commercial interest in a transcription platform, publisher or dataset;
- authorship of a modern edition or translation that the decision concerns;
- a personal relationship with another party in the dispute.

Disclosure is recorded; the person may still participate, but their interest is
visible to readers of the record.

## 6. Scaling the governance

The model changes at defined thresholds. These are commitments, not aspirations.

| Threshold | Change |
|---|---|
| **3+ regular contributors** over 6 months | Appoint a second maintainer with merge rights; two approvals required for schema and policy changes |
| **First Rights Reviewer appointed** | Rights blocks become independent of the maintainer; `rights.md` records a reviewer who is not the maintainer |
| **10+ manuscript records** | Add a lightweight editorial board for category assignment, to avoid one person's classification habits becoming the scheme |
| **Participation in two or more language communities** | Add language liaisons with authority over translation review in their language |
| **Any institutional partnership** | Record the agreement's terms publicly, including what the institution does and does not endorse |
| **Any funding** | Publish the source, amount and any conditions; funding never purchases editorial control over a rights determination |
| **Adoption by, or transfer to, a foundation or consortium** | Requires a public RFC, 30-day comment period, and a written succession plan for the data (not just the repository) |

If the project becomes inactive: the maintainer must, before abandoning it, publish a
statement in `README.md` naming the state of the data, the last verified record, and
whether the repository is archived read-only. An abandoned digital humanities project
that silently rots is worse than one that announces its end.

## 7. Amending this document

Amendments require a pull request with an explicit rationale, a 14-day comment
period for anything in §3–§6, and a `CHANGELOG.md` entry. Amendments are never made
retroactively to justify a decision already taken.

## 8. What this document does not do

- It does not create legal obligations for anyone.
- It does not grant rights over third-party material.
- It does not describe people who have not agreed to participate.
- It does not promise response times that an unfunded project cannot keep. The
  targets in `SECURITY.md` and `RIGHTS_POLICY.md` are intentions, stated as such.

---

*Governance questions: open a `general-proposal` issue.*
