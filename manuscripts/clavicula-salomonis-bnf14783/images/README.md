# Images — BnF, Français 14783

**Status: no images are held in this repository.** This is a deliberate rights decision,
not an oversight.

```
images present: 0
source of images: none obtained
redistribution basis: none established
```

## 1. Why there are no images

`RIGHTS_POLICY.md` rule 4: no facsimile uploads while the rights position on the digital
surrogate is unresolved. For this manuscript:

- the original text is public domain (fifteenth century, no rights holder);
- the **photographs of it are BnF's**, and their terms of use have not been established;
- a free download from Gallica is **access, not a redistribution licence**.

`../rights.md` records this as the blocking layer, and lists the questions put to BnF.
Question 2 is precisely whether redistribution in a public repository is permitted;
question 4 asks about bulk and IIIF conditions.

Until those are answered, ARCANA does what it can do lawfully: it publishes the identifier
and a link.

## 2. What ARCANA publishes instead

| Instead of | ARCANA publishes |
|---|---|
| A copy of the images | The ARK: `ark:/12148/btv1b9061405q` |
| A thumbnail | The official viewer URL: https://gallica.bnf.fr/ark:/12148/btv1b9061405q |
| A local PDF | A statement of what the object is, and a link to the institution that holds it |

Linking is not reproduction. This is the correct default for every manuscript in ARCANA,
not a temporary compromise.

## 3. What would have to be true before images could be added

1. BnF's terms permit redistribution of its surrogates for this purpose, **or** a specific
   permission has been obtained and recorded (with date and reference) in `../rights.md`;
2. the exact required attribution string is recorded verbatim;
3. the images' provenance is documented: which IIIF manifest, which image identifiers,
   which date retrieved, what resolution;
4. checksums are recorded for each file, so that a later reader can confirm identity;
5. the rights record is revised and this `README.md` replaced with a real inventory.

A pull request adding images without all five is closed (`CONTRIBUTING.md` §8).

## 4. If images are cleared: conventions

- **Do not re-photograph, re-process or "improve"** the surrogate beyond lossless
  conversion. No sharpening, colour "correction" or inpainting: those change the evidence.
- **Never remove, crop out or obscure a watermark, stamp, colour target or credit line.**
  This is absolute, and it is a legal as well as an ethical rule.
- **Name files after the object, not the content**:

```
images/
├── bnf14783-p0001-1r.tif        page/folio as numbered by the institution
├── bnf14783-p0001-1r-3000px.jpg  web derivative, same stem
└── MANIFEST.tsv                  source URL, identifier, checksum, date, rights
```

- **One manifest, machine-readable**, listing every file with its source, its checksum and
  its rights basis. An image without a manifest entry is an orphan.
- **Prefer IIIF by reference.** Where the institution runs a IIIF image service, the
  correct solution is to publish the manifest URL and let the institution serve the
  pixels. `iiif_manifest` in `metadata.json` is currently `null` because the manifest URL
  has not been verified — not because the object lacks one.

## 5. Image quality requirements (for future work)

If images are later obtained lawfully, they must be adequate for transcription:

| Requirement | Why |
|---|---|
| At least 300 ppi at 1:1, ideally the institution's archival master | Minims and abbreviation strokes are not resolvable below this |
| Colour, not binarised | Ink differentiation, corrections in a second ink, and staining all vanish in binarisation |
| Full page with margins, including gutter | Marginalia, catchwords and quire signatures are evidence |
| Consistent lighting, no perspective distortion | Geometry affects letterform judgements |
| Colour target or grey scale where available | Otherwise colour claims are unfounded |

Binarised access copies from a web viewer are **not** adequate for diplomatic
transcription. They are adequate for reading a title.
