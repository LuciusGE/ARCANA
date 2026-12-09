#!/usr/bin/env python3
"""Generate the derived views of catalog/core-20/.

`core-20.json` is the source of truth. This script produces the three derived
artefacts so that they cannot drift from it:

    catalog/core-20/core-20.csv          spreadsheet view
    catalog/core-20/core-20.md           the summary table between the GENERATED markers
    catalog/editions/editions.json       object-level index (printed editions + digital objects)

CI runs this script and then `git diff --exit-code`, so a pull request that edits
one of the derived files without regenerating them fails. That is deliberate: the
alternative is three files that disagree about how many objects exist.

Usage:
    python3 tools/metadata/build_core20_outputs.py
    python3 tools/metadata/build_core20_outputs.py --check   # fail if outputs are stale
"""

from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
CORE_JSON = REPO_ROOT / "catalog" / "core-20" / "core-20.json"
CORE_CSV = REPO_ROOT / "catalog" / "core-20" / "core-20.csv"
CORE_MD = REPO_ROOT / "catalog" / "core-20" / "core-20.md"
REGISTER_JSON = REPO_ROOT / "rights" / "register" / "rights-register.json"
EDITIONS_JSON = REPO_ROOT / "catalog" / "editions" / "editions.json"

BEGIN_MARKER = "<!-- BEGIN GENERATED TABLE -->"
END_MARKER = "<!-- END GENERATED TABLE -->"

CSV_FIELDS = [
    "work_id",
    "number",
    "title_standardized",
    "title_chinese",
    "languages",
    "textual_nature",
    "important_editions",
    "digital_source",
    "discovery_status",
    "download_status",
    "rights_status",
    "allowed_operations",
    "category_ids",
    "catalogue_file",
]

CONCLUSION_LABEL = {
    "METADATA_AND_LINK_ONLY": "仅元数据与链接",
    "PROCESSING_ALLOWED_NO_REDISTRIBUTION": "可处理、不可再分发",
    "TEXT_PUBLICATION_ALLOWED": "可发布文本",
    "IMAGE_REDISTRIBUTION_ALLOWED": "可再分发图像",
    "HOLD_FOR_PERMISSION": "暂停，待许可",
    "NOT_SUITABLE": "不适用",
}

ACCESS_LABEL = {
    "open_with_download": "有下载入口（权利未定）",
    "open_viewer": "仅在线浏览",
    "catalogue_only": "仅馆藏目录",
    "restricted": "受限",
    "unverified": "未核实",
}


