---
title: Scheduled SQL
question: How do I run scheduled aggregation and persist results?
outputs: ["Scheduled SQL task config"]
official: https://cloud.tencent.com/document/product/614/102533
verified: 2026-12-07
tags: [process, scheduled]
status: ga
---

# Scheduled SQL

Runs aggregation on a cron schedule; results can be written back, delivered, or
notified.

## Schedule

Cron semantics (per console), e.g. hourly `0 * * * *`.

## Sinks

| Sink | Fit |
| --- | --- |
| Write back to topic | Re-search / alert |
| Deliver | COS / CKafka |
| Notify | Alert linkage |

See [定时 SQL 分析](https://cloud.tencent.com/document/product/614/102533).

