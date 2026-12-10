# ARCANA

### The Esoteric Manuscripts & Scholarship Research Atlas
### 神秘学历史文献与学术研究知识库

*Formerly described as "The Open Digital Library of Esoteric Manuscripts" / 原称「开放神秘学数字典籍计划」——that framing was superseded on 2026-12-10 and is kept only as history.*

> **2026-12-10 · Phase V 战略转型。** 项目重心已从「自行数字化与翻译」转为「系统发现、核实与关联
> 全球已有的数字化资源与学术研究」。四个阶段的全部成果保留，并被重新定位为本图集所索引的资源。
> 转型依据见 [`reports/strategic-transformation-audit.md`](reports/strategic-transformation-audit.md)，
> 定位见 [`PROJECT_CHARTER.md`](PROJECT_CHARTER.md)，规则见
> [`SOURCE_POLICY.md`](SOURCE_POLICY.md) 与 [`RESEARCH_POLICY.md`](RESEARCH_POLICY.md)。
>
> **范围限定（2026-12-10）：** 本项目**不作大规模数字化与转录**；`digitization/` 降为"仅供已授权对象的处理工具"。
>
> **现状摘要：** 20 部作品有完整档案与开放问题；13 个数字对象登记；205 页已索引；**0 份转录、0 部译著**；
> 18 条出版目标**全部尚未阅读**。空白处均写着原因，不用推测填补。

**Project stage:** Initial Development · **Version:** 0.2.0-dev · **Status:** framework, a rights review system, one pilot manuscript record, and a 20-work Phase I catalogue — no transcription or translation completed

---

> ### On what this project is, and is not
>
> ARCANA is a **historical and philological digital humanities project**. It
> collects, catalogues, transcribes and studies historical literature of esoteric
> traditions — ritual magic, alchemy, Hermeticism, Kabbalah, historical astrology —
> as **objects of historical research**.
>
> **The inclusion of a text about magic, alchemy or the supernatural in ARCANA does
> not mean that the project, its contributors, or its host institutions endorse the
> truth of any supernatural, medical, astrological or magical claim contained in it.**
> These are documents of past human belief and practice. They are studied in the
> same spirit in which a historian studies a herbal, a legal code or a bestiary: as
> evidence of how people thought, wrote, copied, argued and imagined.
>
> ARCANA is not a supplier of ritual instruction, a publisher of occult opinion, or
> an advocate for any tradition it studies.

---

## 1. Mission

> *To preserve, transcribe, translate, and make accessible the historical literature
> of esoteric traditions through open digital humanities.*

Concretely, ARCANA aims to:

1. build a **structured, citable catalogue** of historical manuscripts and early
   printed books in these traditions, anchored to holding institutions and
   persistent identifiers;
2. produce **transcriptions and translations** that state their own reliability,
   with every stage of machine assistance disclosed;
3. make the **method** as visible as the result — the workflow, the guidelines, the
   validation, and the uncertainty;
4. keep everything it produces **reusable, versioned and portable**, so that the
   project's output outlives the project's tooling.

ARCANA is explicitly *not* an ebook download site. A collection of PDFs is a
convenience; a catalogue with provenance, rights records, textual apparatus and
reviewable data is infrastructure.

## 2. Background and research value

The literature ARCANA studies is scattered, poorly catalogued and unevenly
digitised. A single ritual text may survive in a dozen manuscripts across five
countries, each copy divergent, each catalogued to a different standard, some
digitised to high archival quality and others known only from a nineteenth-century
printed description. Scholars in the field routinely work from a handful of
surrogates and infer the rest.

Three problems follow, and each is a problem of *information architecture* as much
as of philology:

- **Distribution.** Relevant material sits in national libraries, cathedral
  chapters, university collections and private holdings, described in incompatible
  catalogues and in several languages.
- **Attribution noise.** These texts are habitually attributed to legendary authors
  — Solomon, Hermes, Aristotle, King Alfonso. Catalogue traditions sometimes record
  the legendary attribution as if it were authorship, and generations of secondary
  literature has repeated the confusion. Distinguishing attributed from established
  authorship is a prerequisite for any serious study.
- **Reuse barriers.** Digitisation has made images *visible* without making them
  *reusable*. A scholar who can see a page but may not reproduce it, transcribe it
  with machine assistance, or include it in a corpus remains blocked, often without
  knowing which of the many possible restrictions actually applies.

ARCANA addresses these by treating metadata, rights and text as equally first-class,
and by preferring a small, honest, verifiable record over a large, unverifiable one.

## 3. Core research areas

