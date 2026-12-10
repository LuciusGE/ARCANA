#!/usr/bin/env python3
"""Validate ARCANA TEI-P5 files.

Checks, in order of what usually goes wrong:

  1. the file parses at all;
  2. it is TEI in the TEI namespace;
  3. the header has the parts that make the file citable (title, publication,
     source description with repository and shelfmark, encoding declaration);
  4. the body is not empty, and has at least one <pb> — a transcription without
     page breaks cannot be checked against an image;
  5. uncertainty and editorial intervention are marked (<unclear>, <gap>,
     <supplied>, <abbr>/<expan>, <sic>, <del>, <add>), counted and reported;
  6. optional: RelaxNG validation when lxml and a schema are available.

It does not judge content. A file can pass every check here and still be a poor
transcription; that judgement belongs to a reader.

Usage:
    python3 validate_tei.py <file>... [--schema arcana.rng] [--json]
"""

from __future__ import annotations

import argparse
import json
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

TEI_NS = "http://www.tei-c.org/ns/1.0"
NS = {"tei": TEI_NS}
MARKERS = ["unclear", "gap", "supplied", "abbr", "expan", "sic", "del", "add", "choice", "note", "figure"]


def validate(path: Path, schema: Path | None) -> dict:
    problems: list[str] = []
    stats: dict[str, int] = {}

    try:
        tree = ET.parse(path)
    except ET.ParseError as exc:
        return {"file": str(path), "ok": False, "problems": [f"XML does not parse: {exc}"], "stats": {}}

    root = tree.getroot()
    if not root.tag.startswith("{" + TEI_NS + "}"):
        problems.append(f"root element is {root.tag!r}, not TEI in {TEI_NS}")

    # header requirements
    for path_expr, label in (
        ("tei:teiHeader/tei:fileDesc/tei:titleStmt/tei:title", "titleStmt/title"),
        ("tei:teiHeader/tei:fileDesc/tei:publicationStmt", "publicationStmt"),
        ("tei:teiHeader/tei:fileDesc/tei:sourceDesc", "sourceDesc"),
        ("tei:teiHeader/tei:encodingDesc", "encodingDesc"),
    ):
        if root.find(path_expr, NS) is None:
            problems.append(f"missing {label}")

    ms = root.find("tei:teiHeader/tei:fileDesc/tei:sourceDesc//tei:msIdentifier", NS)
    if ms is None:
        problems.append("sourceDesc has no msIdentifier: the file cannot be traced to an object")
    else:
        for child, label in (("repository", "repository"), ("idno", "idno (shelfmark or ARK)")):
            if ms.find(f"tei:{child}", NS) is None:
                problems.append(f"msIdentifier has no {label}")

    body = root.find(".//tei:text/tei:body", NS)
    if body is None:
        problems.append("no text/body")
    else:
        if len(body) == 0 and not "".join(body.itertext()).strip():
            problems.append("body is empty: an empty TEI file is a template, not a transcription")
        pbs = body.findall(".//tei:pb", NS)
        if not pbs:
            problems.append("no <pb>: a transcription without page breaks cannot be checked against an image")
        stats["pb"] = len(pbs)

    for marker in MARKERS:
        count = len(root.findall(f".//tei:{marker}", NS))
        stats[marker] = count

    # an <abbr> without an <expan> is acceptable; an <expan> without <abbr> is suspicious
    if stats.get("expan") and not stats.get("abbr"):
        problems.append("<expan> present with no <abbr>: expansions may have replaced the original spelling")

    if schema is not None:
        try:
            from lxml import etree  # noqa: PLC0415
        except ImportError:
            problems.append("RelaxNG validation requested but lxml is not installed")
        else:
            try:
                relaxng = etree.RelaxNG(etree.parse(str(schema)))
                if not relaxng.validate(etree.parse(str(path))):
                    for error in relaxng.error_log:
                        problems.append(f"RelaxNG: line {error.line}: {error.message}")
            except Exception as exc:  # noqa: BLE001
                problems.append(f"RelaxNG schema could not be used: {exc}")

    return {"file": str(path), "ok": not problems, "problems": problems, "stats": stats}


def main() -> int:
    ap = argparse.ArgumentParser(description="Validate TEI-P5 files.")
    ap.add_argument("files", nargs="+", type=Path)
    ap.add_argument("--schema", type=Path, help="optional RelaxNG schema")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    results = [validate(path, args.schema) for path in args.files]
    failed = [r for r in results if not r["ok"]]

    if args.json:
        print(json.dumps({"checked": len(results), "failed": len(failed), "results": results},
                         indent=2, ensure_ascii=False))
    else:
        for result in results:
            status = "OK  " if result["ok"] else "FAIL"
            print(f"{status} {result['file']}")
            for problem in result["problems"]:
                print(f"       - {problem}")
            if result["stats"]:
                markers = ", ".join(f"{k}={v}" for k, v in result["stats"].items() if v)
                if markers:
                    print(f"       markers: {markers}")
        print(f"\n{len(results)} file(s), {len(failed)} with problems")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
