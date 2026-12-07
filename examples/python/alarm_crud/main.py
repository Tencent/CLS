#!/usr/bin/env python3
"""Alarm policy request shape. Dry-run prints it."""
from __future__ import annotations

import sys


REQUEST = {
    "Name": "error-spike",
    "AlarmTargets": [
        {"TopicId": "<TopicId>", "Query": "status:>=500 | SELECT count(*) AS c"}
    ],
    "Condition": "$1.c > 100",
    "TriggerCount": 1,
    "AlarmPeriod": 5,
    "NoticeReceivers": ["<UIN>"],
}


def main() -> int:
    if "--dry-run" in sys.argv:
        import json
        print(json.dumps(REQUEST, ensure_ascii=False, indent=2))
        return 0
    print("Fill .env and set APPLY=1; see README for SDK wiring.")
    return 2


if __name__ == "__main__":
    sys.exit(main())

