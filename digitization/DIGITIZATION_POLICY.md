# DIGITIZATION_POLICY

Binding policy for Phase III. Supplements `RIGHTS_POLICY.md`, `AI_POLICY.md` and `DATA_POLICY.md`;
where this document and a root policy disagree, **the root policy wins** and this document is
corrected.

---

## 1. Scope

**1.0 Binding limitation (adopted 2026-12-10).** This policy governs a *tool*, not a programme.
ARCANA does not pursue bulk acquisition, bulk OCR/HTR, or page-count as a progress measure. The
pipeline is applied to a single object only when: (a) the object has its own rights row and every
act the step requires is something other than `unknown`; (b) the purpose is specific and stated
(verify extent, build an index, evidence for a study); and (c) the output is filed into that work's
research dossier. Any proposal that begins "digitise the collection" is out of scope by this clause
and requires a governance decision to reopen it.

Applies to every digital object that enters ARCANA's processing pipeline, whatever its format
(PDF, TIFF, JPEG, JP2, IIIF image service) and whoever holds it.

Excluded: cataloguing (that is `catalog/`), rights review (that is `rights/`), and scholarly
annotation (a later phase).

## 2. The gate

**2.1 No object enters processing without a rights row.** Specifically, the acts that must be
`allowed` or `allowed_with_conditions` — with the conditions actually met — before the
corresponding step runs:

| Step | Required act |
|---|---|
| Fetch a manifest | `online_access_status` |
| Download an image | `download_permission` |
| Keep the file | `local_processing_permission` |
| Preprocess, split, deskew | `local_processing_permission` |
| Run OCR/HTR locally | `ocr_htr_permission` |
| Upload to an external platform | `cloud_processing_permission` |
| Publish machine output | `transcription_publication_permission` |
| Commit an image | `image_redistribution_permission` |
| Use files as training data | `ai_training_permission` |

**2.2 `unknown` blocks.** It is never resolved by inference, by a colleague's assurance, or by the
project's own convenience. It is resolved by reading the institution's terms and recording the
result in the register — or it is not resolved.

**2.3 Works do not grant permission.** A work-level `public_domain_confirmed` says nothing about
any file. Every gate is evaluated on the object, never on the work.

**2.4 The gate is recorded before the act, not after.** The acquisition log entry is written when
the decision is made; the file is fetched afterwards. A log written afterwards is a diary, not a
control.

## 3. Source hierarchy

1. The holding institution's own digital library or API.
2. A consortium or national platform acting for the holder (e-rara, e-codices, Europeana as a
   pointer only).
3. A third-party platform (Internet Archive, Google Books, a scholarly project) — **as a lead, never
   as a rights basis, and never as a source of files when the institution publishes its own.**

An aggregator's terms govern the aggregator's copy. They do not grant rights over the holder's
files, and an upload by a third party is not evidence of anything.

## 4. File handling

**4.1 The source file is inviolable.** The first downloaded bytes are the object of record. No
rotation, cropping, compression, denoising or re-encoding is applied to them. Every derivative is
a new file with a stage suffix, derived from the source, and traceable to it.

**4.2 Originals are stored out of git.** Raw scans, TIFFs and PDFs are not committed. The
repository holds metadata, manifests, checksums, logs and text. If a source file must be retained,
it lives in an approved external store, and the manifest records its location and SHA-256.

**4.3 Naming.**

```
ARCANA-<OBJECT-ID>_<PAGE-ID>_<stage>_v<NNN>.<ext>
```

| Stage | Meaning |
|---|---|
| `source` | Bytes as received. Never modified |
| `deskew` | Rotation corrected |
| `enhanced` | Contrast or denoise applied |
| `crop` | Page area extracted |
| `machine` | Text output of a recognition engine before review |

**4.4 Three page identifiers are kept, always.**

| Identifier | What it is |
|---|---|
| Scan sequence | Position in the delivered order: 1..N. Never changes |
| Institutional label | The label the delivering service gives (a folio number, a scan number, a plate) |
| ARCANA page id | Stable internal id, `p0001` style, assigned once |

The scan sequence is **not** a folio number. `(0001)` in a IIIF canvas label is a scan counter in
most BSB and Google-derived objects, and treating it as a folio produces citations that no reader
can follow. Where the folio is unknown, the field is null — not guessed from the sequence.

