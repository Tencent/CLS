#!/usr/bin/env python3
"""Run `make dry-run` across every example that has a Makefile."""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def main() -> int:
    examples = [p.parent for p in ROOT.glob("examples/**/Makefile")]
    failed = []
    for example in sorted(examples):
        print(f"== {example.relative_to(ROOT)} ==")
        result = subprocess.run(["make", "dry-run"], cwd=example, capture_output=True, text=True)
        print(result.stdout.strip())
        if result.returncode != 0:
            print(result.stderr.strip())
            failed.append(example.relative_to(ROOT).as_posix())
    if failed:
        print(f"\nFAILED: {', '.join(failed)}")
        return 1
    print(f"\nOK: {len(examples)} examples passed dry-run.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

