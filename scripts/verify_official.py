#!/usr/bin/env python3
"""Check official doc links still resolve (drift detection).

Covers:
  1. docs/**/*.md front-matter `official:` links
  2. schemas/api-index.json action URLs
"""
from __future__ import annotations

import concurrent.futures
import json
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def probe(url: str) -> tuple[str, int | str]:
    req = urllib.request.Request(
        url,
        method="GET",
        headers={
            "User-Agent": (
                "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/120.0 Safari/537.36 cls-doc-drift-checker"
            ),
            "Accept": "text/html,application/xhtml+xml",
            "Accept-Encoding": "identity",
            "Range": "bytes=0-1024",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            return url, resp.status
    except urllib.error.HTTPError as exc:
        return url, exc.code
    except Exception as exc:  # pylint: disable=broad-except
        return url, str(exc)


def classify(status: int | str) -> str:
    """Map a probe result to ok / drift / unverifiable."""
    if not isinstance(status, int):
        return "unverifiable"
    if status < 400:
        return "ok"
    if status == 567:
        # TencentEdgeOne security block ("访问受限"), not evidence of drift.
        return "unverifiable"
    if status < 500:
        return "drift"
    return "unverifiable"


def check_links(links: dict[str, str]) -> tuple[list[str], int, int]:
    drifts: list[str] = []
    unverifiable = 0
    ok = 0
    with concurrent.futures.ThreadPoolExecutor(max_workers=5) as pool:
        for url, status in pool.map(probe, links.keys()):
            kind = classify(status)
            if kind == "ok":
                ok += 1
            elif kind == "drift":
                drifts.append(f"{links[url]} {url} -> {status}")
            else:
                unverifiable += 1
    return drifts, ok, unverifiable


def main() -> int:
    links: dict[str, str] = {}
    for path in ROOT.glob("docs/**/*.md"):
        text = path.read_text(encoding="utf-8", errors="ignore")
        m = re.search(r"^official:\s*(\S+)", text, re.M)
        if m and "cloud.tencent.com" in m.group(1):
            links[m.group(1)] = path.relative_to(ROOT).as_posix()

    api_links: dict[str, str] = {}
    index_path = ROOT / "schemas" / "api-index.json"
    if index_path.exists():
        data = json.loads(index_path.read_text(encoding="utf-8"))
        for cat in data.get("categories", []):
            for action in cat.get("actions", []):
                if action.get("url"):
                    api_links[action["url"]] = f"api:{action.get('action', '')}"

    doc_drifts, doc_ok, doc_unverifiable = check_links(links)
    api_drifts, api_ok, api_unverifiable = check_links(api_links)
    total = len(links) + len(api_links)
    ok = doc_ok + api_ok
    unverifiable = doc_unverifiable + api_unverifiable
    drifts = doc_drifts + api_drifts
    if drifts:
        for line in drifts:
            print(f"DRIFT {line}")
        print(
            f"\n{len(drifts)} drift(s), {ok} ok, "
            f"{unverifiable} unverifiable of {total} links."
        )
        return 1
    print(
        f"OK: {ok} resolve, {unverifiable} unverifiable "
        f"of {total} links ({len(links)} docs + {len(api_links)} API)."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
