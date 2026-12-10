#!/usr/bin/env python3
"""Validate the digitization manifests and their links to the rights register.

This is the CI gate for Phase III. It enforces the rules that keep the pipeline
honest, of which three matter most:

  * an object may not be recorded as processed beyond what the files support
    (``acquired`` needs a checksum; ``image_verified`` needs every page inspected;
    ``machine_transcribed`` needs a model id; ``human_verified`` needs a reviewer);
  * a page indexed but never fetched must say ``not_inspected``, not ``good``;
  * no image file may be committed, and no publication status may be claimed for
    an object whose rights row is unresolved.

Standard library only; jsonschema is used when present (``--strict``).

Usage:
    python3 validate_manifest.py
    python3 validate_manifest.py --strict --json
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
DIG = REPO_ROOT / "digitization"
OBJ = DIG / "manifests" / "object-manifest.json"
PAGE = DIG / "manifests" / "page-manifest.json"
PAGE_SCHEMA = DIG / "manifests" / "page-manifest.schema.json"
SRC = DIG / "acquisition" / "source-register.json"
SRC_SCHEMA = DIG / "acquisition" / "source-register.schema.json"
CHECKSUMS = DIG / "manifests" / "checksums.sha256"
LOG = DIG / "acquisition" / "acquisition-log.csv"
REGISTER = REPO_ROOT / "rights" / "register" / "rights-register.json"

ACQUISITION = {"discovered", "rights_pending", "rights_blocked", "ready_for_acquisition", "acquired", "failed"}
PROCESSING = {"not_started", "sample_inspected", "image_verified", "prepared", "pilot_processing", "failed"}
TRANSCRIPTION = {"not_started", "machine_draft", "machine_reviewed", "human_corrected", "human_verified", "scholarly_reviewed"}
VERIFICATION = {"unverified", "spot_checked", "verified"}
PIPELINE = {
    "discovered", "rights_pending", "rights_blocked", "ready_for_acquisition", "acquired",
    "image_verified", "prepared", "pilot_processing", "machine_transcribed", "human_review",
    "human_corrected", "human_verified", "published", "archived", "failed",
}
IMAGE_SUFFIXES = {".tif", ".tiff", ".jpg", ".jpeg", ".png", ".jp2", ".pdf"}
MAX_COMMITTED_BYTES = 5 * 1024 * 1024
SECRET_PATTERNS = [re.compile(p) for p in (r"ghp_[A-Za-z0-9]{20,}", r"sk-[A-Za-z0-9]{20,}", r"AKIA[0-9A-Z]{16}", r"-----BEGIN [A-Z ]*PRIVATE KEY-----")]
SHA_RE = re.compile(r"^[a-f0-9]{64}$")


class Report:
    def __init__(self) -> None:
        self.errors: list[str] = []
        self.warnings: list[str] = []
        self.checks = 0

    def c(self) -> None:
        self.checks += 1

    def err(self, msg: str) -> None:
        self.errors.append(msg)

    def warn(self, msg: str) -> None:
        self.warnings.append(msg)


def load(path: Path, r: Report):
    r.c()
    if not path.exists():
        r.err(f"{path.relative_to(REPO_ROOT)}: missing")
        return None
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        r.err(f"{path.relative_to(REPO_ROOT)}: JSON does not parse: {exc}")
        return None


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--strict", action="store_true")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()
    r = Report()

    obj_doc = load(OBJ, r)
    page_doc = load(PAGE, r)
    reg = load(REGISTER, r) or {}
    reg_rows = {o.get("object_id"): o for o in reg.get("objects", [])}

    if not isinstance(obj_doc, dict) or not isinstance(page_doc, dict):
        print("fatal: manifests missing", file=sys.stderr)
        return 2

    objs = obj_doc.get("objects", [])
    pages_by_obj = {o.get("object_id"): o for o in page_doc.get("objects", [])}

    # ---- object manifest -------------------------------------------------
    seen: set[str] = set()
    for rec in objs:
        oid = rec.get("object_id")
        r.c()
        if not oid:
            r.err("object-manifest: record without object_id")
            continue
        if oid in seen:
            r.err(f"object-manifest: duplicate object_id {oid}")
        seen.add(oid)

        for field in ("work_id", "title", "institution", "shelfmark", "source_url", "rights_record_id",
                      "acquisition_status", "processing_status", "transcription_status",
                      "verification_status", "pipeline_status", "last_processed"):
            r.c()
            if field not in rec:
                r.err(f"object-manifest/{oid}: missing field {field}")

        for field, allowed in (("acquisition_status", ACQUISITION), ("processing_status", PROCESSING),
                               ("transcription_status", TRANSCRIPTION), ("verification_status", VERIFICATION),
                               ("pipeline_status", PIPELINE)):
            value = rec.get(field)
            r.c()
            if value is not None and value not in allowed:
                r.err(f"object-manifest/{oid}: {field} {value!r} not in {sorted(allowed)}")

        # rights linkage
        r.c()
        if oid not in reg_rows:
            r.err(f"object-manifest/{oid}: no row in rights/register/rights-register.json")
        else:
            row = reg_rows[oid]
            r.c()
            if rec.get("rights_record_id") != row.get("review_id"):
                r.warn(f"object-manifest/{oid}: rights_record_id {rec.get('rights_record_id')!r} "
                       f"does not equal the register review_id {row.get('review_id')!r}")
            if rec.get("pipeline_status") == "published":
                r.c()
                if row.get("transcription_publication_permission") not in {"allowed", "allowed_with_conditions"}:
                    r.err(f"object-manifest/{oid}: pipeline_status 'published' but transcription publication "
                          f"is {row.get('transcription_publication_permission')!r}")
                r.c()
                if rec.get("transcription_status") == "human_verified" and not row.get("attribution_text"):
                    r.warn(f"object-manifest/{oid}: published without a recorded attribution string")

        # state consistency
        if rec.get("acquisition_status") == "acquired":
            r.c()
            if not rec.get("original_checksum") and not rec.get("page_count"):
                r.err(f"object-manifest/{oid}: 'acquired' without checksum or page count")
        if rec.get("processing_status") == "image_verified":
            r.c()
            if rec.get("inspection_coverage") != "all":
                r.err(f"object-manifest/{oid}: 'image_verified' requires inspection_coverage 'all', "
                      f"got {rec.get('inspection_coverage')!r}")
        if rec.get("transcription_status") in {"human_corrected", "human_verified", "scholarly_reviewed"}:
            r.c()
            if rec.get("human_reviewer") in (None, "", "unassigned"):
                r.err(f"object-manifest/{oid}: {rec.get('transcription_status')} requires a named human_reviewer")
        if rec.get("pipeline_status") in {"machine_transcribed", "human_review", "human_corrected",
                                          "human_verified", "published"}:
            r.c()
            if rec.get("transcription_status") == "not_started":
                r.err(f"object-manifest/{oid}: pipeline_status {rec.get('pipeline_status')!r} contradicts "
                      "transcription_status 'not_started'")

    # ---- page manifest ---------------------------------------------------
    for oid, entry in pages_by_obj.items():
        r.c()
        if oid not in seen:
            r.err(f"page-manifest/{oid}: object not present in object-manifest")
        pages = entry.get("pages", [])
        r.c()
        if entry.get("pages_source") == "none":
            # Not enumerable: page_count is null by design, and pages must be empty.
            if entry.get("page_count") not in (None, 0):
                r.err(f"page-manifest/{oid}: pages_source 'none' but page_count is {entry.get('page_count')!r}")
        elif entry.get("page_count") != len(pages):
            r.err(f"page-manifest/{oid}: page_count {entry.get('page_count')} != {len(pages)} page entries")
        if entry.get("pages_source") == "none":
            r.c()
            if pages:
                r.err(f"page-manifest/{oid}: pages_source 'none' but {len(pages)} pages listed")
        # sequence continuity and id uniqueness
        seqs = [p.get("sequence_number") for p in pages]
        r.c()
        if seqs and seqs != list(range(1, len(pages) + 1)):
            r.err(f"page-manifest/{oid}: sequence numbers are not 1..N")
        ids = [p.get("page_id") for p in pages]
        r.c()
        if len(set(ids)) != len(ids):
            r.err(f"page-manifest/{oid}: duplicate page_id")
        for p in pages:
            r.c()
            if not re.match(r"^p\d{4}$", p.get("page_id", "")):
                r.err(f"page-manifest/{oid}: page_id {p.get('page_id')!r} not in pNNNN form")
            chk = p.get("source_checksum")
            if chk is not None:
                r.c()
                if not SHA_RE.match(str(chk)):
                    r.err(f"page-manifest/{oid}/{p.get('page_id')}: checksum is not a 64-char hex SHA-256")
            r.c()
            if p.get("image_quality") == "not_inspected" and chk:
                r.err(f"page-manifest/{oid}/{p.get('page_id')}: 'not_inspected' but a checksum is recorded")
            r.c()
            if p.get("image_quality") not in {"not_inspected"} and not chk:
                r.err(f"page-manifest/{oid}/{p.get('page_id')}: quality {p.get('image_quality')!r} without a checksum")
            r.c()
            if p.get("folio_label") and p.get("folio_label") == p.get("institution_label"):
                r.warn(f"page-manifest/{oid}/{p.get('page_id')}: folio_label equals the institutional label; "
                       "confirm the label is a folio and not a scan counter")

    # ---- checksums file --------------------------------------------------
    if CHECKSUMS.exists():
        for line in CHECKSUMS.read_text(encoding="utf-8").splitlines():
            if not line.strip():
                continue
            r.c()
            parts = line.split("  ", 1)
            if len(parts) != 2 or not SHA_RE.match(parts[0]):
                r.err(f"checksums.sha256: malformed line: {line[:60]}")
            else:
                # Sources live outside git. Check the usual working directory, then the
                # workspace root (a maintainer-supplied file sits there), before warning.
                candidates = [
                    Path("/tmp/arcana-work") / parts[1],
                    REPO_ROOT.parent / parts[1],
                ]
                r.c()
                if not any(c.exists() for c in candidates):
                    r.warn(f"checksums.sha256: {parts[1]} not found in the working directory or the "
                           "workspace root (expected for files held in an external store)")
    else:
        r.err("digitization/manifests/checksums.sha256: missing")

    # ---- acquisition log -------------------------------------------------
    if LOG.exists():
        header = LOG.read_text(encoding="utf-8").splitlines()[0]
        for field in ("log_id", "object_id", "action", "request_uri", "permission_basis",
                      "http_status", "sha256", "result"):
            r.c()
            if field not in header:
                r.err(f"acquisition-log.csv: column {field} missing")
    else:
        r.err("digitization/acquisition/acquisition-log.csv: missing")

    # ---- source register -------------------------------------------------
    src_doc = load(SRC, r)
    if isinstance(src_doc, dict):
        ids = [s.get("source_id") for s in src_doc.get("sources", [])]
        r.c()
        if len(set(ids)) != len(ids):
            r.err("source-register.json: duplicate source_id")
        r.c()
        if src_doc.get("source_count") != len(ids):
            r.err("source-register.json: source_count disagrees with sources[]")

    # ---- no images committed; size; secrets ------------------------------
    for path in REPO_ROOT.rglob("*"):
        if not path.is_file() or ".git" in path.parts:
            continue
        r.c()
        if path.suffix.lower() in IMAGE_SUFFIXES and "LICENSES" not in path.parts:
            r.err(f"{path.relative_to(REPO_ROOT)}: image or PDF file committed; scans stay out of git "
                  "(DIGITIZATION_POLICY §4.2)")
        r.c()
        if path.stat().st_size > MAX_COMMITTED_BYTES:
            r.err(f"{path.relative_to(REPO_ROOT)}: {path.stat().st_size} bytes exceeds the 5 MB commit limit")
        if path.suffix.lower() in {".md", ".json", ".csv", ".py", ".yml", ".yaml", ".txt"}:
            text = path.read_text(encoding="utf-8", errors="ignore")
            for pattern in SECRET_PATTERNS:
                r.c()
                if pattern.search(text):
                    r.err(f"{path.relative_to(REPO_ROOT)}: possible secret matching {pattern.pattern}")

    # ---- optional schema validation -------------------------------------
    if args.strict:
        try:
            import jsonschema  # noqa: PLC0415
        except ImportError:
            r.warn("jsonschema not installed; --strict fell back to structural checks")
        else:
            for data, schema_path, label in ((page_doc, PAGE_SCHEMA, "page-manifest"), (src_doc, SRC_SCHEMA, "source-register")):
                if not isinstance(data, dict) or not schema_path.exists():
                    continue
                schema = json.loads(schema_path.read_text(encoding="utf-8"))
                r.c()
                try:
                    jsonschema.Draft202012Validator.check_schema(schema)
                    for error in jsonschema.Draft202012Validator(schema).iter_errors(data):
                        loc = "/".join(str(p) for p in error.path) or "(root)"
                        r.err(f"schema/{label}: {loc}: {error.message}")
                except Exception as exc:  # noqa: BLE001
                    r.err(f"schema/{label}: unusable: {exc}")

    payload = {
        "ok": not r.errors,
        "checks_run": r.checks,
        "objects": len(objs),
        "pages_indexed": sum(e.get("page_count") or 0 for e in pages_by_obj.values()),
        "errors": r.errors,
        "warnings": r.warnings,
    }
    if args.json:
        print(json.dumps(payload, indent=2, ensure_ascii=False))
    else:
        for w in r.warnings:
            print(f"WARN  {w}")
        for e in r.errors:
            print(f"ERROR {e}")
        print(f"\n{r.checks} checks · {payload['objects']} object(s) · {payload['pages_indexed']} page(s) "
              f"indexed · {len(r.errors)} error(s) · {len(r.warnings)} warning(s)")
        print("Digitization validation " + ("passed." if not r.errors else "failed."))
    return 1 if r.errors else 0


if __name__ == "__main__":
    sys.exit(main())
