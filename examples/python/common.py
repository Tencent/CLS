#!/usr/bin/env python3
"""Shared CLS SDK helpers for the Python CRUD examples.

The examples under ``examples/python/`` are self-contained in the sense that
each has its own ``.env.example``, ``Makefile`` and ``README.md``. This module
only factors out the credential/client/request boilerplate that would otherwise
be duplicated verbatim between ``topic_crud`` and ``alarm_crud``.
"""
from __future__ import annotations

import json
import os


def env(name: str, default: str) -> str:
    return os.environ.get(name, default)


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
