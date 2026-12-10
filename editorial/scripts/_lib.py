"""Shared helpers for the editorial validators.

Small on purpose: the validators differ in what they check, not in how they load and
report. Standard library only; jsonschema is used when present.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
ED = REPO / "editorial"
CHAPTER = REPO / "manuscripts" / "clavicula-salomonis-bnf14783" / "translations" / "zh-Hans"


class Report:
    def __init__(self, name: str) -> None:
        self.name = name
        self.errors: list[str] = []
        self.warnings: list[str] = []
        self.checks = 0

    def c(self) -> None:
        self.checks += 1

    def err(self, msg: str) -> None:
        self.errors.append(msg)

    def warn(self, msg: str) -> None:
        self.warnings.append(msg)

    def finish(self) -> int:
        for w in self.warnings:
            print(f"WARN  {w}")
        for e in self.errors:
            print(f"ERROR {e}")
        print(f"\n{self.name}: {self.checks} checks · {len(self.errors)} error(s) · {len(self.warnings)} warning(s)")
        print("PASSED" if not self.errors else "FAILED")
        return 1 if self.errors else 0


def load(path: Path, r: Report):
    r.c()
    if not path.exists():
        r.err(f"{path.relative_to(REPO)}: missing")
        return None
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        r.err(f"{path.relative_to(REPO)}: JSON does not parse: {exc}")
        return None


def schema_check(data, schema_path: Path, label: str, r: Report, strict: bool) -> None:
    if not strict:
        return
    try:
        import jsonschema  # noqa: PLC0415
    except ImportError:
        r.warn("jsonschema not installed; schema validation skipped")
        return
    r.c()
    try:
        schema = json.loads(schema_path.read_text(encoding="utf-8"))
        jsonschema.Draft202012Validator.check_schema(schema)
        for error in sorted(jsonschema.Draft202012Validator(schema).iter_errors(data), key=lambda e: list(e.path)):
            loc = "/".join(str(p) for p in error.path) or "(root)"
            r.err(f"schema/{label}: {loc}: {error.message}")
    except Exception as exc:  # noqa: BLE001
        r.err(f"schema/{label}: unusable: {exc}")


def page_index() -> dict[str, set[str]]:
    """object_id -> set of page ids, from the Phase III page manifest."""
    path = REPO / "digitization" / "manifests" / "page-manifest.json"
    if not path.exists():
        return {}
    doc = json.loads(path.read_text(encoding="utf-8"))
    return {o["object_id"]: {p["page_id"] for p in o.get("pages", [])} for o in doc.get("objects", [])}


def bibliography_ids() -> set[str]:
    path = ED / "references" / "bibliography.json"
    if not path.exists():
        return set()
    doc = json.loads(path.read_text(encoding="utf-8"))
    return {e["source_id"] for e in doc.get("entries", [])}


def annotation_ids() -> set[str]:
    path = ED / "annotations" / "annotations.json"
    if not path.exists():
        return set()
    doc = json.loads(path.read_text(encoding="utf-8"))
    return {a["annotation_id"] for a in doc.get("annotations", [])}


def term_ids() -> set[str]:
    path = ED / "glossary" / "terms.json"
    if not path.exists():
        return set()
    doc = json.loads(path.read_text(encoding="utf-8"))
    return {t["term_id"] for t in doc.get("terms", [])}
