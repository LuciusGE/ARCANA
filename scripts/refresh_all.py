#!/usr/bin/env python3
"""Regenerate every derived artefact in one command.

Why this exists: the derived files are produced by five separate generators, and
three separate CI jobs check that they are current. Editing shared data and running
only "the obvious" generator leaves another one stale -- which is exactly how the
editorial job failed on 2026-12-10, on terminology-progress.md alone.

Usage:
    python3 scripts/refresh_all.py           # regenerate everything
    python3 scripts/refresh_all.py --check   # fail if anything is stale
"""
from __future__ import annotations
import subprocess, sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
PY = sys.executable
STEPS = [
    ("core-20 views",       [PY, "tools/metadata/build_core20_outputs.py"],                            True),
    ("digitization reports",[PY, "digitization/scripts/generate_reports.py"],                          True),
    ("work dossiers",       [PY, "scripts/build_work_dossiers.py"],                                    False),
    ("atlas reports",       [PY, "scripts/generate_atlas_reports.py"],                                 True),
    ("editorial reports",   [PY, "editorial/scripts/generate_editorial_report.py"],                    True),
]

def run(cmd, check_flag):
    args = cmd + (["--check"] if check_flag else [])
    r = subprocess.run(args, cwd=REPO, capture_output=True, text=True)
    return r.returncode, (r.stdout or "").strip().splitlines()[-1:] or [""]

def main() -> int:
    check = "--check" in sys.argv
    bad = []
    for label, cmd, supports_check in STEPS:
        rc, tail = run(cmd, check and supports_check)
        status = "ok" if rc == 0 else "STALE/FAILED"
        print(f"{label:<22} {status:<13} {tail[0][:90] if tail else ''}")
        if rc != 0:
            bad.append(label)
    if bad:
        print("\nstale or failing: " + ", ".join(bad))
        print("run: python3 scripts/refresh_all.py")
        return 1
    print("\nall derived artefacts are current")
    return 0

if __name__ == "__main__":
    sys.exit(main())
