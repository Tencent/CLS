---
title: 使用 SDK 上传日志
question: 代码里怎么用 SDK 把日志写到 CLS？
outputs: ["最小可跑的上报代码"]
official: https://cloud.tencent.com/document/product/614/67157
verified: 2026-12-07
tags: [ingest, sdk]
status: ga
---

# 使用 SDK 上传日志

写入模型：日志 → LogGroup（一批）→ Topic（主题）→ Partition（分区自动分配）。

## Python 最小示例

```python
from tencentcloud.common import credential
from tencentcloud.cls.v20201016 import cls_client, models

cred = credential.Credential("<SecretId>", "<SecretKey>")
client = cls_client.ClsClient(cred, "<Region>")

req = models.UploadLogRequest()
req.TopicId = "<TopicId>"
req.HashKey = ""          # 可选，用于分区路由
req.CompressType = ""     # 可选 gzip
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
resp = client.UploadLog(req)
print(resp.to_json_string())
```

> 完整可运行版见 `examples/python/put_logs`。SDK 版本与接口以官网为准：
> [使用 SDK 上传日志](https://cloud.tencent.com/document/product/614/67157)。

## 性能建议

- 批量写，单条写延迟高、成本高。
- 失败重试用指数退避，避免雪崩。

