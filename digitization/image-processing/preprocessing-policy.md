# Preprocessing Policy

What may be done to a manuscript image, in what order, and what must never be done.

---

## 1. Inspection before intervention

Every page is inspected and its defects recorded before any operation is applied. The sequence is:

```
inspect → record defect → choose operation → apply to a copy → re-inspect → record result
```

An operation applied to an uninspected page is a guess with a file attached. The inspection record
(`../manifests/page-manifest.json`: dimensions, mode, format, quality) is what makes a later
parameter choice auditable rather than habitual.

## 2. The order of operations, and why it matters

| # | Operation | Order rationale |
|---|---|---|
| 1 | Orientation detection | Must precede everything: rotating a mis-oriented page then deskewing doubles the interpolation |
| 2 | Deskew | Small angles only; a large correction usually means the wrong page edge was detected |
| 3 | Page-area / border analysis | Establishes the crop, if any; measured, not eyeballed |
| 4 | Cropping | **Derivative only**; the uncropped file remains the reference |
| 5 | Tone / contrast | Prefer a per-channel linear stretch with recorded endpoints over auto-contrast |
| 6 | Denoise | Only where noise demonstrably hurts recognition; measure before and after |
| 7 | Binarisation | **Working copy only**, for OCR of printed text; never the scholarly reference |
| 8 | Page splitting | Double-page spreads split into two derivatives; the spread is retained |
| 9 | Order verification | Re-check sequence after any splitting, because splitting renumbers everything |

## 3. Prohibited transformations

1. **Replacing the source.** Never. The first downloaded bytes are the object of record.
2. **Destroying colour** in any file that is presented as the manuscript. Ink differentiation,
   corrections in a second ink, staining and pigment identification all depend on it.
3. **Removing or cropping out watermarks, stamps, colour targets or credit lines.** This is a legal
   and ethical prohibition, not a technical preference.
4. **Inpainting, "restoration", generative fill.** Prohibited outright: the folder represents the
   object, not an interpretation of it.
5. **Sharpening to improve OCR scores.** It raises measured accuracy on the sample and degrades the
   evidence; the trade is invisible in a CER figure and visible to every later reader.
6. **Deleting unusable pages.** They are recorded as `unusable` and retained.
7. **Silent re-encoding.** A JPEG re-saved at quality 80 is a new file with new artefacts; if it is
   made, it is a named derivative with its own checksum.

## 4. What must survive every derivative

| Feature | Why |
|---|---|
| Page edges | Trimmed margins are evidence of trimming, binding and rebinding |
| Marginalia and interlinear notes | Often the most datable and most human content on the page |
| Headers, footers, catchwords, signatures | The quire structure is recoverable from them |
| Illustrations, diagrams, sigilla | In this corpus, frequently the operative content |
| Original aspect ratio (unless declared) | Anisotropic scaling changes stroke width, which is palaeographic evidence |
| Colour, where the derivative is used for study | See §3.2 |

## 5. Two output classes

| Class | Purpose | May replace the source? | Typical operations |
|---|---|---|---|
| **Scholarly derivative** | Human reading, transcription reference, publication | No | Deskew, tone, crop, split — all lossless or near-lossless, all recorded |
| **Engine derivative** | Input to OCR/HTR | Never | Binarise, denoise, rescale to a model's expected size |

Conflating the two is how a project ends up publishing a binarised page as "the manuscript".

## 6. Resolution

Preprocessing cannot create resolution. A 1200-px-wide access derivative of a 1963-px canvas has
already lost the detail needed to distinguish `c` from `t` in a fifteenth-century hand. The correct
response is to request a larger image from the service, not to sharpen a smaller one.

Recommended minimum for diplomatic transcription of a manuscript page: **300 ppi at 1:1**, or
approximately 3000–4000 px on the long edge for a 25 cm page. Access derivatives below ~1500 px are
adequate for identifying a page and inadequate for transcribing it.

## 7. Recording

`processing-parameters.json` holds the operation set. For each operation applied to an object, record:

- object id, page range;
- input file checksum, output file checksum;
- the parameter values actually used;
- the defect that justified the operation;
- who ran it, with which tool version, on which date.

A derivative without these six items is an orphan file, and an orphan file in a manuscript project
is a liability: it looks like evidence and cannot be traced.