| Area | Scope notes |
|---|---|
| Solomonic and ceremonial magic | The *Clavicula Salomonis* complex and its numerous recensions, derivations and translations; ritual instructions, seals, names, timing rules |
| Grimoires and ritual magic | Latin, vernacular and mixed-language handbooks of practice, from the late medieval period through the early modern print tradition |
| Alchemy | Theoretical and practical alchemy; Arabic–Latin transmission; emblematic and allegorical traditions; laboratory and medical contexts |
| Hermeticism | The *Corpus Hermeticum* and its transmission, Latin translations, commentaries, and the wider Hermetic current |
| Jewish mysticism and Kabbalah | Including Christian appropriations of Kabbalah, with the distinction between the two made explicit rather than blurred |
| Astrology and divination | Historical astrology as a technical discipline; lots, geomancy, chiromancy, sortes; the boundary between astronomy and astrology in period terms |
| European folk magic and witchcraft history | Charm and remedy books, trial records, and the historiography of witchcraft — studied as social history |
| Angelology and demonology | Hierarchies, conjurations, spirit catalogues, and their theological framing |
| Ancient religious traditions | Only where directly relevant to later transmission: late antique magic, Greco-Egyptian papyri, theurgic and ritual texts |
| Islamic esotericism | *Rūḥāniyyāt*, *sīmiyāʾ*, *al-ǧafr*, Sufi cosmological and talismanic traditions, in their own terms and not as "sources" of European magic |
| Eastern esoteric traditions | Traditions of South, East and Central Asia studied within their own textual and doctrinal contexts; no assimilation to Western categories |
| Historical occult philosophy | Renaissance and early modern philosophy of nature, *prisca theologia*, correspondences, and the epistemological debates around them |
| Other related historical texts | Material that bears on the above without belonging to one category — medical, natural-philosophical, theological, legal |

**Non-negotiable methodological point:** ARCANA does not merge distinct cultural
traditions into a single "magic system". Arabic *sīmiyāʾ*, Jewish practical Kabbalah,
Greek theurgy, Latin ceremonial magic and Chinese and Japanese esoteric traditions
are catalogued with their own vocabularies, in their own historical contexts, and
with the boundaries between them described rather than dissolved. Comparative study
belongs in `research/comparative-studies/` and is labelled as comparison.

## 4. Collection scope

**Included**

- manuscripts and early printed books, roughly 12th–18th century, in the traditions
  listed above;
- fragments, rolls, and single quires where they transmit relevant text;
- later copies and translations of relevant texts, as witnesses rather than as
  "the original";
- modern scholarly apparatus *about* these objects, catalogued as secondary
  literature and never merged with the primary record.

**Excluded**

- modern occultist, New Age or reconstructed material presented as historical;
- invented or forged "grimoires" without an established provenance, unless
  catalogued explicitly as modern or as a forgery study;
- fictional literature, game material, and modern ritual practice;
- anything whose rights status cannot be established (see `RIGHTS_POLICY.md`);
- bulk downloads of restricted institutional material.

## 5. Digitisation and editorial workflow

The full pipeline, with quality gates, is specified in `documentation/workflow.md`.
In outline:

```
  ①  Identify object  ──► holding institution, shelfmark, persistent ID
          │
  ②  Rights review    ──► seven-layer determination (RIGHTS_POLICY §2)
          │                 └─ unresolved ⇒ metadata-only record, stop here
  ③  Image acquisition ─► IIIF manifest / institutional API / on-site photography
          │
  ④  Image QC         ──► resolution, completeness, legibility, colour target
          │
  ⑤  Segmentation      ──► page order, folio numbering reconciliation
          │
  ⑥  OCR / HTR        ──► machine draft, provenance recorded (AI_POLICY §2)
          │
  ⑦  Diplomatic       ──► faithful transcription: spelling, abbreviation, layout
       transcription
          │
  ⑧  Normalised text  ──► expansions, word division, punctuation, lemmatisation
          │
  ⑨  Translation      ──► per target language, with a named reviewer
          │
  ⑩  Human collation  ──► every line against the image; error log kept
          │
  ⑪  Annotation       ──► folio-keyed notes; conjectures marked as conjectures
          │
  ⑫  Publication      ──► Markdown + JSON now; TEI-XML and IIIF by reference next
          │
  ⑬  Preservation     ──► versioned release, checksums, migration notes
```

Every gate is a stopping point. A record may sit at gate ③ for years; that is a
correct state, not a failure.

## 6. How AI is used

