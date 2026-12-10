# Acquisition Protocol

The procedure for obtaining files, written so that two people in different cities would do it the
same way and produce the same record.

---

## 1. Identify the object before anything else

| Required | Why | Failure mode if missing |
|---|---|---|
| Institution | Determines which terms apply | You apply the wrong licence |
| Shelfmark | Locates the object in the catalogue | You fetch a different copy of the same text |
| Resolving identifier (ARK, DOI, URN, IIIF id) | Makes the record checkable | Nobody can reproduce your fetch |
| The object's own page URL | The basis for the rights statement | You inherit an aggregator's terms by accident |

A work is not an object. "The 1563 Weyer" is a printing; "Universitätsbibliothek Basel, e-rara
99943" is an object. Acquisition operates on objects only.

## 2. Check the permission, in the register, for the specific act

Open `../../rights/register/rights-register.json` and read the row.

| Value | What you may do |
|---|---|
| `allowed` | Proceed, respecting any conditions stated in the row |
| `allowed_with_conditions` | Proceed **only after** the conditions in the row are satisfied and can be quoted |
| `not_allowed` | Stop. The object is not acquired. Record the refusal |
| `unknown` | Stop. Do not infer. Open the question, or read the terms and update the register |
| `not_applicable` | The act does not apply; check the neighbouring acts before proceeding |

If the row has no entry for the act you need, the row is incomplete and the act is `unknown`.

## 3. Write the log entry before fetching

One row in `acquisition-log.csv`, with `result` left as `pending`. The row records what you are
about to do and under which permission. Then fetch.

This ordering is the audit trail. It also has a practical benefit: when a fetch fails, the row
already exists to carry the failure, so failures do not silently vanish from the record.

## 4. Fetching a IIIF manifest

```
GET https://<host>/iiif/presentation/<version>/<object>/manifest
```

**Detect the version from the document, never from the URL.** Presentation API 2 uses
`@type: sc:Manifest` and `sequences[0].canvases[]`; Presentation API 3 uses `type: Manifest` and
`items[]` with `items[0].items[0].body`. A v2 document parsed as v3 yields zero pages and no error
— which is how projects end up reporting "the manuscript has no images".

Record: manifest URL, HTTP status, byte size, SHA-256, `@type`/`type`, canvas count, and the
metadata fields the institution publishes (date, extent, dimensions, language).

Do not assume:
- that the canvas count equals the folio count (it usually does not);
- that canvas labels are folio numbers (they are often scan counters);
- that the manifest covers the whole object (some services paginate or exclude plates).

## 5. Fetching page images

Prefer, in order:

1. **Full-resolution image** via the IIIF Image API (`/full/full/0/default.jpg` or equivalent) when
   the rights row permits download and storage.
2. **A size-limited request** (`/full/!1200,1200/0/default.jpg`) for inspection, QC, or a pilot
   sample — smaller, faster, and sufficient for structural verification.
3. **PDF** when the institution offers one and the raster quality is adequate.

Record the **effective** request URI. IIIF services commonly redirect a size request to a re-fitted
one (`/full/!1200,1200/` → `/full/867,/`); the effective URI is what determines the bytes you
actually received, and therefore the only URI that reproduces your checksum.

Follow redirects, but record both the requested and the effective URI.

## 6. Naming

```
ARCANA-<OBJECT-ID>_<PAGE-ID>_<stage>_v<NNN>.<ext>
```

- `<PAGE-ID>` is the ARCANA page id (`p0001`), not the canvas label and not the folio.
- `<stage>` is `source` for bytes as received.
- `<ext>` follows the delivered format, not the requested one (a `.jpg` request may deliver PNG).

Keep the **original filename** too, in the log, even when the stored file is renamed. Institutions
occasionally deliver renumbered files, and the original name is the only evidence of what the
service thought it was sending.

## 7. Verify what arrived

For every file:

- size in bytes and SHA-256;
- that it opens as an image (or as a PDF) — a 200 response can carry an HTML error page;
- dimensions and mode;
- that the page is not blank, and not a duplicate of another page (perceptual hash, see
  `../scripts/inspect_images.py`).

A file that cannot be opened is `failed`, not `acquired`.

## 8. Reconcile the counts

Three numbers, which rarely agree:

| Number | Where it comes from |
|---|---|
| Canvases in the manifest | The delivering service |
| Image files received | Your fetch |
| Physical folios / pages | The catalogue description |

Any disagreement is recorded in the manifest's `notes` and in the log. It is **not** resolved by
assuming the missing ten canvases are covers, targets or blanks. In practice they often are —
but "often" is not a finding, and the difference between a bound-with plate and a colour target is
the difference between an object and a calibration sheet.

## 9. Duplicates and repeated fetches

Before fetching, compare the request URI and the checksum against existing log rows. A repeated
fetch of the same URI on the same day is almost always a loop bug, not a new acquisition. If the
bytes differ from a previous fetch of the same URI, that is an incident: the service changed the
file under a stable identifier, and the checksum history must be kept rather than overwritten.

## 10. Failures

Record every failure with its HTTP status or error type: `403`, `404`, `202` (challenge page),
`301` not followed, timeout, TLS error, truncated body. A failure is information: it tells the next
reviewer which route is closed and which needs a browser or an email.

Never substitute:
- a mirror for the institution's own file;
- an aggregator's copy for the holder's copy;
- an older fetch for a currently unavailable one — unless it is labelled as such, with its date.
