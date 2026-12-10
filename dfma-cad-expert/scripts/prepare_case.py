#!/usr/bin/env python3
"""Create an isolated, empty case workspace for a DFMA review."""

from __future__ import annotations

import argparse
import json
from datetime import datetime, timezone
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("case_name", help="short case name, for example assignment-01")
    parser.add_argument("--root", default=".", help="directory in which to create the case")
    args = parser.parse_args()

    safe_name = "".join(ch if ch.isalnum() or ch in "-_" else "-" for ch in args.case_name).strip("-")
    if not safe_name:
        raise SystemExit("case_name must contain at least one letter or number")

    case_dir = Path(args.root).resolve() / safe_name
    if case_dir.exists():
        raise SystemExit(f"refusing to reuse existing case directory: {case_dir}")

    for folder in ("source", "working", "evidence", "report", "submission"):
        (case_dir / folder).mkdir(parents=True)

    manifest = {
        "case_name": safe_name,
        "created_utc": datetime.now(timezone.utc).isoformat(),
        "source_files": [],
        "requirements": [],
        "assumptions": [],
        "checks": [],
        "deliverables": [],
    }
    (case_dir / "case-manifest.json").write_text(
        json.dumps(manifest, indent=2) + "\n", encoding="utf-8"
    )
    print(case_dir)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
