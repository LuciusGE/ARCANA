#!/usr/bin/env python3
"""Repository-level checks that are not about manuscript data.

Three small checks that belong in CI but not in the catalogue validator, because
they are about the repository's shape rather than its content:

    --json-syntax       every .json file parses
    --required-files    the files the project's structure promises are present
    --no-root-license   ARCANA has no repository-wide LICENSE, on purpose
    --all               all of the above

Standard library only. Exit code 0 when clean, 1 when a check fails.

Kept as a script rather than inline YAML because a heredoc inside a YAML block
scalar loses its indentation and produces an IndentationError; a script can also
be run locally, which is the point of having it.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]

SKIP_PARTS = {".git", "node_modules", ".venv", "venv", "__pycache__"}

REQUIRED_FILES = [
    "README.md",
    "CONTRIBUTING.md",
    "CODE_OF_CONDUCT.md",
    "GOVERNANCE.md",
    "CHANGELOG.md",
    "RIGHTS_POLICY.md",
    "AI_POLICY.md",
    "DATA_POLICY.md",
    "SECURITY.md",
    "CITATION.cff",
    ".gitignore",
    "LICENSES/README.md",
    "LICENSES/MIT.txt",
    "LICENSES/CC-BY-4.0.txt",
    "LICENSES/CC0-1.0.txt",
    "catalog/catalog.json",
    "catalog/categories.json",
    "catalog/languages.json",
    "catalog/schema/manuscript.schema.json",
    "catalog/schema/edition.schema.json",
    "catalog/schema/rights.schema.json",
    "catalog/schema/core-20.schema.json",
    "catalog/core-20/README.md",
    "catalog/core-20/core-20.json",
    "catalog/core-20/core-20.csv",
    "catalog/core-20/core-20.md",
    "catalog/core-20/source-register.md",
    "catalog/editions/README.md",
    "catalog/editions/editions.json",
    "rights/README.md",
    "rights/RIGHTS_REVIEW_GUIDE.md",
    "rights/RIGHTS_REVIEW_TEMPLATE.md",
    "rights/RIGHTS_DECISION_MATRIX.md",
    "rights/RIGHTS_JURISDICTION_NOTES.md",
    "rights/INSTITUTION_TERMS.md",
    "rights/register/rights-register.json",
    "rights/register/rights-register.csv",
    "rights/register/rights-register.schema.json",
    "rights/reviews/BNF-FR14783.md",
    "rights/reviews/remaining-work-reviews.md",
    "rights/references/official-rights-sources.md",
    "rights/references/rights-glossary.md",
    "research/selection-criteria.md",
    "tools/metadata/validate_core20.py",
    "digitization/README.md",
    "digitization/DIGITIZATION_POLICY.md",
    "digitization/PIPELINE_OVERVIEW.md",
    "digitization/STATUS_DASHBOARD.md",
    "digitization/acquisition/acquisition-protocol.md",
    "digitization/acquisition/source-register.json",
    "digitization/acquisition/source-register.schema.json",
    "digitization/acquisition/acquisition-log.csv",
    "digitization/manifests/object-manifest.json",
    "digitization/manifests/page-manifest.json",
    "digitization/manifests/page-manifest.schema.json",
    "digitization/manifests/checksums.sha256",
    "digitization/models/model-register.json",
    "digitization/models/model-evaluation.md",
    "digitization/quality-control/error-categories.json",
    "digitization/scripts/validate_manifest.py",
    "digitization/scripts/calculate_cer_wer.py",
    "digitization/scripts/validate_tei.py",
    "digitization/scripts/generate_reports.py",
    ".github/workflows/validate-digitization.yml",
    "editorial/README.md",
    "editorial/PHASE4_PLAN.md",
    "editorial/EDITORIAL_POLICY.md",
    "editorial/policies/translation-policy.md",
    "editorial/policies/annotation-policy.md",
    "editorial/policies/collation-policy.md",
    "editorial/policies/terminology-policy.md",
    "editorial/policies/citation-policy.md",
    "editorial/policies/editorial-transparency.md",
    "editorial/policies/quality-control-policy.md",
    "editorial/translation/translation-schema.json",
    "editorial/annotations/annotation-schema.json",
    "editorial/glossary/terms.json",
    "editorial/glossary/terms.schema.json",
    "editorial/knowledge-graph/entities.json",
    "editorial/knowledge-graph/relations.json",
    "editorial/knowledge-graph/concepts.ttl",
    "editorial/references/bibliography.json",
    "editorial/reports/readiness-report.md",
    "editorial/scripts/validate_translation.py",
    "editorial/scripts/generate_editorial_report.py",
    "manuscripts/clavicula-salomonis-bnf14783/translations/zh-Hans/translation-segments.json",
    ".github/workflows/validate-editorial.yml",
    "PROJECT_CHARTER.md",
    "SOURCE_POLICY.md",
    "RESEARCH_POLICY.md",
    "catalog/works/works.json",
    "catalog/works/ARCANA-001/README.md",
    "catalog/works/ARCANA-020/README.md",
    "digital-resources/repositories/repositories.json",
    "digital-resources/digitized-objects/digital-resources.json",
    "digital-resources/search-log-2026-12-10.json",
    "scholarship/publications.json",
    "schemas/work.schema.json",
    "schemas/digital-resource.schema.json",
    "schemas/publication.schema.json",
    "schemas/institution.schema.json",
    "schemas/source.schema.json",
    "sources/sources.json",
    "scholarship/reading-notes/PUB-000001-klaassen.md",
    "scholarship/reading-notes/PUB-000004-boudet.md",
    "scholarship/reading-notes/PUB-000017-broedel.md",
    "scholarship/reading-notes/PUB-000019-boudet-2019.md",
    "scholarship/reading-notes/boudet-hal-corpus-2026-12-10.md",
    "digital-resources/search-log-2026-12-10.json",
    "reports/strategic-transformation-audit.md",
    "scripts/validate_atlas.py",
    "scripts/refresh_all.py",
    ".github/workflows/validate-atlas.yml",
    "tools/metadata/build_core20_outputs.py",
    "documentation/workflow.md",
    "documentation/transcription-guidelines.md",
    "documentation/translation-guidelines.md",
    "documentation/metadata-guidelines.md",
    "documentation/citation-guidelines.md",
    "documentation/quality-control.md",
    "releases/README.md",
    "tools/metadata/validate_catalog.py",
    ".github/PULL_REQUEST_TEMPLATE.md",
    ".github/workflows/validate-metadata.yml",
]

# A root licence would be read as covering the manuscripts and third-party
# facsimiles too. See LICENSES/README.md.
FORBIDDEN_ROOT_LICENSES = ["LICENSE", "LICENSE.md", "LICENSE.txt", "COPYING", "COPYING.md"]


def rel(path: Path) -> str:
    try:
        return str(path.relative_to(REPO_ROOT))
    except ValueError:
        return str(path)


def check_json_syntax() -> list[str]:
    problems: list[str] = []
    checked = 0
    for path in sorted(REPO_ROOT.rglob("*.json")):
        if SKIP_PARTS & set(path.parts):
            continue
        checked += 1
        try:
            json.loads(path.read_text(encoding="utf-8"))
        except Exception as exc:  # noqa: BLE001 - report every failure, not the first
            problems.append(f"{rel(path)}: JSON does not parse: {exc}")
    print(f"JSON syntax: {checked} file(s) checked")
    return problems


def check_required_files() -> list[str]:
    problems = [
        f"{item}: required file is missing" for item in REQUIRED_FILES if not (REPO_ROOT / item).exists()
    ]
    print(f"required files: {len(REQUIRED_FILES) - len(problems)}/{len(REQUIRED_FILES)} present")
    return problems


def check_no_root_license() -> list[str]:
    problems = [
        f"{name}: repository-wide licence file present, but ARCANA uses layered licensing "
        f"(see LICENSES/README.md). Remove it, or change the policy on purpose."
        for name in FORBIDDEN_ROOT_LICENSES
        if (REPO_ROOT / name).exists()
    ]
    print("root licence: none (correct for layered licensing)" if not problems else "root licence: FOUND")
    return problems


def main() -> int:
    parser = argparse.ArgumentParser(description="ARCANA repository-level checks.")
    parser.add_argument("--json-syntax", action="store_true")
    parser.add_argument("--required-files", action="store_true")
    parser.add_argument("--no-root-license", action="store_true")
    parser.add_argument("--all", action="store_true", help="run every check")
    args = parser.parse_args()

    run_all = args.all or not (args.json_syntax or args.required_files or args.no_root_license)

    problems: list[str] = []
    if run_all or args.json_syntax:
        problems += check_json_syntax()
    if run_all or args.required_files:
        problems += check_required_files()
    if run_all or args.no_root_license:
        problems += check_no_root_license()

    if problems:
        for problem in problems:
            print(f"ERROR {problem}")
        print(f"\n{len(problems)} problem(s) found.")
        return 1

    print("\nRepository checks passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
