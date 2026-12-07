#!/usr/bin/env python3
"""Check official doc links still resolve (drift detection)."""
from __future__ import annotations

import re
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def main() -> int:
    links: dict[str, str] = {}
    for path in ROOT.glob("docs/**/*.md"):
        text = path.read_text(encoding="utf-8", errors="ignore")
        m = re.search(r"^official:\s*(\S+)", text, re.M)
        if m and "cloud.tencent.com" in m.group(1):
            links[m.group(1)] = path.relative_to(ROOT).as_posix()
    failures = []
    for url, rel in sorted(links.items()):
        req = urllib.request.Request(url, method="HEAD", headers={"User-Agent": "cls-drift-checker"})
        try:
            with urllib.request.urlopen(req, timeout=10) as resp:
                if resp.status >= 400:
                    failures.append((rel, url, resp.status))
        except Exception as exc:  # noqa: BLE001
            failures.append((rel, url, str(exc)))
    if failures:
        for rel, url, status in failures:
            print(f"DRIFT {rel} {url} -> {status}")
        return 1
    print(f"OK: {len(links)} official links resolve.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