## 5. Image processing

**5.1 Nothing is processed before it is inspected.** Dimensions, mode, format, legibility and
completeness are recorded first. Preprocessing is a response to a measured defect, not a habit.

**5.2 Preservation constraints.** Colour information, page edges, marginalia, headers and footers,
illustrations, sigilla and original aspect ratio are preserved in every derivative that is used
for scholarly purposes. A binarised copy may be produced for OCR as a **working file only**, and
never becomes the reference image.

**5.3 Cropping is a derivative, never a replacement.** If a page is cropped, both files exist and
the manifest says which is which.

**5.4 Broken pages are not deleted.** A page that cannot be read is `unusable` and stays in the
record. Deleting it silently changes the object.

## 6. Transcription layers

Four layers, never conflated (`transcription/transcription-policy.md`):

1. **Machine draft** — raw engine output, labelled with model, version, date, parameters.
2. **Diplomatic transcription** — faithful to the page: spelling, abbreviation, layout.
3. **Normalized transcription** — resolved and regularised, derived from 2, reversible to it.
4. **Verified transcription** — human-checked against the image, with reviewer and date.

Only layer 4 may be described as a transcription in a citation. Layer 1 is a draft even when its
CER is 1%.

## 7. Verification status

| Status | Entry condition |
|---|---|
| `machine_draft` | Engine output exists; no human has compared it to the image |
| `machine_reviewed` | A human has inspected for gross defects (missing lines, garbage) but not corrected it |
| `human_corrected` | A human has compared page by page and corrected; correction log exists |
| `human_verified` | Correction complete, second-pass check done, quality report filed, reviewer named |
| `scholarly_reviewed` | Additionally reviewed by someone with the relevant language or palaeographic competence |

**No automated process may set `human_verified`.** CI enforces this: the status requires a review
record with a named reviewer and a date.

## 8. External AI services

**8.1 Local first.** Where a local engine can do the job, it is preferred, regardless of accuracy,
because the images never leave the machine.

**8.2 Uploading is a separate permission.** `cloud_processing_permission` is distinct from
`local_processing_permission` and from `ai_inference_permission`. Uploading a manuscript to a
commercial platform because "we already had permission to run HTR" is the exact error this rule
exists to prevent.

**8.3 Training is a third permission.** `ai_training_permission` is evaluated separately from
inference, every time, even when the terms mention only "AI".

**8.4 Before any upload**, record: provider, terms version, whether uploads are retained, whether
they are used for training, deletion route, storage region, subprocessors, and whether the act is
consistent with the holding institution's terms. If any of these is unknown, no upload.

**8.5 Credentials** live in environment variables or GitHub Secrets. Never in a file, a log, a
notebook, or a commit message.

## 9. Publication

**9.1 Two independent permissions.** Publishing text needs `transcription_publication_permission`;
publishing images needs `image_redistribution_permission`. Neither implies the other.

**9.2 Nothing is published from an object whose register row is `unknown`** for the act of
publication — including "a sample", "a teaser", and "just the first page".

**9.3 Machine output is never published as a transcription.** If machine output is published at
all, it is published as `machine_draft`, in a folder named for what it is.

**9.4 Attribution** follows the institution's required string, verbatim, recorded in the register.

## 10. Immutability and logs

- Acquisition, processing and transcription logs are **append-only**. Corrections are new entries.
- Checksums are recorded at acquisition and re-verified before any reprocessing.
- A manifest is never silently edited to match a file; a mismatch is an incident, recorded.
- Reproducibility: anyone with the same object id, the same public manifest and the same model
  version should be able to reproduce a machine draft. Where they cannot (a service changed, a
  model was retrained), the record says so.

## 11. What this policy forbids, in one place

1. Processing an object whose rights row is `unknown` for the act.
2. Committing a scan, PDF or high-resolution derivative to git.
3. Modifying a source file.
4. Deleting an unusable page.
5. Guessing a folio number from a scan sequence.
6. Uploading a manuscript to an external service without a `cloud_processing_permission`.
7. Using restricted files as training data.
8. Calling machine output a transcription, or a verified transcription.
9. Publishing anything from an object with an unresolved rights row.
10. Writing a log entry after the act it describes.
