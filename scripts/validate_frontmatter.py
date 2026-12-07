#!/usr/bin/env python3
"""Validate front-matter for every docs/*.md and en/docs/*.md file."""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REQUIRED = ["title", "question", "outputs", "official", "verified", "status"]


def parse_frontmatter(text: str) -> dict | None:
    if not text.startswith("---\n"):
        return None
    end = text.find("\n---", 4)
    if end == -1:
        return None
    block = text[4:end]
    data: dict = {}
    for line in block.splitlines():
        if ":" in line and not line.strip().startswith(("#", "-")):
            key, _, value = line.partition(":")
            data[key.strip()] = value.strip()
    return data


def main() -> int:
    errors: list[str] = []
    files = sorted(ROOT.glob("docs/**/*.md")) + sorted(ROOT.glob("en/docs/**/*.md"))
    for path in files:
        text = path.read_text(encoding="utf-8")
        data = parse_frontmatter(text)
        if data is None:
            errors.append(f"{path}: missing/invalid front-matter")
            continue
        for key in REQUIRED:
            if not data.get(key):
                errors.append(f"{path}: missing required field '{key}'")
        official = data.get("official", "")
        if official and official != "null" and "cloud.tencent.com" not in official:
            errors.append(f"{path}: 'official' must be a cloud.tencent.com URL")
    if errors:
        print("\n".join(errors))
        print(f"\n{len(errors)} problem(s) in {len(files)} file(s).")
        return 1
    print(f"OK: {len(files)} files have valid front-matter.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

