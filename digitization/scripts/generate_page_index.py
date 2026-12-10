#!/usr/bin/env python3
"""Generate a page index from a IIIF manifest (Presentation API 2 or 3).

The index is the object's page spine: sequence number, canvas id, institutional
label, image URL and canvas dimensions. It is built from the manifest alone, so
it can be produced before any image is fetched — which is the point, because it
lets a reviewer see how many pages a service claims before deciding whether to
fetch any.

Three things this script refuses to do:

  * guess the manifest version from the URL (it reads @type / type from the
    document; a v2 document parsed as v3 yields zero pages and no error);
  * treat a canvas label as a folio number (labels are usually scan counters, so
    folio_label is left null and must be established by inspection);
  * invent a page that is not in the manifest, or drop one that is.

Usage:
    python3 generate_page_index.py --manifest m.json --object-id bsb-clm30010
    python3 generate_page_index.py --manifest m.json --object-id X \
        --metrics metrics.json --merge-into ../manifests/page-manifest.json \
        --csv /tmp/page-index.csv

Input:  a IIIF manifest JSON; optionally an inspect_images.py JSON to patch the
        pages that were actually fetched.
Output: a page array on stdout, and/or an updated page-manifest.json.
"""

from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from pathlib import Path


def label_text(value) -> str | None:
    """Normalise a v2/v3 label, which may be a string, a list, or a lang map."""
    if value is None:
        return None
    if isinstance(value, str):
        return value
    if isinstance(value, list):
        for item in value:
            text = label_text(item)
            if text:
                return text
        return None
    if isinstance(value, dict):
        for key in ("en", "none", "@value", "de"):
            if key in value:
                text = label_text(value[key])
                if text:
                    return text
        for item in value.values():
            text = label_text(item)
            if text:
                return text
    return None


def detect_version(manifest: dict) -> str:
    doc_type = manifest.get("@type") or manifest.get("type")
    if doc_type in {"sc:Manifest", "http://iiif.io/api/presentation/2/context.json"}:
        return "2"
    if doc_type == "Manifest" and manifest.get("items"):
        return "3"
    if manifest.get("sequences"):
        return "2"
    if manifest.get("items"):
        return "3"
    raise SystemExit("cannot determine IIIF version: no sequences[] and no items[] in manifest")


def canvases_v2(manifest: dict) -> list[dict]:
    out = []
    for sequence in manifest.get("sequences", []):
        out.extend(sequence.get("canvases", []))
    return out


def canvases_v3(manifest: dict) -> list[dict]:
    return [item for item in manifest.get("items", []) if item.get("type") == "Canvas"]


def extract_v2(canvas: dict) -> dict:
    image = (canvas.get("images") or [{}])[0].get("resource", {}) or {}
    return {
        "canvas_id": canvas.get("@id"),
        "label": label_text(canvas.get("label")),
        "width": canvas.get("width"),
        "height": canvas.get("height"),
        "image_url": image.get("@id"),
    }


def extract_v3(canvas: dict) -> dict:
    body = {}
    try:
        body = canvas["items"][0]["items"][0]["body"]
    except (KeyError, IndexError):
        body = {}
    return {
        "canvas_id": canvas.get("id"),
        "label": label_text(canvas.get("label")),
        "width": canvas.get("width"),
        "height": canvas.get("height"),
        "image_url": body.get("id"),
    }


def build_pages(manifest: dict) -> tuple[list[dict], str]:
    version = detect_version(manifest)
    raw = canvases_v2(manifest) if version == "2" else canvases_v3(manifest)
    extract = extract_v2 if version == "2" else extract_v3

    pages = []
    for index, canvas in enumerate(raw, start=1):
        info = extract(canvas)
        pages.append(
            {
                "page_id": f"p{index:04d}",
                "sequence_number": index,
                "source_canvas_id": info["canvas_id"],
                "source_image_url": info["image_url"],
                "institution_label": info["label"],
                "folio_label": None,
                "printed_page_number": None,
                "image_width": info["width"],
                "image_height": info["height"],
                "delivered_width": None,
                "delivered_height": None,
                "image_format": None,
                "image_quality": "not_inspected",
                "source_checksum": None,
                "layout_type": None,
                "hand_id": None,
                "language": None,
                "script": None,
                "ocr_status": "not_started",
                "htr_status": "not_started",
                "transcription_status": "not_started",
                "human_review_status": "none",
                "tei_reference": None,
                "page_xml_reference": None,
                "notes": None,
            }
        )
    return pages, version


