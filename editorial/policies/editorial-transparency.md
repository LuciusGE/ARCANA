# Editorial Transparency

What AI did, what a human did, and how a reader can tell.

---

## 1. The problem this file addresses

An AI-assisted scholarly text is not dishonest because a model helped. It is dishonest when the
reader cannot tell which parts a human is answerable for. This document makes that answerable part
explicit and machine-checkable.

## 2. What AI may do here

Drafting translations · extracting candidate terms · aligning segments · proposing variant candidates
· proposing entities and relations · drafting annotations · normalising bibliographic metadata ·
checking structural consistency.

## 3. What AI may not do

Decide a historical question · certify a reading · establish a text's genealogy · invent a citation ·
promote a conjecture to a fact · settle a disputed term · merge two historical persons · translate a
passage whose source is illegible · present modern occultist usage as period meaning.

## 4. What must be recorded

For every AI-touched artefact:

| Field | Example |
|---|---|
| `model_provider` | the platform or project supplying the model |
| `model_name` / `model_version` | exact strings, not "latest" |
| `processing_date` | ISO date |
| `task_type` | `translation_draft` / `term_extraction` / `alignment` / … |
| `source_text_version` | the transcription commit the draft was made from |
| `prompt_template_id` | a stable id pointing at the template actually used |
| `output_version` | which revision of the output this is |
| `human_editor` | who edited it, named |
| `review_status` | `pending` / `in_review` / `reviewed` |

## 5. Version history

For a translated segment, three states are kept distinguishable: the machine draft, the human
revision, and the reviewed text. Git carries the history; the segment record carries the pointers
(`ai_output_version`, `human_revision_date`, `review_status`). A record that cannot show its machine
draft has thrown away the evidence of what the model contributed.

## 6. Disclosure in Phase IV

| Date | Scope | Model | Human role |
|---|---|---|---|
| 2026-12-10 | Phase IV documentation, schemas, glossary seed entries, entity and relation records, and the pilot's four demonstration segments | DeepSeek-V4.1-Flash via an AI assistant runtime (as reported by the runtime) | Maintainer directed the work, supplied the source PDF, and is the only reviewer; every claim is either sourced or marked uncertain |

This table is append-only. Entries are never rewritten; a correction is a new row.

## 7. What the reader is entitled to assume

- Nothing in `editorial/` is presented as the work of a named scholar other than the maintainer.
- No artefact claims `scholarly_reviewed`, because no specialist has reviewed anything.
- Where a source is cited, it was either read or is marked as unread.
- Where a value is uncertain, the uncertainty is in a field, not in a hedge.

## 8. The test

> Could a reader, given only the repository, name the person answerable for each sentence?

For every artefact in this phase, the answer is either "the maintainer" or "the source, quoted". That
is the standard, and it is why the disclosure table above is short.
