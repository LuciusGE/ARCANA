# PROJECT_CHARTER

**ARCANA — The Esoteric Manuscripts & Scholarship Research Atlas**
**ARCANA — 神秘学历史文献与学术研究知识库**

Version 2.0 · adopted 2026-12-10 · supersedes the v1.0 framing of a digitisation-first project

---

## 1. What ARCANA is now

An open research infrastructure for the history of Western esotericism: it discovers, verifies,
structures and connects historical works, their surviving witnesses, their printed and modern
editions, the digital surrogates that libraries have already made, and the scholarship that studies
them.

## 2. What changed, and why

The first four phases built a digitisation pipeline and a rights system, and produced **one acquired
object, 205 indexed pages, zero transcriptions and zero translations** (`reports/strategic-transformation-audit.md`).
The bottleneck was never effort; it was that a project of this size cannot digitise the world, and
should not try.

Phase V therefore changes the objective, not the standards:

| Before | After |
|---|---|
| Digitise and transcribe the corpus ourselves | Find, verify and connect what institutions have already digitised |
| Transcription as the primary output | Structured discovery and research guidance as the primary output |
| Translation as a deliverable | Translation **information** as a deliverable; our own translation kept as a demonstration |
| Breadth by acquisition | Breadth by curated connection |

**No existing asset is deleted.** Transcriptions, translations, the glossary, the rights register and
the knowledge graph are re-positioned as *resources inside the atlas*, not discarded
(`reports/legacy-assets-integration.md`).

## 2.1 Scope limitation (binding)

**ARCANA does not run a bulk digitisation or transcription programme.** `digitization/` is retained
as a tool for individual objects that have been cleared act by act; it is not a workstream, and page
counts are not a progress metric. Effort goes to the two layers where the atlas is actually thin:
verified digital resources (`digital-resources/`) and scholarship that has been read (`scholarship/`).

Reopening this would be a governance decision, not an implementation detail.

## 3. Mission

To make it possible for a researcher, a student, or a curious reader to answer, with sources:

1. What is this work? 2. When and where did it take shape? 3. Who wrote it — or who is it
attributed to? 4. Which witnesses survive, and where? 5. What has been digitised, and under what
access conditions? 6. What can be downloaded, and what may not be redistributed? 7. Which modern
editions and translations exist? 8. How has scholarship studied it, and where does it disagree?
9. What remains unresolved? 10. Where does one start?

## 4. Non-negotiables

1. **Truth over completeness.** A blank with a reason beats a plausible entry.
2. **Sources over volume.** An entry without a checkable source is not an entry.
3. **Distinguish the layers.** Work ≠ witness ≠ manuscript ≠ edition ≠ digital object ≠
   transcription ≠ translation ≠ study (`RESEARCH_POLICY.md` §2).
4. **Rights are structural, not decorative.** Free to read is not free to redistribute
   (`RIGHTS_POLICY.md`, `SOURCE_POLICY.md` §5).
5. **No fabrication of any kind** — not a shelfmark, a DOI, a scholar, a consensus, a download link.
6. **Neutrality.** The corpus is studied as history; no text's supernatural claims are endorsed, and
   none is dismissed as mere superstition.
7. **Portability.** Plain JSON, documented schemas, stable identifiers; no dependency on a served
   application for the data to remain usable.

## 5. Scope of collection

Core: the twenty Phase I works. Then, by the criteria in `catalog/candidate-works/README.md`:
related works, historical sources, reference works, and subject collections. Popularity on the
modern occult market is not a criterion; historical consequence and research value are.

## 6. Governance

Unchanged in form (`GOVERNANCE.md`), with one addition: a **research record may not be promoted to
`verified` by the person who entered it**, and the reviewer role stays formally vacant until someone
else fills it. Today the maintainer is the only reader, and every record says so.

## 7. What ARCANA is not

Not a digital library of scans; not a translation house; not a publisher of occult opinion; not a
portal that mirrors other institutions' files. It is an index with a conscience about evidence.
