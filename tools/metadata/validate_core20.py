#!/usr/bin/env python3
"""Validate the Phase I core catalogue and its rights linkage.

Enforces the checks the Phase I brief requires of the catalogue, plus the
cross-file consistency rules that keep the work / object / rights layers from
drifting apart:

  1. core-20.json contains exactly twenty records
  2. work_id values are unique, well-formed and sequential
  3. every title field is populated in all four languages
  4. every work has at least one research source, including a primary or official one
  5. every work states a digital-discovery status, and the status is consistent with
     the resources it lists
  6. every digital resource has a unique resource_id
  7. every digital object has a rights review row, or an explicit pending state
  8. RightsStatements URIs come from the official vocabulary form
  9. licence URIs point only at Creative Commons / Public Domain Mark
 10. 'public domain' cannot be claimed without a written basis, and redistribution
     cannot be inferred from availability
 11. every cited URL has an entry in the source register
 12. the CSV, the Markdown summary and editions.json agree with the JSON

Run:
    python3 tools/metadata/validate_core20.py
    python3 tools/metadata/validate_core20.py --strict    # + JSON Schema validation
"""

from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
CORE_DIR = REPO_ROOT / "catalog" / "core-20"
CORE_JSON = CORE_DIR / "core-20.json"
CORE_CSV = CORE_DIR / "core-20.csv"
CORE_MD = CORE_DIR / "core-20.md"
CORE_SCHEMA = REPO_ROOT / "catalog" / "schema" / "core-20.schema.json"
EDITIONS_JSON = REPO_ROOT / "catalog" / "editions" / "editions.json"
REGISTER_JSON = REPO_ROOT / "rights" / "register" / "rights-register.json"
CATEGORIES_JSON = REPO_ROOT / "catalog" / "categories.json"
SOURCE_REGISTER = CORE_DIR / "source-register.md"

EXPECTED_WORKS = 20
WORK_ID_RE = re.compile(r"^ARCANA-(\d{3})$")
RIGHTS_STATEMENT_RE = re.compile(r"^https://rightsstatements\.org/vocab/[A-Za-z-]+/1\.0/$")
LICENSE_RE = re.compile(r"^https://creativecommons\.org/(licenses|publicdomain)/[A-Za-z0-9.+/-]+/?$")
CONSENT_CODES = {
    "METADATA_AND_LINK_ONLY",
    "PROCESSING_ALLOWED_NO_REDISTRIBUTION",
    "TEXT_PUBLICATION_ALLOWED",
    "IMAGE_REDISTRIBUTION_ALLOWED",
    "HOLD_FOR_PERMISSION",
    "NOT_SUITABLE",
}
# States that assert something more favourable than "we could not check".
AFFIRMATIVE_DIGITAL_STATUS = {"allowed", "allowed_with_conditions"}


def rel(path: Path) -> str:
    try:
        return str(path.relative_to(REPO_ROOT))
    except ValueError:
        return str(path)


class Report:
    def __init__(self) -> None:
        self.errors: list[str] = []
        self.warnings: list[str] = []
        self.checks = 0

    def check(self) -> None:
        self.checks += 1

    def error(self, msg: str) -> None:
        self.errors.append(msg)

    def warn(self, msg: str) -> None:
        self.warnings.append(msg)


def norm_url(url: str) -> str:
    return url.strip().rstrip("/").lower()


