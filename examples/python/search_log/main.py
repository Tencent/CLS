#!/usr/bin/env python3
"""Search logs with a CQL query. Dry-run prints the query."""
from __future__ import annotations

import json
import os
import sys

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass


def build_request() -> dict:
    return {
        "TopicId": os.environ.get("CLS_TOPIC_ID", "<TopicId>"),
        "Query": os.environ.get("CLS_QUERY", "*"),
        "From": int(os.environ.get("CLS_FROM", "1699999999")),
        "To": int(os.environ.get("CLS_TO", "1700000000")),
        "Limit": 20,
    }


def search(req: dict) -> str:
    from tencentcloud.common import credential
    from tencentcloud.cls.v20201016 import cls_client, models

    cred = credential.Credential(
        os.environ["TENCENTCLOUD_SECRET_ID"],
        os.environ["TENCENTCLOUD_SECRET_KEY"],
    )
    client = cls_client.ClsClient(cred, os.environ["TENCENTCLOUD_REGION"])
    request = models.SearchLogRequest()
    request.from_json_string(json.dumps(req))
    return client.SearchLog(request).to_json_string()


def main() -> int:
    req = build_request()
    if "--dry-run" in sys.argv:
        print(json.dumps(req, ensure_ascii=False, indent=2))
        print("[dry-run] no request sent.")
        return 0
    if os.environ.get("APPLY") != "1":
        print("Set APPLY=1 and fill .env to actually search.")
        return 2
    print(search(req))
    return 0


if __name__ == "__main__":
    sys.exit(main())