ARCANA uses machine learning for OCR and handwritten text recognition, image
pre-processing, draft translation, term and name extraction, classification
suggestion and witness comparison. It does not use it to decide what a manuscript
says.

The rules, stated fully in `AI_POLICY.md`, in brief:

- machine output is a **draft**, never an edition;
- models never invent text for illegible passages — illegibility is recorded;
- every machine-assisted file declares its model, version, date, purpose and level
  of human verification;
- a human compares the text to the image before anything is called a transcription;
- no fabricated references, shelfmarks, dates or authors, ever.

## 7. Classification

Thirteen top-level categories, defined bilingually in `catalog/categories.json`, each
with an id, English and Chinese names, a description and an explicit scope (what it
covers, what it does not). A manuscript may belong to **several** categories; the scheme is
descriptive, not a set of exclusive boxes.

| ID | English | 中文 |
|---|---|---|
| `solomonic-ceremonial` | Solomonic Magic & Ceremonial Magic | 所罗门魔法与仪式魔法 |
| `grimoires-ritual` | Grimoires & Ritual Magic | 魔法书与仪式魔法 |
| `alchemy` | Alchemy | 炼金术 |
| `hermeticism` | Hermeticism | 赫尔墨斯主义 |
| `jewish-mysticism-kabbalah` | Jewish Mysticism & Kabbalah | 犹太神秘主义与卡巴拉 |
| `astrology-divination` | Astrology & Divination | 占星术与占卜 |
| `folk-magic-witchcraft` | European Folk Magic & Witchcraft History | 欧洲民间魔法与巫术史 |
| `angelology-demonology` | Angelology & Demonology | 天使学与恶魔学 |
| `ancient-religions` | Ancient Religious Traditions | 古代宗教传统 |
| `islamic-esotericism` | Islamic Esotericism | 伊斯兰神秘学 |
| `eastern-esoteric` | Eastern Esoteric Traditions | 东方神秘传统 |
| `occult-philosophy` | Historical Occult Philosophy | 历史神秘哲学 |
| `other-related` | Other Related Historical Texts | 其他相关历史文献 |

## 8. Rights and licensing

ARCANA publishes **only** what it may publish, and says plainly what it may not.

- Every manuscript has a seven-layer rights record in `manuscripts/<id>/rights.md`:
  original work, digital surrogate, modern edition, modern translation, database,
  images, AI output.
- There is **no repository-wide licence**. Code is MIT; ARCANA's own documentation,
  transcriptions, translations and research are CC BY 4.0; original descriptive
  metadata is CC0 1.0; facsimiles keep their holding institution's terms.
- Free access is not redistribution rights. A public-domain work does not make its
  scans public domain. A modern critical edition is not public domain because the
  medieval text it edits is.
- Where rights are unresolved, ARCANA publishes a metadata-only record: catalogue
  facts, identifiers, and a **link** to the institution's own viewer.
- Takedown requests are honoured first and discussed afterwards.

Full detail: `RIGHTS_POLICY.md` and `LICENSES/README.md`.

## 9. Repository structure

```text
ARCANA/
├── README.md                  this file
├── CONTRIBUTING.md            how to contribute, and what gets rejected
├── CODE_OF_CONDUCT.md         expected conduct
├── GOVERNANCE.md              roles, decisions, how the project scales
├── CHANGELOG.md               versioned history, honestly scoped
├── RIGHTS_POLICY.md           seven-layer rights framework
├── AI_POLICY.md               permitted and prohibited machine assistance
├── DATA_POLICY.md             data model, identifiers, vocabularies, versioning
├── SECURITY.md                vulnerability and private-contact channels
├── CITATION.cff               machine-readable citation metadata
├── LICENSES/                  verbatim MIT, CC BY 4.0, CC0 1.0 + layer map
├── catalog/                   catalogue index, controlled vocabularies, JSON Schema
│   ├── catalog.json           index of manuscript records
│   ├── categories.json        13 bilingual categories
│   ├── languages.json         language and script codes
│   ├── schema/               manuscript / edition / rights / core-20 schemas
│   ├── core-20/              Phase I: 20 work-level records + per-work files
│   └── editions/             object-level index (printings, witnesses, digital objects)
├── rights/                    rights review system and register (one row per object)
├── manuscripts/               one folder per physical object
├── digitization/              Phase III: acquisition, manifests, transcription, QC
├── editorial/                 Phase IV: translation, annotation, terminology, collation, graph
├── catalog/works/              Phase V: 20 research dossiers (one folder per work)
├── digital-resources/         repository directory, digitized objects, access status
├── scholarship/               publications, literature reviews, historiography
├── entities/                  persons, places, institutions, concepts, traditions
├── sources/                   source records with access dates and grades
├── schemas/                   work / resource / publication / institution / source schemas
├── reports/                   Phase V transformation reports (generated)
│   └── clavicula-salomonis-bnf14783/   ← pilot record
├── research/                  contextual studies, terminology, bibliography, comparison
├── documentation/             the project's own methodology, in full
├── tools/                     OCR/HTR/metadata/conversion helpers
├── .github/                   issue forms, pull request template, CI validation
└── releases/                  release notes and data packages
```

