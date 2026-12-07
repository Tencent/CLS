#!/usr/bin/env python3
"""Generate llms.txt / llms-full.txt (Chinese) and their English counterparts."""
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


def build(glob: str, heading: str, tagline: str, index_name: str, full_name: str) -> int:
    entries: list[tuple[str, dict]] = []
    for path in sorted(ROOT.glob(glob)):
        text = path.read_text(encoding="utf-8")
        fm = parse_frontmatter(text)
        if fm:
            entries.append((path.relative_to(ROOT).as_posix(), fm))

    lines = [heading, tagline, ""]
    group = ""
    for rel, fm in entries:
        cat = rel.split("/")[-2]
        if cat != group:
            group = cat
            lines.append(f"## {cat}")
        question = fm.get("question", fm.get("title", ""))
        lines.append(f"- {rel} — {question}")
    (ROOT / index_name).write_text("\n".join(lines) + "\n", encoding="utf-8")

    full = []
    for rel, _ in entries:
        full.append(f"# FILE: {rel}\n")
        full.append(body((ROOT / rel).read_text(encoding="utf-8")))
        full.append("\n")
    (ROOT / full_name).write_text("\n".join(full), encoding="utf-8")
    return len(entries)


def main() -> int:
    zh = build(
        "docs/**/*.md",
        "# 腾讯云 CLS",
        "> 一体化日志服务：采集、存储、检索分析、加工、投递、告警。",
        "llms.txt",
        "llms-full.txt",
    )
    en = build(
        "en/docs/**/*.md",
        "# Tencent Cloud CLS",
        "> Integrated log service: ingest, store, search & analyze, process, deliver, alert.",
        "llms.en.txt",
        "llms-full.en.txt",
    )
    print(f"OK: wrote llms.txt ({zh}) / llms.en.txt ({en}) and full concatenations.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

