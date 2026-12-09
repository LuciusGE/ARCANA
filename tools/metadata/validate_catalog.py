#!/usr/bin/env python3
"""ARCANA catalogue validator.

Validates the repository's machine-readable data against the policies in
RIGHTS_POLICY.md, DATA_POLICY.md and AI_POLICY.md.

Design constraints, deliberately:

* The core checks use only the Python standard library. CI and contributors must
  be able to run this without installing anything.
* ``--strict`` adds full JSON Schema validation if ``jsonschema`` is available.
  CI installs it; a laptop does not have to.
* The validator never invents a rule that is not written down in a policy
  document. Every error message names the rule or the field it enforces.

Usage:
    python3 tools/metadata/validate_catalog.py
    python3 tools/metadata/validate_catalog.py --strict
    python3 tools/metadata/validate_catalog.py --json

Exit codes:
    0  no errors (warnings may still be present)
    1  one or more errors
    2  the validator could not run (missing files, unreadable schema)
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]

MANUSCRIPTS_DIR = REPO_ROOT / "manuscripts"
CATALOG_DIR = REPO_ROOT / "catalog"
SCHEMA_DIR = CATALOG_DIR / "schema"

CATALOG_FILE = CATALOG_DIR / "catalog.json"
CATEGORIES_FILE = CATALOG_DIR / "categories.json"
LANGUAGES_FILE = CATALOG_DIR / "languages.json"
MANUSCRIPT_SCHEMA = SCHEMA_DIR / "manuscript.schema.json"

IMAGE_SUFFIXES = {".tif", ".tiff", ".jpg", ".jpeg", ".png", ".pdf", ".jp2"}
SECRET_FILENAMES = {".env", "secrets.json", "credentials.json", "id_rsa", "id_ed25519"}
SECRET_SUFFIXES = {".pem", ".key", ".p12", ".pfx"}

DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")

# Markers that rights.md must contain, per RIGHTS_POLICY.md sections 2 and 6.
RIGHTS_REQUIRED_MARKERS = [
    "Rights review record",
    "Original work",
    "Digital surrogate",
    "Modern edition",
    "Modern translation",
    "Database",
    "Images",
    "AI-assisted output",
    "Open questions",
    "Attribution",
]

# Fields the index must agree on with the record it points to.
INDEX_FIELD_PAIRS = [
    "title",
    "institution",
    "shelfmark",
    "rights_status",
    "transcription_status",
    "translation_status",
    "last_verified",
]


class Report:
    """Collects errors and warnings so one run reports everything it finds."""

    def __init__(self) -> None:
        self.errors: list[dict] = []
        self.warnings: list[dict] = []
        self.checks_run = 0

    def error(self, code: str, where: str, message: str) -> None:
        self.errors.append({"code": code, "where": where, "message": message})

    def warn(self, code: str, where: str, message: str) -> None:
        self.warnings.append({"code": code, "where": where, "message": message})

    def check(self) -> None:
        self.checks_run += 1


def load_json(path: Path, report: Report) -> dict | list | None:
    """Load a JSON file, recording a parse error instead of raising."""
    report.check()
    try:
        with path.open(encoding="utf-8") as handle:
            return json.load(handle)
    except FileNotFoundError:
        report.error("file-missing", rel(path), "file does not exist")
    except json.JSONDecodeError as exc:
        report.error(
            "json-invalid",
            rel(path),
            f"JSON does not parse: {exc.msg} (line {exc.lineno}, column {exc.colno})",
        )
    except OSError as exc:
        report.error("file-unreadable", rel(path), f"cannot read file: {exc}")
    return None


def rel(path: Path) -> str:
    try:
        return str(path.relative_to(REPO_ROOT))
    except ValueError:
        return str(path)


def iter_json_files() -> list[Path]:
    """Every JSON file in the repository, ignoring tooling and VCS clutter."""
    skip_dirs = {".git", "node_modules", ".venv", "venv", "__pycache__", ".pytest_cache"}
    found: list[Path] = []
    for path in REPO_ROOT.rglob("*.json"):
        if any(part in skip_dirs for part in path.parts):
            continue
        found.append(path)
    return sorted(found)


def get_enum(schema: dict, path: tuple[str, ...]) -> list | None:
    """Return the enum at a property path in a schema, if the schema defines one."""
    node = schema
    for key in path:
        properties = node.get("properties") if isinstance(node, dict) else None
        if not properties or key not in properties:
            return None
        node = properties[key]
    enum = node.get("enum") if isinstance(node, dict) else None
    return enum if isinstance(enum, list) else None


def get_required(schema: dict) -> list[str]:
    required = schema.get("required")
    return list(required) if isinstance(required, list) else []


def check_iso_date(value: str, where: str, field: str, report: Report) -> None:
    report.check()
    if not isinstance(value, str) or not DATE_RE.match(value):
        report.error("date-format", where, f"{field} must be a YYYY-MM-DD string, got {value!r}")


def validate_manuscript(
    entry: dict,
    folder: Path,
    schema: dict,
    category_ids: set[str],
    language_codes: set[str],
    script_codes: set[str],
    report: Report,
) -> None:
    """Structural validation of one metadata.json, mirroring the schema in code."""
    where = rel(folder / "metadata.json")

    # 1. Required fields, taken from the schema so the two cannot diverge.
    for field in get_required(schema):
        report.check()
        if field not in entry:
            report.error("field-required", where, f"required field '{field}' is missing")

    # 2. Identifier conventions (DATA_POLICY.md section 2.1).
    manuscript_id = entry.get("id")
    if isinstance(manuscript_id, str):
        report.check()
        if folder.name != manuscript_id:
            report.error(
                "id-folder-mismatch",
                where,
                f"id '{manuscript_id}' does not match folder name '{folder.name}' "
                "(DATA_POLICY.md 2.1: ids are immutable and equal the folder name)",
            )
        if not re.match(r"^[a-z0-9]+(-[a-z0-9]+)+$", manuscript_id):
            report.error(
                "id-format",
                where,
                f"id '{manuscript_id}' must be lowercase ASCII words joined by single hyphens",
            )

    # 3. Enumerations, read from the schema.
    enum_fields = {
        ("document_type",),
        ("rights_status",),
        ("transcription_status",),
        ("translation_status",),
        ("digital_object_rights", "status"),
        ("digital_object_rights", "reuse"),
        ("verification", "level"),
    }
    for path in enum_fields:
        node = entry
        for key in path:
            node = node.get(key) if isinstance(node, dict) else None
        if node is None:
            continue
        allowed = get_enum(schema, path)
        if allowed is None:
            continue
        report.check()
        if node not in allowed:
            report.error(
                "enum-invalid",
                where,
                f"{'.'.join(path)} = {node!r} is not one of {allowed}",
            )

    # 4. Categories and vocabulary codes must exist in the controlled lists.
    for category in entry.get("categories") or []:
        report.check()
        if category not in category_ids:
            report.error(
                "category-unknown",
                where,
                f"category '{category}' is not defined in catalog/categories.json",
            )
    for field, vocabulary in (("language", language_codes), ("script", script_codes)):
        for code in entry.get(field) or []:
            report.check()
            if code not in vocabulary:
                report.error(
                    "vocabulary-unknown",
                    where,
                    f"{field} code '{code}' is not defined in catalog/languages.json",
                )

    # 5. Dating consistency. Two datings in one record that disagree are worse
    #    than one uncertain dating (DATA_POLICY.md section 6).
    manuscript_date = entry.get("date") or {}
    earliest = manuscript_date.get("earliest_year") if isinstance(manuscript_date, dict) else None
    latest = manuscript_date.get("latest_year") if isinstance(manuscript_date, dict) else None
    date_range = entry.get("date_range")
    report.check()
    if isinstance(earliest, int) and isinstance(latest, int) and latest < earliest:
        report.error("date-order", where, f"date.latest_year ({latest}) precedes date.earliest_year ({earliest})")
    if isinstance(date_range, list) and len(date_range) == 2 and (earliest is not None or latest is not None):
        report.check()
        if date_range != [earliest, latest]:
            report.error(
                "date-range-mismatch",
                where,
                f"date_range {date_range} disagrees with date bounds [{earliest}, {latest}]",
            )

    # 6. A report that knows it is unverified must say what is unverified.
    verification = entry.get("verification") or {}
    if isinstance(verification, dict):
        report.check()
        if verification.get("level") == "reported" and not verification.get("pending"):
            report.error(
                "verification-pending-missing",
                where,
                "verification.level is 'reported' but verification.pending is empty; "
                "a reported record must name the fields it has not verified (DATA_POLICY.md 4)",
            )
        if isinstance(verification.get("verified_on"), str):
            check_iso_date(verification["verified_on"], where, "verification.verified_on", report)

    # 7. Status fields must not outrun what exists on disk.
    transcription_status = entry.get("transcription_status")
    if transcription_status == "not-started":
        report.check()
        if entry.get("transcription_languages"):
            report.error(
                "status-outruns-work",
                where,
                "transcription_status is 'not-started' but transcription_languages is not empty",
            )
    translation_status = entry.get("translation_status")
    if translation_status == "not-started":
        report.check()
        if entry.get("translation_languages"):
            report.error(
                "status-outruns-work",
                where,
                "translation_status is 'not-started' but translation_languages is not empty",
            )

    # 8. AI disclosure: a stage without provenance is a defect (AI_POLICY.md 2).
    ai = entry.get("ai_assistance") or {}
    if isinstance(ai, dict) and ai.get("used"):
        report.check()
        if not ai.get("stages"):
            report.error(
                "ai-disclosure-incomplete",
                where,
                "ai_assistance.used is true but no stages are recorded (AI_POLICY.md 2.1)",
            )
        for index, stage in enumerate(ai.get("stages") or []):
            for field in ("stage", "model", "version", "date", "purpose", "human_review"):
                report.check()
                if not stage.get(field):
                    report.error(
                        "ai-stage-incomplete",
                        where,
                        f"ai_assistance.stages[{index}] is missing '{field}'",
                    )

    # 9. last_verified must be a date, and must not precede the evidence it claims.
    if isinstance(entry.get("last_verified"), str):
        check_iso_date(entry["last_verified"], where, "last_verified", report)
        verified_on = verification.get("verified_on") if isinstance(verification, dict) else None
        if isinstance(verified_on, str) and DATE_RE.match(verified_on):
            report.check()
            if entry["last_verified"] < verified_on:
                report.warn(
                    "last-verified-earlier",
                    where,
                    f"last_verified ({entry['last_verified']}) precedes "
                    f"verification.verified_on ({verified_on})",
                )

    # 10. rights.md must exist and carry the required structure.
    rights_path = folder / "rights.md"
    report.check()
    if not rights_path.exists():
        report.error(
            "rights-md-missing",
            rel(rights_path),
            "every manuscript record needs a rights.md (RIGHTS_POLICY.md section 6)",
        )
    else:
        text = rights_path.read_text(encoding="utf-8", errors="replace")
        for marker in RIGHTS_REQUIRED_MARKERS:
            report.check()
            if marker.lower() not in text.lower():
                report.error(
                    "rights-md-incomplete",
                    rel(rights_path),
                    f"rights.md does not address '{marker}' (RIGHTS_POLICY.md sections 2 and 6)",
                )

    # 11. Images must not be committed while redistribution rights are unresolved
    #     (RIGHTS_POLICY.md rule 4).
    digital_rights = entry.get("digital_object_rights") or {}
    reuse = digital_rights.get("reuse") if isinstance(digital_rights, dict) else None
    images_dir = folder / "images"
    if images_dir.is_dir() and reuse in {"no", "unknown", None}:
        for image in images_dir.rglob("*"):
            if image.is_file() and image.suffix.lower() in IMAGE_SUFFIXES:
                report.error(
                    "image-without-rights",
                    rel(image),
                    f"image present while digital_object_rights.reuse is {reuse!r}; "
                    "RIGHTS_POLICY.md rule 4 forbids publishing facsimiles while rights are "
                    "unresolved (use a metadata-only record and link to the institution)",
                )

    # 12. A record folder needs its human entry point.
    report.check()
    if not (folder / "README.md").exists():
        report.error("readme-missing", rel(folder / "README.md"), "record folder has no README.md")

    # 13. README and metadata should agree on the identifiers a reader navigates by.
    readme_path = folder / "README.md"
    if readme_path.exists() and isinstance(manuscript_id, str):
        readme = readme_path.read_text(encoding="utf-8", errors="replace")
        report.check()
        if manuscript_id not in readme:
            report.warn(
                "readme-id-missing",
                rel(readme_path),
                f"README.md does not mention the record id '{manuscript_id}'",
            )
        shelfmark = entry.get("shelfmark")
        if isinstance(shelfmark, str) and shelfmark not in readme:
            report.warn(
                "readme-shelfmark-missing",
                rel(readme_path),
                f"README.md does not mention the shelfmark {shelfmark!r}",
            )


def validate_index(records: list[dict], entries_by_id: dict[str, dict], report: Report) -> None:
    """catalog.json is a summary and must agree with the records it summarises."""
    where = rel(CATALOG_FILE)

    seen: set[str] = set()
    for index_entry in records:
        manuscript_id = index_entry.get("id")
        report.check()
        if not isinstance(manuscript_id, str):
            report.error("index-id-invalid", where, f"index entry has no usable id: {index_entry!r}")
            continue
        if manuscript_id in seen:
            report.error("index-id-duplicate", where, f"id '{manuscript_id}' appears more than once")
        seen.add(manuscript_id)

        folder = MANUSCRIPTS_DIR / manuscript_id
        report.check()
        if not folder.is_dir():
            report.error(
                "index-orphan",
                where,
                f"index entry '{manuscript_id}' points at {rel(folder)}, which does not exist",
            )
            continue

        record = entries_by_id.get(manuscript_id)
        if record is None:
            continue

        expected_path = f"manuscripts/{manuscript_id}"
        report.check()
        if index_entry.get("path") != expected_path:
            report.error(
                "index-path-mismatch",
                where,
                f"'{manuscript_id}': path is {index_entry.get('path')!r}, expected {expected_path!r}",
            )

        for field in INDEX_FIELD_PAIRS:
            report.check()
            if index_entry.get(field) != record.get(field):
                report.error(
                    "index-field-mismatch",
                    where,
                    f"'{manuscript_id}': {field} is {index_entry.get(field)!r} in catalog.json "
                    f"but {record.get(field)!r} in metadata.json",
                )

        verification = record.get("verification")
        record_level = verification.get("level") if isinstance(verification, dict) else None
        report.check()
        if index_entry.get("verification_level") != record_level:
            report.error(
                "index-field-mismatch",
                where,
                f"'{manuscript_id}': verification_level is "
                f"{index_entry.get('verification_level')!r} in catalog.json but "
                f"verification.level is {record_level!r} in metadata.json",
            )

        report.check()
        if index_entry.get("categories") != record.get("categories"):
            report.error(
                "index-field-mismatch",
                where,
                f"'{manuscript_id}': categories in catalog.json differ from metadata.json",
            )

    # Every record on disk must be indexed.
    for manuscript_id in entries_by_id:
        report.check()
        if manuscript_id not in seen:
            report.error(
                "index-entry-missing",
                where,
                f"record '{manuscript_id}' exists but is not listed in catalog.json",
            )


def validate_strict(entry: dict, path: Path, schema_path: Path, report: Report) -> None:
    """Optional full JSON Schema validation, when jsonschema is installed."""
    try:
        import jsonschema  # noqa: PLC0415 - optional dependency, imported on demand
    except ImportError:
        report.warn(
            "strict-unavailable",
            rel(path),
            "jsonschema is not installed; --strict fell back to structural checks only "
            "(pip install jsonschema)",
        )
        return

    schema = load_json(schema_path, report)
    if schema is None:
        return

    report.check()
    try:
        jsonschema.Draft202012Validator.check_schema(schema)
        validator = jsonschema.Draft202012Validator(schema)
        errors = sorted(validator.iter_errors(entry), key=lambda error: list(error.path))
    except Exception as exc:  # noqa: BLE001 - a broken schema must be reported, not crash
        report.error("schema-invalid", rel(schema_path), f"schema cannot be used: {exc}")
        return

    for error in errors:
        location = "/".join(str(part) for part in error.path) or "(root)"
        report.error("schema-violation", rel(path), f"{location}: {error.message}")


def scan_for_secrets(report: Report) -> None:
    """Cheap guard for the one failure this project could not undo (SECURITY.md 4)."""
    skip_dirs = {".git", "node_modules", ".venv", "venv", "__pycache__"}
    for path in REPO_ROOT.rglob("*"):
        if not path.is_file() or any(part in skip_dirs for part in path.parts):
            continue
        report.check()
        if path.name in SECRET_FILENAMES or path.suffix.lower() in SECRET_SUFFIXES:
            report.error(
                "credential-file",
                rel(path),
                "credential-like file in the repository; secrets are never committed "
                "(SECURITY.md section 4) — revoke the credential first, then remove it",
            )


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate the ARCANA catalogue.")
    parser.add_argument("--strict", action="store_true", help="also run full JSON Schema validation")
    parser.add_argument("--json", action="store_true", help="emit a machine-readable report")
    parser.add_argument("--quiet", action="store_true", help="only print the summary")
    args = parser.parse_args()

    report = Report()

    # --- 1. Every JSON file parses -------------------------------------------
    json_files = iter_json_files()
    for path in json_files:
        load_json(path, report)

    # --- 2. Load the schema and the controlled vocabularies ------------------
    schema = load_json(MANUSCRIPT_SCHEMA, report)
    if not isinstance(schema, dict):
        print("fatal: catalog/schema/manuscript.schema.json is missing or unreadable", file=sys.stderr)
        return 2

    categories_doc = load_json(CATEGORIES_FILE, report)
    category_ids = {
        item.get("id")
        for item in (categories_doc or {}).get("categories", [])
        if isinstance(item, dict) and item.get("id")
    }

    languages_doc = load_json(LANGUAGES_FILE, report) or {}
    language_codes = {item.get("code") for item in languages_doc.get("languages", []) if item.get("code")}
    script_codes = {
        item.get("code_iso15924") for item in languages_doc.get("scripts", []) if item.get("code_iso15924")
    }

    # --- 3. Validate each manuscript record ----------------------------------
    entries_by_id: dict[str, dict] = {}
    if MANUSCRIPTS_DIR.is_dir():
        for folder in sorted(p for p in MANUSCRIPTS_DIR.iterdir() if p.is_dir()):
            metadata_path = folder / "metadata.json"
            report.check()
            if not metadata_path.exists():
                report.error(
                    "metadata-missing",
                    rel(metadata_path),
                    "record folder has no metadata.json (DATA_POLICY.md section 1)",
                )
                continue
            entry = load_json(metadata_path, report)
            if not isinstance(entry, dict):
                continue

            manuscript_id = entry.get("id")
            if isinstance(manuscript_id, str):
                report.check()
                if manuscript_id in entries_by_id:
                    report.error(
                        "id-duplicate",
                        rel(metadata_path),
                        f"id '{manuscript_id}' is already used by another record",
                    )
                entries_by_id[manuscript_id] = entry

            validate_manuscript(
                entry, folder, schema, category_ids, language_codes, script_codes, report
            )

            if args.strict:
                validate_strict(entry, metadata_path, MANUSCRIPT_SCHEMA, report)

    # --- 4. Cross-check the index against the records ------------------------
    catalog_doc = load_json(CATALOG_FILE, report)
    if isinstance(catalog_doc, dict):
        records = catalog_doc.get("records")
        if not isinstance(records, list):
            report.error("catalog-structure", rel(CATALOG_FILE), "'records' must be an array")
        else:
            report.check()
            if catalog_doc.get("record_count") != len(records):
                report.error(
                    "catalog-count-mismatch",
                    rel(CATALOG_FILE),
                    f"record_count is {catalog_doc.get('record_count')!r} but records has {len(records)} entries",
                )
            validate_index(records, entries_by_id, report)

    # --- 5. Secret scan ------------------------------------------------------
    scan_for_secrets(report)

    # --- 6. Report -----------------------------------------------------------
    if args.json:
        print(
            json.dumps(
                {
                    "ok": not report.errors,
                    "checks_run": report.checks_run,
                    "json_files_checked": len(json_files),
                    "records_checked": len(entries_by_id),
                    "errors": report.errors,
                    "warnings": report.warnings,
                },
                indent=2,
                ensure_ascii=False,
            )
        )
    else:
        if not args.quiet:
            for warning in report.warnings:
                print(f"WARN  [{warning['code']}] {warning['where']}: {warning['message']}")
            for error in report.errors:
                print(f"ERROR [{error['code']}] {error['where']}: {error['message']}")
        print(
            f"\n{report.checks_run} checks · {len(json_files)} JSON files · "
            f"{len(entries_by_id)} manuscript record(s) · "
            f"{len(report.errors)} error(s) · {len(report.warnings)} warning(s)"
        )
        if report.errors:
            print("\nValidation failed. See RIGHTS_POLICY.md, DATA_POLICY.md and AI_POLICY.md.")
        else:
            print("Validation passed.")

    return 1 if report.errors else 0


if __name__ == "__main__":
    sys.exit(main())
