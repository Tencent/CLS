#!/usr/bin/env python3
"""Check external http(s) links in Markdown prose (fenced code blocks skipped).

Front-matter `official:` links and `schemas/api-index.json` URLs are covered by
`scripts/verify_official.py`; this script additionally checks inline links in
body text. TencentEdgeOne may return HTTP 567 ("访问受限") for bulk requests,
which is treated as unverifiable rather than a broken link.
"""
from __future__ import annotations

import concurrent.futures
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
URL_RE = re.compile(r"https?://[^\s)\]]+")
SKIP_HOSTS = {"example.invalid", "localhost", "json-schema.org"}
UA = (
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
    "AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/120.0 Safari/537.36 cls-repo-checker"
)


def probe(url: str) -> tuple[str, int | str]:
    req = urllib.request.Request(
        url,
        method="GET",
        headers={
            "User-Agent": UA,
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


def strip_code_blocks(text: str) -> str:
    return re.sub(r"```.*?```", "", text, flags=re.S)


def main() -> int:
    urls: set[str] = set()
    for path in ROOT.glob("**/*.md"):
        text = strip_code_blocks(path.read_text(encoding="utf-8", errors="ignore"))
        for url in URL_RE.findall(text):
            url = url.rstrip(".,;")
            if "<" in url or ">" in url:
                continue
            host = urllib.parse.urlparse(url).netloc.lower()
            if any(s in host for s in SKIP_HOSTS):
                continue
            urls.add(url)

    drifts: list[tuple[str, int | str]] = []
    ok = unverifiable = 0
    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
        for url, status in pool.map(probe, sorted(urls)):
            if isinstance(status, int):
                if status < 400:
                    ok += 1
                elif status == 567:
                    unverifiable += 1
                elif status < 500:
                    drifts.append((url, status))
                else:
                    unverifiable += 1
            else:
                drifts.append((url, status))

    if drifts:
        for url, status in drifts:
            print(f"FAIL {url} -> {status}")
        print(
            f"\n{len(drifts)} failed, {ok} ok, {unverifiable} unverifiable "
            f"of {len(urls)} links."
        )
        return 1
    print(f"OK: {ok} resolve, {unverifiable} unverifiable of {len(urls)} links.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