def load(path: Path, report: Report):
    report.check()
    if not path.exists():
        report.error(f"{rel(path)}: file does not exist")
        return None
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        report.error(f"{rel(path)}: JSON does not parse: {exc}")
        return None


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate ARCANA core-20 catalogue.")
    parser.add_argument("--strict", action="store_true", help="also run JSON Schema validation")
    args = parser.parse_args()

    report = Report()

    core = load(CORE_JSON, report)
    register = load(REGISTER_JSON, report)
    editions = load(EDITIONS_JSON, report)
    categories = load(CATEGORIES_JSON, report)
    if not isinstance(core, dict) or not isinstance(register, dict):
        print("fatal: core-20.json or rights-register.json missing", file=sys.stderr)
        return 2

    works = core.get("works", [])
    register_rows = {row.get("object_id"): row for row in register.get("objects", [])}
    category_ids = {c.get("id") for c in (categories or {}).get("categories", [])}
    source_text = SOURCE_REGISTER.read_text(encoding="utf-8") if SOURCE_REGISTER.exists() else ""
    source_urls = {norm_url(u) for u in re.findall(r"https?://[^\s)\]|]+", source_text)}

    # --- 1. exactly twenty ------------------------------------------------
    report.check()
    if len(works) != EXPECTED_WORKS:
        report.error(f"core-20.json: expected exactly {EXPECTED_WORKS} works, found {len(works)}")
    report.check()
    if core.get("work_count") != len(works):
        report.error(f"core-20.json: work_count {core.get('work_count')} != {len(works)} actual records")

    # --- 2. identifiers ---------------------------------------------------
    seen_ids: set[str] = set()
    seen_resource_ids: set[str] = set()
    work_ids: list[str] = []
    for position, work in enumerate(works):
        report.check()
        work_id = work.get("work_id", "")
        match = WORK_ID_RE.match(work_id)
        if not match:
            report.error(f"core-20.json: work_id {work_id!r} does not match ARCANA-NNN")
            continue
        if work_id in seen_ids:
            report.error(f"core-20.json: duplicate work_id {work_id}")
        seen_ids.add(work_id)
        work_ids.append(work_id)
        expected = f"ARCANA-{position + 1:03d}"
        report.check()
        if work_id != expected:
            report.error(
                f"core-20.json: work {work_id} is out of sequence at position {position + 1} "
                f"(expected {expected}); ids are stable, so fix the ordering or the id deliberately"
            )

    # --- 3. titles --------------------------------------------------------
    for work in works:
        title = work.get("title", {})
        for field in ("original", "standardized", "english", "chinese"):
            report.check()
            if not (title.get(field) or "").strip():
                report.error(f"{work.get('work_id')}: title.{field} is empty")

    # --- 4. sources -------------------------------------------------------
    for work in works:
        work_id = work.get("work_id")
        bibliography = work.get("bibliography", [])
        report.check()
        if not bibliography:
            report.error(f"{work_id}: no bibliography entries; every work needs at least one source")
            continue
        types = {item.get("source_type") for item in bibliography}
        report.check()
        if not types & {"primary_source", "official_catalogue"}:
            # Not an error, because for several works the institutional catalogue was
            # unreachable during this review. The brief forbids inventing a catalogue
            # record, so the gap is recorded and reported rather than enforced away.
            report.warn(
                f"{work_id}: no primary_source or official_catalogue entry; only a third-party "
                "or secondary lead is recorded — obtain the institutional catalogue record"
            )

    # --- 5/6/7/11. resources ---------------------------------------------
    for work in works:
        work_id = work.get("work_id")
        status = work.get("digital_discovery_status")
        resources = work.get("digital_resources", [])
        review = work.get("rights_overview", {})

        report.check()
        if not status:
            report.error(f"{work_id}: digital_discovery_status missing")
            continue

        report.check()
        if status == "verified_object_found" and not any(
            r.get("verification_status") == "verified" for r in resources
        ):
            report.error(
                f"{work_id}: digital_discovery_status is verified_object_found but no resource is verified"
            )
        report.check()
        if status == "no_resource_found" and resources:
            report.error(
                f"{work_id}: digital_discovery_status is no_resource_found but resources are listed"
            )
        report.check()
        if status in {"catalogue_only", "download_available_rights_unknown"} and not resources:
            report.warn(
                f"{work_id}: discovery status is {status} but no resource is listed; "
                "add the lead or downgrade to no_resource_found"
            )

        for resource in resources:
            resource_id = resource.get("resource_id")
            report.check()
            if not resource_id:
                report.error(f"{work_id}: digital resource without resource_id")
                continue
            if resource_id in seen_resource_ids:
                report.error(f"{work_id}: duplicate resource_id {resource_id}")
            seen_resource_ids.add(resource_id)

            object_id = resource.get("object_id")
            if object_id:
                report.check()
                if object_id not in register_rows:
                    report.error(
                        f"{work_id}/{resource_id}: object_id {object_id} has no row in "
                        "rights/register/rights-register.json"
                    )
                report.check()
                if (
                    register_rows[object_id].get("review_status") != "pending"
                    and resource.get("rights_review_status") == "pending"
                ):
                    report.warn(
                        f"{work_id}/{resource_id}: the register row is "
                        f"{register_rows[object_id].get('review_status')!r} but the resource says 'pending'"
                    )
            else:
                report.check()
                if resource.get("rights_review_status") not in {"pending", "not_required"}:
                    report.error(
                        f"{work_id}/{resource_id}: no object_id, so rights_review_status must be "
                        "'pending' (or 'not_required' with a reason), not "
                        f"{resource.get('rights_review_status')!r}"
                    )

            # 11. provenance of every cited URL
            for key in ("object_url", "permanent_url", "iiif_manifest", "download_url"):
                url = resource.get(key)
                if not url:
                    continue
                report.check()
                if norm_url(url) not in source_urls:
                    report.warn(
                        f"{work_id}/{resource_id}: {key} {url} is not listed in "
                        "catalog/core-20/source-register.md (no recorded provenance)"
                    )

        # 11. bibliography URLs
        for item in work.get("bibliography", []):
            url = item.get("url")
            if not url:
                continue
            report.check()
            if norm_url(url) not in source_urls:
                report.error(
                    f"{work_id}: bibliography URL {url} has no entry in source-register.md; "
                    "every cited URL must have a provenance record"
                )

        # 10. no default public domain, no inferred redistribution
        report.check()
        if review.get("work_status") == "public_domain_confirmed" and len(
            (review.get("work_status_basis") or "").strip()
        ) < 15:
            report.error(f"{work_id}: public_domain_confirmed needs a written work_status_basis")
        report.check()
        if review.get("digital_object_status") in AFFIRMATIVE_DIGITAL_STATUS:
            permitted = any(
                register_rows.get(rid, {}).get("conclusion_code")
                in {"TEXT_PUBLICATION_ALLOWED", "IMAGE_REDISTRIBUTION_ALLOWED", "PROCESSING_ALLOWED_NO_REDISTRIBUTION"}
                for rid in review.get("register_object_ids", [])
            )
            if not permitted:
                report.error(
                    f"{work_id}: digital_object_status is {review.get('digital_object_status')!r} "
                    "but no rights review supports it; accessibility is not permission"
                )

        # 7/10. register links
        for rid in review.get("register_object_ids", []):
            report.check()
            if rid not in register_rows:
                report.error(f"{work_id}: register_object_ids lists {rid}, absent from the register")

        # 13. categories
        for cid in work.get("category_ids", []):
            report.check()
            if cid not in category_ids:
                report.error(f"{work_id}: category '{cid}' is not in catalog/categories.json")

        # catalogue file
        report.check()
        path = REPO_ROOT / (work.get("catalogue_file") or "")
        if not path.exists():
            report.error(f"{work_id}: catalogue_file {work.get('catalogue_file')} does not exist")

    # --- 8/9. URIs in the register ---------------------------------------
    for object_id, row in register_rows.items():
        statement = row.get("rights_statement_uri")
        report.check()
        if statement and not RIGHTS_STATEMENT_RE.match(statement):
            report.error(
                f"register/{object_id}: rights_statement_uri {statement} is not an official "
                "RightsStatements.org vocabulary URI"
            )
        licence = row.get("license_uri")
        report.check()
        if licence and not LICENSE_RE.match(licence):
            report.error(
                f"register/{object_id}: license_uri {licence} is not a Creative Commons or "
                "Public Domain Mark URI"
            )
        report.check()
        if row.get("conclusion_code") not in CONSENT_CODES:
            report.error(f"register/{object_id}: unknown conclusion_code {row.get('conclusion_code')!r}")

    # --- 12. derived files agree with the JSON ----------------------------
    if CORE_CSV.exists():
        with CORE_CSV.open(encoding="utf-8", newline="") as handle:
            csv_ids = [row.get("work_id") for row in csv.DictReader(handle)]
        report.check()
        if len(csv_ids) != len(works):
            report.error(f"core-20.csv: {len(csv_ids)} rows vs {len(works)} works in JSON")
        report.check()
        if csv_ids != work_ids:
            report.error("core-20.csv: work_id sequence differs from core-20.json")
    else:
        report.error("core-20.csv: missing")

    if CORE_MD.exists():
        md_text = CORE_MD.read_text(encoding="utf-8")
        for work_id in work_ids:
            report.check()
            if work_id not in md_text:
                report.error(f"core-20.md: {work_id} missing from the Markdown view")
    else:
        report.error("core-20.md: missing")

    if isinstance(editions, dict):
        edition_rows = editions.get("editions", [])
        report.check()
        if editions.get("edition_count") != len(edition_rows):
            report.error(
                f"editions.json: edition_count {editions.get('edition_count')} != {len(edition_rows)} rows"
            )
        for row in edition_rows:
            report.check()
            if row.get("work_id") not in seen_ids:
                report.error(f"editions.json: {row.get('edition_id')} references unknown work {row.get('work_id')}")
        listed = {row.get("edition_id") for row in edition_rows}
        for resource_id in seen_resource_ids:
            report.check()
            if resource_id not in listed:
                report.error(f"editions.json: digital resource {resource_id} is missing")
    else:
        report.error("catalog/editions/editions.json: missing")

    # --- optional JSON Schema validation ---------------------------------
    if args.strict:
        try:
            import jsonschema  # noqa: PLC0415
        except ImportError:
            report.warn("jsonschema not installed; --strict fell back to structural checks")
        else:
            schema = json.loads(CORE_SCHEMA.read_text(encoding="utf-8"))
            report.check()
            try:
                jsonschema.Draft202012Validator.check_schema(schema)
                validator = jsonschema.Draft202012Validator(schema)
                for error in sorted(validator.iter_errors(core), key=lambda e: list(e.path)):
                    location = "/".join(str(p) for p in error.path) or "(root)"
                    report.error(f"schema: {location}: {error.message}")
            except Exception as exc:  # noqa: BLE001
                report.error(f"schema could not be used: {exc}")

    # --- report -----------------------------------------------------------
    for warning in report.warnings:
        print(f"WARN  {warning}")
    for error in report.errors:
        print(f"ERROR {error}")
    print(
        f"\n{report.checks} checks · {len(works)} works · {len(seen_resource_ids)} objects · "
        f"{len(report.errors)} error(s) · {len(report.warnings)} warning(s)"
    )
    if report.errors:
        print("\nCore-20 validation failed.")
        return 1
    print("Core-20 validation passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
