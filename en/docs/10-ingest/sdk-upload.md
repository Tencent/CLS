---
title: Upload logs with SDK
question: How do I write logs to CLS from code?
outputs: ["Minimal runnable upload code"]
official: https://cloud.tencent.com/document/product/614/67157
verified: 2026-12-07
tags: [ingest, sdk]
status: ga
---

# Upload logs with SDK

Write model: log → LogGroup (batch) → Topic → Partition (auto).

## Python minimal example

```python
from tencentcloud.common import credential
from tencentcloud.cls.v20201016 import cls_client, models

cred = credential.Credential("<SecretId>", "<SecretKey>")
client = cls_client.ClsClient(cred, "<Region>")

req = models.UploadLogRequest()
req.TopicId = "<TopicId>"
req.LogGroupList = [
    {
        "Logs": [
            {"Time": 1700000000, "Contents": [
                {"Key": "level", "Value": "INFO"},
                {"Key": "message", "Value": "hello"},
            ]},
        ],
    }
]
print(client.UploadLog(req).to_json_string())
```

> Runnable version in `examples/python/put_logs`. See
> [使用 SDK 上传日志](https://cloud.tencent.com/document/product/614/67157).

## Performance

- Batch writes; single-record writes are slow and costly.
- Retry with exponential backoff.