def build_pages_from_pdf(pdf_path: Path, row_pattern: str | None = None) -> list[dict]:
    """Index a local PDF page by page.

    A PDF delivery is not a IIIF manifest: there are no canvases, and the embedded
    image is not necessarily the archival master. What can be established without
    interpretation is recorded here — page size, the pixel dimensions of the
    largest embedded image, whether a text layer exists — and nothing else.

    The effective resolution is computed and written into notes, because that
    number decides whether the object is transcribable at all.
    """
    try:
        from pypdf import PdfReader  # noqa: PLC0415
    except ImportError:
        raise SystemExit("pypdf is required for --pdf mode: pip install pypdf")

    reader = PdfReader(str(pdf_path))
    pages: list[dict] = []
    for index, page in enumerate(reader.pages, start=1):
        box = page.mediabox
        height_pt, width_pt = float(box.height), float(box.width)
        try:
            text = (page.extract_text() or "").strip()
        except Exception:  # noqa: BLE001 - a page may fail to extract; that is data
            text = ""
        images = []
        try:
            images = list(page.images)
        except Exception:  # noqa: BLE001
            images = []
        biggest = None
        for image in images:
            size = image.image.size
            if biggest is None or size[0] * size[1] > biggest[0] * biggest[1]:
                biggest = (size[0], size[1], image.name)
        dpi = round(biggest[1] / (height_pt / 72), 1) if biggest and height_pt else None

        note_bits = [f"pdf page {width_pt:.0f}x{height_pt:.0f} pt"]
        if dpi:
            note_bits.append(f"largest embedded image {biggest[0]}x{biggest[1]} px (~{dpi} dpi on the printed page size)")
        if text:
            note_bits.append(f"{len(text)} characters in the PDF text layer (delivered text, not a transcription)")

        pages.append(
            {
                "page_id": f"p{index:04d}",
                "sequence_number": index,
                "source_canvas_id": None,
                "source_image_url": None,
                "institution_label": None,
                "folio_label": None,
                "printed_page_number": None,
                "image_width": biggest[0] if biggest else None,
                "image_height": biggest[1] if biggest else None,
                "delivered_width": biggest[0] if biggest else None,
                "delivered_height": biggest[1] if biggest else None,
                "image_format": "JPEG (embedded in PDF)" if biggest else None,
                "image_quality": "not_inspected",
                "source_checksum": None,
                "layout_type": None,
                "hand_id": None,
                "language": None,
                "script": None,
                "ocr_status": "not_started",
                "htr_status": "not_started",
                "transcription_status": "not_started",
                "human_review_status": "none",
                "tei_reference": None,
                "page_xml_reference": None,
                "notes": "; ".join(note_bits),
            }
        )
    return pages


def patch_with_metrics(pages: list[dict], metrics: dict, pattern: str) -> int:
    """Fill in what was actually fetched, matching by the number in the filename."""
    regex = re.compile(pattern)
    by_sequence = {page["sequence_number"]: page for page in pages}
    patched = 0
    for record in metrics.get("files", []):
        match = regex.search(record.get("name", ""))
        if not match:
            continue
        page = by_sequence.get(int(match.group(1)))
        if page is None:
            continue
        page.update(
            {
                "delivered_width": record.get("width"),
                "delivered_height": record.get("height"),
                "image_format": record.get("format"),
                "source_checksum": record.get("sha256"),
                "image_quality": "good" if record.get("readable") else "unusable",
                "notes": "inspected; delivered size is the requested derivative, not the canvas master",
            }
        )
        patched += 1
    return patched


def main() -> int:
    parser = argparse.ArgumentParser(description="Build a page index from a IIIF manifest.")
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--manifest", type=Path, help="IIIF manifest JSON")
    source.add_argument("--pdf", type=Path, help="local PDF delivery")
    parser.add_argument("--object-id", required=True)
    parser.add_argument("--metrics", type=Path, help="inspect_images.py JSON to patch fetched pages")
    parser.add_argument("--metrics-pattern", default=r"_(\d{5})\.",
                        help="regex whose group 1 is the sequence number (default: _NNNNN.)")
    parser.add_argument("--merge-into", type=Path, help="update this page-manifest.json")
    parser.add_argument("--csv", type=Path, help="also write a folio-mapping CSV")
    parser.add_argument("--note", help="count-discrepancy note to record on the object")
    args = parser.parse_args()

    if args.pdf:
        pages = build_pages_from_pdf(args.pdf)
        version = "pdf"
    else:
        manifest = json.loads(args.manifest.read_text(encoding="utf-8"))
        pages, version = build_pages(manifest)

    patched = 0
    if args.metrics and args.metrics.exists():
        metrics = json.loads(args.metrics.read_text(encoding="utf-8"))
        patched = patch_with_metrics(pages, metrics, args.metrics_pattern)

    summary = {
        "object_id": args.object_id,
        "source": version,
        "pages": len(pages),
        "patched_from_metrics": patched,
        "label": label_text(manifest.get("label")) if not args.pdf else args.pdf.name,
    }

    if args.csv:
        args.csv.parent.mkdir(parents=True, exist_ok=True)
        with args.csv.open("w", encoding="utf-8", newline="") as handle:
            writer = csv.writer(handle, lineterminator="\n")
            writer.writerow(["page_id", "sequence_number", "institution_label", "folio_label",
                             "canvas_id", "image_width", "image_height", "checksum_prefix"])
            for page in pages:
                writer.writerow([
                    page["page_id"], page["sequence_number"], page["institution_label"] or "",
                    page["folio_label"] or "", page["source_canvas_id"] or "",
                    page["image_width"] or "", page["image_height"] or "",
                    (page["source_checksum"] or "")[:12],
                ])

    if args.merge_into:
        target = args.merge_into
        data = json.loads(target.read_text(encoding="utf-8")) if target.exists() else {
            "$schema_version": "1.0.0", "generated": "", "objects": []
        }
        entry = {
            "object_id": args.object_id,
            "page_count": len(pages),
            "pages_source": f"iiif_manifest_v{version}" if version in {"2", "3"} else version,
            "count_discrepancy_note": args.note,
            "pages": pages,
        }
        data["objects"] = [o for o in data["objects"] if o.get("object_id") != args.object_id]
        data["objects"].append(entry)
        data["objects"].sort(key=lambda o: o["object_id"])
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(json.dumps({**summary, "merged_into": str(target)}, ensure_ascii=False))
    else:
        print(json.dumps({"summary": summary, "pages": pages}, indent=2, ensure_ascii=False))

    return 0


if __name__ == "__main__":
    sys.exit(main())
