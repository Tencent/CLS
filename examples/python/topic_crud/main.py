#!/usr/bin/env python3
"""Topic CRUD requests. Dry-run prints request shapes."""
from __future__ import annotations

import sys


REQUESTS = {
    "CreateTopic": {
        "LogsetId": "<LogsetId>",
        "TopicName": "example-topic",
        "PartitionCount": 1,
        "Period": 30,
    },
    "DescribeTopics": {},
    "ModifyTopic": {"TopicId": "<TopicId>", "TopicName": "renamed"},
    "DeleteTopic": {"TopicId": "<TopicId>"},
}


def main() -> int:
    if "--dry-run" in sys.argv:
        import json
        print(json.dumps(REQUESTS, ensure_ascii=False, indent=2))
        print("[dry-run] no request sent.")
        return 0
    print("Fill .env and set APPLY=1; see README for SDK wiring.")
    return 2


if __name__ == "__main__":
    sys.exit(main())

