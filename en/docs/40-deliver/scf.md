---
title: Deliver to SCF
question: How do I trigger functions with logs?
outputs: ["SCF trigger and event shape"]
official: https://cloud.tencent.com/document/product/614/14034
verified: 2026-12-07
tags: [deliver, scf]
status: ga
---

# Deliver to SCF

Logs trigger a function for realtime alerting and light processing.

## Event shape (example)

```json
{
  "cls": {
    "topicId": "<TopicId>",
    "logs": [{"time": 1700000000, "content": "..."}]
  }
}
```

## Idempotency

SCF may retry; processing must be idempotent (dedupe by log unique ID/hash).

See [投递到 SCF](https://cloud.tencent.com/document/product/614/14034).