## 10. Finding and using material

If you are looking for a specific manuscript:

1. read `catalog/catalog.json` — one entry per record, with id, institution,
   shelfmark, categories, rights status and text status;
2. open `manuscripts/<id>/README.md` for the human-readable summary;
3. read `manuscripts/<id>/metadata.json` for the structured record, and check its
   `verification.level` before relying on any field;
4. read `manuscripts/<id>/rights.md` before reusing anything — especially images;
5. follow the `source_url` / `iiif_manifest` to the institution for images. ARCANA
   links rather than mirrors wherever possible.

If you are citing ARCANA's own work (a transcription, a translation, a note), cite
the specific file, its version, and the reviewer credited in it. Guidance:
`documentation/citation-guidelines.md`. Do not cite a machine draft as a
transcription; the file itself tells you which it is.

## 11. Contributing

Contributions are welcome in manuscript identification, cataloguing, rights
investigation, transcription, translation, collation, historical research,
terminology, software and documentation. Start with `CONTRIBUTING.md`.

Two things get a pull request closed without discussion:

- a facsimile image, or a full transcription of a modern edition, merged without a
  rights basis recorded in `rights.md`;
- machine-generated text presented as human-verified.

Small, verifiable contributions are worth more here than large, unverifiable ones.
Adding one field to one record with a dated source is a real contribution.

## 12. Current state (v0.1.0)

**Established**

- Repository framework, directory structure and folder-level documentation.
- Policies: rights, AI, data, contribution, governance, conduct, security.
- Layered licensing with verbatim official licence texts.
- Catalogue index, 13 bilingual categories, language and script vocabulary.
- JSON Schema (2020-12) for manuscript, edition and rights records.
- Editorial standards for transcription, translation, metadata, citation and QC.
- Validation tooling and CI (`validate-metadata.yml`).
- One pilot manuscript record: **BnF, Français 14783**, *Clavicule de Salamon*.

**Registered pilot manuscript**

| | |
|---|---|
| Title (as reported) | *Clavicule de Salamon* |
| Alternative title | *Clavicula Salomonis* |
| Institution | Bibliothèque nationale de France |
| Collection / shelfmark | Français 14783 |
| Date (as reported) | 15th century |
| Language | French |
| Extent (as reported) | 142 pages |
| Persistent identifier | ark:/12148/btv1b9061405q |
| Rights status | `rights-unknown` for the digital surrogate, pending BnF clarification |
| Transcription | **not started** |
| Translation | **not started** |

**Not done — explicitly not done**

- No diplomatic or normalised transcription exists for the pilot manuscript, not
  even a sample folio.
- No translation into Chinese or English exists.
- No collation against other witnesses has been performed.
- No facsimile images are included, because redistribution terms have not been
  established.
- No TEI-XML, no IIIF manifest ingestion, no automated HTR pipeline.
- No DOI, no institutional partnership, no advisory board. None of these is claimed.

**Open**

- Rights questions 1–5 addressed to BnF (recorded in the pilot `rights.md`).
- Date, extent and provenance of the pilot manuscript are recorded as *reported*
  and remain in `verification.pending`.
- The work-identity model (one text, many witnesses) is designed but not yet
  implemented.

**Planned next**

1. answer or advance the BnF rights questions;
2. add a second and third pilot manuscript from a different institution, to test the
   schema's generality;
3. transcribe the first five folios of the pilot manuscript manually, as a reference
   standard for later HTR evaluation;
4. add TEI-XML export and a folio-alignment convention that survives conversion;
5. formalise a work-level record linking related witnesses.

## 13. Contact and collaboration

ARCANA has no institutional affiliation and no funding. Correspondence happens in
the open:

- **Questions, proposals, errors:** open an issue using the templates in
  `.github/ISSUE_TEMPLATE/`.
- **Rights concerns, including takedown:** use the private channel in `SECURITY.md`,
  or a `rights-review` issue if the matter is not sensitive.
