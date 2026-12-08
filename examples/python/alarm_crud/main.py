#!/usr/bin/env python3
"""Alarm policy CRUD: create / describe / modify / delete a keyword alarm policy.

Dry-run (default) prints the request shape and sends nothing. Fill `.env` and
set `APPLY=1` to really call the API. `CLS_ACTION` picks one step; `all` chains
create -> describe -> modify -> delete and cleans up after itself.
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
    topic_id = env("CLS_TOPIC_ID", "<TopicId>")
    name = env("CLS_ALARM_NAME", "error-spike")
    notice_ids = env("CLS_ALARM_NOTICE_IDS", "")

    create = {
        "Name": name,
        "AlarmTargets": [
            {
                "TopicId": topic_id,
                "Query": "status:>=500 | SELECT count(*) AS c",
                "Number": 1,
                "StartTimeOffset": -5,
                "EndTimeOffset": 0,
                "SyntaxRule": 1,
            }
        ],
        "MonitorTime": {"Type": "Period", "Time": int(env("CLS_ALARM_PERIOD_MIN", "5"))},
        "Condition": "$1.c > 100",
        "TriggerCount": int(env("CLS_ALARM_TRIGGER_COUNT", "1")),
        "AlarmPeriod": int(env("CLS_ALARM_PERIOD_MIN", "5")),
        "AlarmLevel": int(env("CLS_ALARM_LEVEL", "2")),
        "Status": True,
    }
    if notice_ids:
        create["AlarmNoticeIds"] = [i.strip() for i in notice_ids.split(",") if i.strip()]

    return {
        "CreateAlarm": create,
        "DescribeAlarms": {
            "Filters": [{"Key": "topicId", "Values": [topic_id]}],
            "Limit": 20,
        },
        "ModifyAlarm": {
            "AlarmId": env("CLS_ALARM_ID", "<AlarmId>"),
            "Condition": "$1.c > 200",
            "TriggerCount": 2,
        },
        "DeleteAlarm": {"AlarmId": env("CLS_ALARM_ID", "<AlarmId>")},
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
    created = call("CreateAlarm", requests["CreateAlarm"])
    alarm_id = created.get("AlarmId")
    print(f"[create] AlarmId={alarm_id}")

    described = call("DescribeAlarms", requests["DescribeAlarms"])
    print(f"[describe] TotalCount={described.get('TotalCount')}")

    modify = dict(requests["ModifyAlarm"])
    modify["AlarmId"] = alarm_id
    call("ModifyAlarm", modify)
    print("[modify] ok")

    call("DeleteAlarm", {"AlarmId": alarm_id})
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
            print("Set APPLY=1 and fill .env to really create/delete an alarm.")
            return 2
        return run_all()

    if action not in requests:
        print("Set CLS_ACTION to one of: all, CreateAlarm, DescribeAlarms, ModifyAlarm, DeleteAlarm")
        return 2
    if os.environ.get("APPLY") != "1":
        print("Set APPLY=1 and fill .env to actually call the API.")
        return 2
    print(json.dumps(call(action, requests[action]), ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
