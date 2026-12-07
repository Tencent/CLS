#!/usr/bin/env python3
"""Check external http(s) links in markdown files (HEAD requests)."""
from __future__ import annotations

import re
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
URL_RE = re.compile(r"https?://[^\s)\]]+")
SKIP = {"example.invalid", "localhost"}


def main() -> int:
    urls = set()
    for path in ROOT.glob("**/*.md"):
        text = path.read_text(encoding="utf-8", errors="ignore")
        for url in URL_RE.findall(text):
            url = url.rstrip(".,;")
            if any(s in url for s in SKIP):
                continue
            urls.add(url)
    failures = []
    for url in sorted(urls):
        req = urllib.request.Request(url, method="HEAD", headers={"User-Agent": "cls-repo-checker"})
        try:
            with urllib.request.urlopen(req, timeout=10) as resp:
                if resp.status >= 400:
                    failures.append((url, resp.status))
        except Exception as exc:  # noqa: BLE001
            failures.append((url, str(exc)))
    if failures:
        for url, status in failures:
            print(f"FAIL {url} -> {status}")
        print(f"\n{len(failures)} failed link(s) of {len(urls)}.")
        return 1
    print(f"OK: {len(urls)} links reachable.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