def load(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def build_rows(core: dict, register: dict) -> list[dict]:
    conclusions = {obj["object_id"]: obj for obj in register.get("objects", [])}
    rows: list[dict] = []

    for index, work in enumerate(core["works"], start=1):
        register_ids = work.get("rights_overview", {}).get("register_object_ids", [])
        row_conclusions = [
            conclusions[rid]["conclusion_code"] for rid in register_ids if rid in conclusions
        ]
        # The least permissive conclusion in the row governs the display.
        precedence = [
            "NOT_SUITABLE",
            "HOLD_FOR_PERMISSION",
            "METADATA_AND_LINK_ONLY",
            "PROCESSING_ALLOWED_NO_REDISTRIBUTION",
            "TEXT_PUBLICATION_ALLOWED",
            "IMAGE_REDISTRIBUTION_ALLOWED",
        ]
        ordered = [code for code in precedence if code in row_conclusions]
        rights_label = (
            " / ".join(CONCLUSION_LABEL.get(code, code) for code in ordered)
            if ordered
            else "未审核（无登记行）"
        )

        resources = work.get("digital_resources", [])
        source = "未找到已核实的官方数字化对象"
        if resources:
            first = resources[0]
            source = f"{first['institution']}｜{first['shelfmark']}"
        download = "—"
        if resources:
            downloads = [ACCESS_LABEL.get(r.get("access_status", "unverified"), r.get("access_status")) for r in resources]
            download = "；".join(sorted(set(downloads)))

        editions = work.get("important_editions", [])
        edition_label = "；".join(
            f"{e['label']}{(' ' + e['date']) if e.get('date') else ''}" for e in editions
        ) or "—"

        allowed = (
            CONCLUSION_LABEL.get(ordered[0], ordered[0])
            if ordered
            else "仅元数据与链接"
        )

        rows.append(
            {
                "work_id": work["work_id"],
                "number": f"{index:02d}",
                "title_standardized": work["title"]["standardized"],
                "title_chinese": work["title"]["chinese"],
                "languages": "、".join(work["original_languages"]),
                "textual_nature": work["textual_nature"],
                "important_editions": edition_label,
                "digital_source": source,
                "discovery_status": work["digital_discovery_status"],
                "download_status": download,
                "rights_status": rights_label,
                "allowed_operations": allowed,
                "category_ids": " ".join(work["category_ids"]),
                "catalogue_file": work["catalogue_file"],
            }
        )

    return rows


def write_csv(rows: list[dict]) -> None:
    with CORE_CSV.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=CSV_FIELDS, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def write_markdown_table(rows: list[dict]) -> None:
    header = (
        "| 编号 | 典籍 | 主要语言 | 重要版本 | 官方数字化来源 | 下载状态 | 版权状态 | 当前可执行操作 |\n"
        "|---|---|---|---|---|---|---|---|\n"
    )
    lines = [
        "| {number} | **{title_standardized}**<br>{title_chinese} | {languages} | {important_editions} | "
        "{digital_source} | {download_status} | {rights_status} | {allowed_operations} |".format(**row)
        for row in rows
    ]
    table = header + "\n".join(lines) + "\n"

    text = CORE_MD.read_text(encoding="utf-8")
    before, separator, rest = text.partition(BEGIN_MARKER)
    _, end_separator, after = rest.partition(END_MARKER)
    if not separator or not end_separator:
        raise SystemExit(f"markers not found in {CORE_MD}")
    CORE_MD.write_text(
        before + BEGIN_MARKER + "\n" + table + END_MARKER + after, encoding="utf-8"
    )


def write_editions(core: dict, register: dict) -> int:
    conclusions = {obj["object_id"]: obj for obj in register.get("objects", [])}
    editions: list[dict] = []

    for work in core["works"]:
        for index, edition in enumerate(work.get("important_editions", []), start=1):
            editions.append(
                {
                    "edition_id": f"{work['work_id']}-print-{index:02d}",
                    "work_id": work["work_id"],
                    "object_type": "printed_edition",
                    "institution": None,
                    "shelfmark": None,
                    "label": edition["label"],
                    "date": edition.get("date"),
                    "place": edition.get("place"),
                    "language": edition.get("language"),
                    "url": None,
                    "register_object_id": None,
                    "rights_conclusion": None,
                    "evidence_status": edition["evidence_status"],
                    "notes": "现代校勘本、译本或早期刊本；其本身可能受著作权保护，见 rights/RIGHTS_POLICY.md 规则 3。",
                }
            )

        for resource in work.get("digital_resources", []):
            register_id = resource.get("object_id")
            conclusion = conclusions.get(register_id, {}).get("conclusion_code") if register_id else None
            editions.append(
                {
                    "edition_id": resource["resource_id"],
                    "work_id": work["work_id"],
                    "object_type": (
                        "digital_surrogate" if resource.get("verification_status") == "verified" else "catalogue_reference"
                    ),
                    "institution": resource["institution"],
                    "shelfmark": resource["shelfmark"],
                    "label": resource.get("title") or resource["shelfmark"],
                    "date": resource.get("date"),
                    "place": None,
                    "language": resource.get("language"),
                    "url": resource["object_url"],
                    "register_object_id": register_id,
                    "rights_conclusion": conclusion,
                    "evidence_status": resource.get("verification_status"),
                    "notes": resource.get("notes"),
                }
            )

    payload = {
        "$schema_version": "1.0.0",
        "generated": core["generated"],
        "description": "Object-level index: printed editions named in core-20.json, plus every digital resource there. This file is generated by tools/metadata/build_core20_outputs.py from core-20.json and rights/register/rights-register.json; do not edit by hand.",
        "edition_count": len(editions),
        "editions": editions,
    }
    EDITIONS_JSON.parent.mkdir(parents=True, exist_ok=True)
    EDITIONS_JSON.write_text(
        json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    return len(editions)


def main() -> int:
    parser = argparse.ArgumentParser(description="Build derived core-20 artefacts.")
    parser.add_argument("--check", action="store_true", help="fail if outputs would change")
    args = parser.parse_args()

    core = load(CORE_JSON)
    register = load(REGISTER_JSON)
    rows = build_rows(core, register)

    if args.check:
        before = {
            CORE_CSV: CORE_CSV.read_text(encoding="utf-8") if CORE_CSV.exists() else "",
            EDITIONS_JSON: EDITIONS_JSON.read_text(encoding="utf-8") if EDITIONS_JSON.exists() else "",
            CORE_MD: CORE_MD.read_text(encoding="utf-8"),
        }

    write_csv(rows)
    write_markdown_table(rows)
    count = write_editions(core, register)

    if args.check:
        stale = [
            str(path)
            for path, old in before.items()
            if path.read_text(encoding="utf-8") != old
        ]
        if stale:
            print("derived outputs are stale; run tools/metadata/build_core20_outputs.py")
            for path in stale:
                print(f"  - {path}")
            return 1

    print(f"core-20 rows: {len(rows)} | editions: {count}")
    print(f"wrote {CORE_CSV.relative_to(REPO_ROOT)}, {CORE_MD.relative_to(REPO_ROOT)}, {EDITIONS_JSON.relative_to(REPO_ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
