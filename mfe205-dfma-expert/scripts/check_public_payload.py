#!/usr/bin/env python3
"""Find likely private course or student files before a public release."""

from __future__ import annotations

import argparse
import re
from pathlib import Path


FORBIDDEN_EXTENSIONS = {".sldprt", ".sldasm", ".slddrw", ".step", ".stp"}
FORBIDDEN_TERMS = {
    "learning mall",
    "core.xjtlu",
    "assignment 1",
    "assignment 2",
    "assignment 3",
    "assignment 4",
    "assignment 5",
    "marking rubric",
    "lecture slides",
}
PRIVATE_PATH = re.compile(r"(?<![A-Za-z])[A-Za-z]:[\\/]|\\\\")
STUDENT_ID = re.compile(r"\b\d{7}\b")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", nargs="?", default=".")
    args = parser.parse_args()

    root = Path(args.root).resolve()
    findings: list[str] = []
    for path in root.rglob("*"):
        if not path.is_file() or ".git" in path.parts:
            continue
        relative = path.relative_to(root).as_posix()
        if relative.endswith("scripts/check_public_payload.py"):
            continue
        lowered = relative.lower()
        if path.suffix.lower() in FORBIDDEN_EXTENSIONS:
            findings.append(f"CAD file: {relative}")
        if any(term in lowered for term in FORBIDDEN_TERMS):
            findings.append(f"private-course name: {relative}")
        try:
            text = path.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            text = ""
        for line_number, line in enumerate(text.splitlines(), start=1):
            if PRIVATE_PATH.search(line) or STUDENT_ID.search(line):
                findings.append(f"private path or ID: {relative}:{line_number}")

    if findings:
        print("Potential public-release findings:")
        print("\n".join(f"- {item}" for item in sorted(set(findings))))
        return 1
    print(f"Public payload check passed: {root}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
