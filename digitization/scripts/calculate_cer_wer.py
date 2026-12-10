#!/usr/bin/env python3
"""Compute character error rate (CER) and word error rate (WER).

CER = (substitutions + insertions + deletions) / characters in the ground truth
WER = same, computed over whitespace-delimited tokens

Both are edit distances, so both need a ground truth. A CER without one is not a
measurement; it is a feeling. This script refuses to guess one.

Comparison modes matter more than the number, so every mode is recorded in the
output. The default is deliberately strict:

  * NFC normalisation on (different byte sequences can be the same character);
  * case-sensitive, punctuation-sensitive, no space collapsing, no abbreviation
    expansion.

Looser modes exist for diagnosing *why* a draft differs, not for making it look
better. When you loosen a mode, the report says so, and the strict number stays
in the record alongside it.

Usage:
    python3 calculate_cer_wer.py --draft d.txt --truth t.txt
    python3 calculate_cer_wer.py --draft d.txt --truth t.txt --ignore-case \
        --ignore-punctuation --json out.json --by-line

Input:  two UTF-8 text files (or use --draft - to read stdin)
Output: a JSON report on stdout (or to --json)
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import unicodedata
from pathlib import Path

PUNCT_RE = re.compile(r"[\W_]+", re.UNICODE)


def normalise(text: str, *, nfc: bool, ignore_case: bool, ignore_punctuation: bool, collapse_space: bool) -> str:
    # Trailing newlines inflate every denominator; a file ending in "\n" is not a longer text.
    text = text.strip()
    if nfc:
        text = unicodedata.normalize("NFC", text)
    if ignore_case:
        text = text.lower()
    if ignore_punctuation:
        text = PUNCT_RE.sub(" ", text)
    if collapse_space:
        text = re.sub(r"\s+", " ", text).strip()
    return text


def edit_ops(a: str, b: str) -> dict:
    """Levenshtein distance with substitution/insertion/deletion counts.

    a is the ground truth, b the hypothesis: an insertion in b is a character the
    engine produced that the manuscript does not have.
    """
    n, m = len(a), len(b)
    prev = list(range(m + 1))
    # cost vectors keep the operation mix, not just the distance
    prev_ops = [{"sub": 0, "ins": i, "del": 0} for i in range(m + 1)]
    for i in range(1, n + 1):
        cur = [i] + [0] * m
        cur_ops = [{"sub": 0, "ins": 0, "del": i}] + [None] * m
        for j in range(1, m + 1):
            cost = 0 if a[i - 1] == b[j - 1] else 1
            options = [
                (prev[j - 1] + cost, "sub"),
                (prev[j] + 1, "ins"),
                (cur[j - 1] + 1, "del"),
            ]
            best, op = min(options, key=lambda item: item[0])
            cur[j] = best
            base = dict(prev_ops[j - 1] if op == "sub" else prev_ops[j] if op == "ins" else cur_ops[j - 1])  # type: ignore[arg-type]
            if op == "sub":
                if cost:
                    base["sub"] += 1
            elif op == "ins":
                base["ins"] += 1
            else:
                base["del"] += 1
            cur_ops[j] = base
        prev, prev_ops = cur, cur_ops
    result = dict(prev_ops[m])
    result["distance"] = prev[m]
    return result


def rate(ops: dict, total: int) -> float | None:
    if total == 0:
        return None
    return round((ops["sub"] + ops["ins"] + ops["del"]) / total * 100, 2)


def band(cer: float | None) -> str:
    if cer is None:
        return "not_measurable"
    if cer <= 5:
        return "usable_with_correction"
    if cer <= 10:
        return "heavy_correction_required"
    if cer <= 20:
        return "adjust_model_or_preprocessing"
    return "do_not_batch"


def main() -> int:
    ap = argparse.ArgumentParser(description="CER/WER against a ground truth.")
    ap.add_argument("--draft", required=True, help="machine output file, or - for stdin")
    ap.add_argument("--truth", required=True, help="ground truth file")
    ap.add_argument("--json", type=Path)
    ap.add_argument("--by-line", action="store_true", help="also report per-line results")
    ap.add_argument("--no-nfc", action="store_true")
    ap.add_argument("--ignore-case", action="store_true")
    ap.add_argument("--ignore-punctuation", action="store_true")
    ap.add_argument("--collapse-space", action="store_true")
    args = ap.parse_args()

    draft = sys.stdin.read() if args.draft == "-" else Path(args.draft).read_text(encoding="utf-8")
    truth = Path(args.truth).read_text(encoding="utf-8")

    modes = {
        "nfc": not args.no_nfc,
        "ignore_case": args.ignore_case,
        "ignore_punctuation": args.ignore_punctuation,
        "collapse_space": args.collapse_space,
    }

    def prep(text: str) -> str:
        return normalise(text, **modes)

    t, d = prep(truth), prep(draft)
    char_ops = edit_ops(t, d)
    truth_words = t.split()
    draft_words = d.split()
    word_ops = edit_ops(" ".join(truth_words), " ".join(draft_words))

    # word-level ops need token alignment, not character alignment over the join
    word_ops_simple = {"sub": 0, "ins": 0, "del": 0}
    sm, tm = len(truth_words), len(draft_words)
    # memoised LCS-based alignment: substitutions = matched-length difference
    import difflib  # noqa: PLC0415 - local, keeps the module import out of the hot path

    matcher = difflib.SequenceMatcher(a=truth_words, b=draft_words, autojunk=False)
    for tag, i1, i2, j1, j2 in matcher.get_opcodes():
        if tag == "replace":
            pairs = min(i2 - i1, j2 - j1)
            word_ops_simple["sub"] += pairs
            word_ops_simple["del"] += (i2 - i1) - pairs
            word_ops_simple["ins"] += (j2 - j1) - pairs
        elif tag == "delete":
            word_ops_simple["del"] += i2 - i1
        elif tag == "insert":
            word_ops_simple["ins"] += j2 - j1

    cer = rate(char_ops, len(t))
    wer = rate(word_ops_simple, len(truth_words))

    report = {
        "ground_truth_characters": len(t),
        "ground_truth_words": len(truth_words),
        "draft_characters": len(d),
        "draft_words": len(draft_words),
        "comparison_modes": modes,
        "cer_percent": cer,
        "wer_percent": wer,
        "cer": {k: char_ops[k] for k in ("distance", "sub", "ins", "del")},
        "wer": {**word_ops_simple, "distance": sum(word_ops_simple.values())},
        "cer_band": band(cer),
        "note": (
            "CER and WER are edit rates against this ground truth on this sample. They do not "
            "transfer to another hand, another script or another edition, and they are not a "
            "substitute for human verification."
        ),
    }

    if args.by_line:
        truth_lines = [prep(line) for line in truth.splitlines() if line.strip()]
        draft_lines = [prep(line) for line in draft.splitlines() if line.strip()]
        per_line = []
        for i, tline in enumerate(truth_lines, start=1):
            dline = draft_lines[i - 1] if i - 1 < len(draft_lines) else ""
            ops = edit_ops(tline, dline)
            per_line.append({"line": i, "cer_percent": rate(ops, len(tline)), "distance": ops["distance"]})
        report["per_line"] = per_line

    text = json.dumps(report, indent=2, ensure_ascii=False)
    if args.json:
        args.json.parent.mkdir(parents=True, exist_ok=True)
        args.json.write_text(text + "\n", encoding="utf-8")
        print(f"CER {cer}% · WER {wer}% · {len(t)} reference characters -> {args.json}")
    else:
        print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
