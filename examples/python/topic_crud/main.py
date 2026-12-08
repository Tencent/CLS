#!/usr/bin/env python3
"""Topic CRUD: create / describe / modify / delete a log topic via the CLS SDK.

Dry-run (default) prints the request shapes and sends nothing. Fill `.env`
and set `APPLY=1` to really call the API. `CLS_ACTION` picks one step;
`all` chains create -> describe -> modify -> delete and cleans up after itself.
"""
from __future__ import annotations

import json
import os
import sys

try:
    from dotenv import load_dotenv

    load_dotenv()
except ImportError:
    pass


def env(name: str, default: str) -> str:
    return os.environ.get(name, default)


def build_requests() -> dict[str, dict]:
    logset_id = env("CLS_LOGSET_ID", "<LogsetId>")
    topic_name = env("CLS_TOPIC_NAME", "example-topic")
    return {
        "CreateTopic": {
            "LogsetId": logset_id,
            "TopicName": topic_name,
            "PartitionCount": 1,
            "Period": int(env("CLS_PERIOD", "30")),
            "StorageType": env("CLS_STORAGE_TYPE", "hot"),
        },
        "DescribeTopics": {
            "Filters": [{"Key": "logsetId", "Values": [logset_id]}],
            "Limit": 20,
        },
        "ModifyTopic": {
            "TopicId": env("CLS_TOPIC_ID", "<TopicId>"),
            "TopicName": f"{topic_name}-renamed",
        },
        "DeleteTopic": {
            "TopicId": env("CLS_TOPIC_ID", "<TopicId>"),
        },
    }


def make_client():
    from tencentcloud.common import credential
    from tencentcloud.cls.v20201016 import cls_client

    cred = credential.Credential(
        os.environ["TENCENTCLOUD_SECRET_ID"],
        os.environ["TENCENTCLOUD_SECRET_KEY"],
    )
    return cls_client.ClsClient(cred, os.environ["TENCENTCLOUD_REGION"])


def call(action: str, payload: dict) -> dict:
    from tencentcloud.cls.v20201016 import models

    client = make_client()
    req = getattr(models, f"{action}Request")()
    req.from_json_string(json.dumps(payload))
    resp = getattr(client, action)(req)
    return json.loads(resp.to_json_string())


def run_all() -> int:
    requests = build_requests()
    created = call("CreateTopic", requests["CreateTopic"])
    topic_id = created.get("TopicId")
    print(f"[create] TopicId={topic_id}")

    described = call("DescribeTopics", requests["DescribeTopics"])
    print(f"[describe] TotalCount={described.get('TotalCount')}")

    modify = dict(requests["ModifyTopic"])
    modify["TopicId"] = topic_id
    call("ModifyTopic", modify)
    print("[modify] ok")

    call("DeleteTopic", {"TopicId": topic_id})
    print("[delete] ok")
    return 0


def main() -> int:
    requests = build_requests()
    if "--dry-run" in sys.argv:
        print(json.dumps(requests, ensure_ascii=False, indent=2))
        print("[dry-run] no request sent.")
        return 0

    action = env("CLS_ACTION", "")
    if action == "all":
        if os.environ.get("APPLY") != "1":
            print("Set APPLY=1 and fill .env to really create/delete a topic.")
            return 2
        return run_all()

    if action not in requests:
        print("Set CLS_ACTION to one of: all, CreateTopic, DescribeTopics, ModifyTopic, DeleteTopic")
        return 2
    if os.environ.get("APPLY") != "1":
        print("Set APPLY=1 and fill .env to actually call the API.")
        return 2
    print(json.dumps(call(action, requests[action]), ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
