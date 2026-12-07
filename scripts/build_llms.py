#!/usr/bin/env python3
"""Generate llms.txt (index) and llms-full.txt (concatenation) from front-matter."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def parse_frontmatter(text: str) -> dict:
    if not text.startswith("---\n"):
        return {}
    end = text.find("\n---", 4)
    if end == -1:
        return {}
    data: dict = {}
    for line in text[4:end].splitlines():
        if ":" in line and not line.strip().startswith(("#", "-")):
            key, _, value = line.partition(":")
            data[key.strip()] = value.strip().strip('"')
    return data


def body(text: str) -> str:
    end = text.find("\n---", 4)
    return text[end + 4:] if end != -1 else text


def main() -> int:
    entries: list[tuple[str, dict]] = []
    for path in sorted(ROOT.glob("docs/**/*.md")):
        text = path.read_text(encoding="utf-8")
        fm = parse_frontmatter(text)
        if fm:
            entries.append((path.relative_to(ROOT).as_posix(), fm))

    lines = ["# 腾讯云 CLS", "> 一体化日志服务：采集、存储、检索分析、加工、投递、告警。", ""]
    group = ""
    for rel, fm in entries:
        cat = rel.split("/")[1]
        if cat != group:
            group = cat
            lines.append(f"## {cat}")
        question = fm.get("question", fm.get("title", ""))
        lines.append(f"- {rel} — {question}")
    (ROOT / "llms.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")

    full = []
    for rel, _ in entries:
        full.append(f"# FILE: {rel}\n")
        full.append(body((ROOT / rel).read_text(encoding="utf-8")))
        full.append("\n")
    (ROOT / "llms-full.txt").write_text("\n".join(full), encoding="utf-8")

    print(f"OK: wrote llms.txt ({len(entries)} entries) and llms-full.txt.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

