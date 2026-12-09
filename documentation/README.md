# documentation/

The project's own methodology, written down so that it can be checked, criticised and
handed over.

These documents are not tutorials for the field. They are the **operating standards
ARCANA holds itself to**, and where a standard is not yet met, they say so.

| Document | Covers |
|---|---|
| [`workflow.md`](workflow.md) | The full pipeline, from identifying an object to a preserved release, with the gate at each stage |
| [`transcription-guidelines.md`](transcription-guidelines.md) | Diplomatic and normalised transcription: conventions, markers, folio alignment, TEI mapping |
| [`translation-guidelines.md`](translation-guidelines.md) | Translation method, terminology discipline, review requirements |
| [`metadata-guidelines.md`](metadata-guidelines.md) | Field-by-field decisions: which value when, what to record as unknown, how to date, how to attribute |
| [`citation-guidelines.md`](citation-guidelines.md) | How to cite the object, the record, and a specific version of a text |
| [`quality-control.md`](quality-control.md) | The two-reader rule, error measurement, review checklists, what "verified" actually means |

## How these documents relate to the policies

The policies at the repository root decide **whether** something may be published
(`RIGHTS_POLICY.md`, `AI_POLICY.md`, `DATA_POLICY.md`). These documents decide **how** the
work is done when it is permitted.

Where the two touch:

- rights → `RIGHTS_POLICY.md` decides, `workflow.md` shows where the decision blocks the
  pipeline;
- machine output → `AI_POLICY.md` decides, `transcription-guidelines.md` shows how it is
  marked in the text;
- data shape → `DATA_POLICY.md` decides, `metadata-guidelines.md` explains how to choose
  between two defensible values.

If a document here contradicts a policy, the policy wins and the document is corrected.

## The standards ARCANA builds on

Adopted deliberately, and used where they fit rather than for their own sake:

| Standard | Role | Status in ARCANA |
|---|---|---|
| **IIIF** (Presentation 3, Image API) | Access to images by reference; no mirroring of institutional image services | Planned, referenced by URL; **no manifest has been ingested yet** |
| **TEI P5** | Scholarly text encoding, `<pb>`/`<lb>` milestones, apparatus | Planned; Markdown conventions designed to convert mechanically |
| **JSON Schema 2020-12** | Metadata validation | **Implemented** (`catalog/schema/`) |
| **Markdown** | Reading, diffing, review | **Implemented** as the interim text format |
| **ISO 639 / ISO 15924** | Language and script coding | **Implemented** (`catalog/languages.json`) |
| **ARK** | Persistent identification | **Implemented** where the institution assigns one |
| **Dublin Core / MARC** | Interoperability with library data | Referenced conceptually; no mapping published yet |

## Tools under consideration

Not deployed. Listed with the reason each is or is not yet appropriate, so that the choice
is a decision rather than an accident:

| Tool | Use | Assessment |
|---|---|---|
| **Transkribus** | HTR for historical hands | Strong for French and Latin hands; images leave the local machine, which is a rights question for institutions that restrict processing |
| **eScriptorium** | Open-source HTR/segmentation platform | Preferred where images must stay local; heavier to operate |
| **Kraken** | OCR/HTR engine | Needs a project-trained model to be useful here; good for reproducible pipelines |
| **Tesseract** | Printed-text OCR | Suitable for early printed books and modern typeset pages; **not** for manuscript hands |
| **IIIF viewers** | Display by reference | Preferred over local image hosting |

The sequencing is deliberate: **transcribe by hand first**, establish a reference standard,
then evaluate machine assistance against it. Deploying HTR before anyone has transcribed a
page means having no standard by which to judge the output.

## Contributing to these documents

Corrections and clarifications are welcome and are among the most useful contributions a
new reader can make — the person who has just tried to follow a guideline is the person
who knows where it fails. Changes to a standard require a pull request with a rationale;
changes to the prohibitions require maintainer approval (`GOVERNANCE.md` §4.2).
