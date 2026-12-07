#!/usr/bin/env python3
"""Batch upload 100 logs to CLS. Dry-run prints the request payload only."""
from __future__ import annotations

import json
import os
import sys
import time

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass


def build_payload(topic_id: str) -> dict:
    now = int(time.time())
    logs = []
    for i in range(100):
        logs.append({
            "Time": now,
            "Contents": [
                {"Key": "level", "Value": "INFO"},
                {"Key": "message", "Value": f"hello {i}"},
            ],
        })
    return {"TopicId": topic_id, "LogGroupList": [{"Logs": logs}]}


def upload(payload: dict) -> str:
    from tencentcloud.common import credential
    from tencentcloud.cls.v20201016 import cls_client, models

    cred = credential.Credential(
        os.environ["TENCENTCLOUD_SECRET_ID"],
        os.environ["TENCENTCLOUD_SECRET_KEY"],
    )
    client = cls_client.ClsClient(cred, os.environ["TENCENTCLOUD_REGION"])
    req = models.UploadLogRequest()
    req.from_json_string(json.dumps(payload))
    return client.UploadLog(req).to_json_string()


def main() -> int:
    topic_id = os.environ.get("CLS_TOPIC_ID", "<TopicId>")
    payload = build_payload(topic_id)
    if "--dry-run" in sys.argv:
        print(json.dumps(payload, ensure_ascii=False, indent=2))
        print("[dry-run] no request sent.")
        return 0
    if os.environ.get("APPLY") != "1":
        print("Set APPLY=1 and fill .env to actually upload.")
        return 2
    print(upload(payload))
    return 0


if __name__ == "__main__":
    sys.exit(main())