- **Institutional enquiries** (libraries, archives, projects considering
  collaboration): open a `general-proposal` issue. ARCANA does not claim any
  existing partnership, endorsement or sponsorship, and will not describe a
  collaboration as existing before it does.

**This project does not describe itself as supported, sponsored or endorsed by any
library, museum, university or funding body, because it is not.**

## 14. Phase II: rights system and Core Collection (2026-12-09)

Two additions since v0.1.0, both designed to be extended rather than rewritten.

### 14.1 The rights review system (`rights/`)

The seven-layer framework in `RIGHTS_POLICY.md` is now operational, not just written down:

- **`RIGHTS_REVIEW_GUIDE.md`** — how a review is conducted, in the order the work actually goes;
- **`RIGHTS_REVIEW_TEMPLATE.md`** — a form for any object, not only this batch, with sections for
  object identification, underlying work, digital surrogate, permitted acts, institutional terms
  and jurisdictional check;
- **`RIGHTS_DECISION_MATRIX.md`** — **seventeen separate acts** (from "view online" to "use as
  training data"), nine restrictive rules, and the precedence that turns answers into one of six
  conclusion codes;
- **`INSTITUTION_TERMS.md`** — per-institution terms as actually read, with verbatim quotations and
  dates;
- **`register/rights-register.json`** — one row per digital object, 32 fields, schema-validated.
  **Twelve objects registered; none of them currently permitted for image redistribution.**

The two distinctions the system exists to enforce: **a statement is not a licence** (a Public
Domain Mark describes copyright status; it grants nothing), and **inference is not training** (a
model reading a file and a file entering a model are licensed separately).

### 14.2 `ARCANA Core Collection — Phase I` (`catalog/core-20/`)

Twenty work-level records with one Markdown file each, a 41-entry object index in
`catalog/editions/`, and a source register recording what every URL actually returned.

| Measure | Result |
|---|---|
| Works catalogued | 20 |
| Works with an institutional-catalogue or primary-source entry | 11 (of which several are still `to_obtain`) |
| Digital objects registered with a rights row | 12 |
| Works with a verified, readable official digital object | **0** |
| Works at `no_resource_found` | 5 |
| Conclusion permitting image redistribution | **0** |

Zero is the honest figure: `verified_object_found` requires the page that decides redistribution to
have been read, and in every case the institutional terms page was blocked (HTTP 403 from Gallica,
the Library of Congress, the National Library of Israel, Europeana), unreachable (e-codices), or
simply not yet read (BSB download conditions, e-rara terms). Ten works therefore sit at
`catalogue_only`, five at `no_resource_found`, and no file has been uploaded.

Selection is argued, not asserted: see `research/selection-criteria.md`, which states the four
known biases in the list and names the categories Phase I leaves empty.

---

## 中文简介

**ARCANA（开放神秘学数字典籍计划）** 是一个面向历史神秘学文献的开放数字人文项目，研究对象包括仪式魔法、炼金术、赫尔墨斯主义、卡巴拉、历史占星术及相关文化传统。项目系统收集、编目、转录、翻译、校勘世界各地公共图书馆、博物馆与数字文化遗产机构收藏的历史文献，并公开全部处理过程与不确定之处。

**项目立场必须说明：** ARCANA 是历史文献研究项目。收录关于魔法、炼金术或超自然主张的历史文献，**不代表项目、贡献者或任何机构认可这些主张的真实性**。这些文献被视为历史上人类信仰与实践的证据，与研究草药书、法典或动物志的态度相同。ARCANA 不提供仪式指导，不传播神秘学主张，也不为任何传统背书。

**当前状态（v0.1.0，初始开发阶段）：** 已建立项目框架、版权审核制度、AI 使用规范、数据规范、文献分类体系（13 个一级类目，中英双语）、JSON Schema 元数据标准、编辑规范与自动校验流程；已登记首份试点文献——法国国家图书馆藏《Clavicule de Salamon》（Français 14783，15 世纪，法语，据目录记载 142 页）。

**尚未完成：** 试点文献尚无任何转录文本、尚无中文或英文译本、尚未与其他版本互校、未收录任何扫描图像（因再分发条款未确认）。这些事项在 README 与 `CHANGELOG.md` 中均明确标注为未完成，不作完成陈述。

**参与方式：** 请先阅读 `CONTRIBUTING.md`、`RIGHTS_POLICY.md` 与 `AI_POLICY.md`。未经版权审核的扫描件不得提交；AI 生成文本不得标注为人工校勘完成。

---

*ARCANA · v0.1.0 · Initial Development · 2026-12-09*
