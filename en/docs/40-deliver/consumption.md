---
title: Consume logs directly
question: How do I consume CLS logs from my own program?
outputs: ["Consumer group / cursor / resume"]
official: https://cloud.tencent.com/document/product/614/14034
verified: 2026-12-07
tags: [deliver, consume]
status: ga
---

# Consume logs directly

## Model

- Consumer group: shared by consumers.
- Cursor: records position.
- Concurrency: per partition.

## Direct consume vs deliver

| Dimension | Direct consume | Deliver to CKafka |
| --- | --- | --- |
| Realtime | High | Slight latency |
| Ops | Manage cursors | Reuse Kafka ecosystem |
| Fit | Light consumption | Complex downstream |

## Resume

Save the cursor; resume from last position on recovery.

See [投递与消费](https://cloud.tencent.com/document/product/614/14034).

