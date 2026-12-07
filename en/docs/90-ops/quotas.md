---
title: Quotas & limits
question: What are CLS limits?
outputs: ["Quota list"]
official: https://cloud.tencent.com/document/product/614/70341
verified: 2026-12-07
tags: [ops, quota]
status: ga
---

# Quotas & limits

| Item | Limit (example; check official) |
| --- | --- |
| Single log size | Capped; split if exceeded |
| Write QPS | Per partition/topic |
| Search concurrency | Limited |
| Retention days | Configurable, capped |
| Partitions | Auto-split ceiling |

Exceeding usually returns `LimitExceeded`.

> Exact values: [规格与限制](https://cloud.tencent.com/document/product/614/70341).

