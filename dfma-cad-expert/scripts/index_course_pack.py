#!/usr/bin/env python3
"""Inventory a private course directory without copying its contents."""

from __future__ import annotations

import argparse
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path


SUPPORTED = {".pdf", ".ppt", ".pptx", ".doc", ".docx", ".zip", ".sldprt", ".sldasm", ".slddrw", ".step", ".stp"}


def category(path: Path) -> str:
    name = path.name.lower()
    if "rubric" in name or "mark" in name:
        return "rubric"
    if "lecture" in name or "leacture" in name:
        return "lecture"
    if "lab" in name or "practice" in name or "solution" in name:
        return "lab-or-example"
    if "assignment" in name or name.startswith("a1") or name.startswith("a2"):
        return "assessment"
    if path.suffix.lower() in {".sldprt", ".sldasm", ".slddrw", ".step", ".stp"}:
        return "cad"
    return "other"


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path, help="private course directory")
    parser.add_argument("--output", type=Path, required=True, help="JSON index path outside the public repo")
    args = parser.parse_args()

    root = args.root.resolve()
    if not root.is_dir():
        raise SystemExit(f"course directory does not exist: {root}")

    files = []
    for path in sorted(root.rglob("*")):
        if not path.is_file() or path.suffix.lower() not in SUPPORTED:
            continue
        files.append(
            {
                "relative_path": path.relative_to(root).as_posix(),
                "extension": path.suffix.lower(),
                "bytes": path.stat().st_size,
                "sha256": sha256(path),
                "category": category(path),
            }
        )

    payload = {
        "root": str(root),
        "created_utc": datetime.now(timezone.utc).isoformat(),
        "file_count": len(files),
        "files": files,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print(f"Indexed {len(files)} files")
    print(args.output.resolve())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
