---
title: Dashboards
question: How do I build a log dashboard?
outputs: ["Chart selection and dashboard config"]
official: https://cloud.tencent.com/document/product/614/74519
verified: 2026-12-07
tags: [observe, dashboard]
status: ga
---

# Dashboards

## Chart selection

| Chart | Fit |
| --- | --- |
| Line | Time trends (QPS, errors) |
| Bar | Category comparison (Top endpoints) |
| Pie | Share (status distribution) |
| Table | Detail list |
| Number | Key metric |

## Three copyable dashboards

1. **Nginx availability**: QPS line + non-200 ratio + slow endpoints table.
2. **App error rate**: error line + top error endpoints + keyword clustering.
3. **Cost trend**: write volume + storage + partitions.

See [仪表盘](https://cloud.tencent.com/document/product/614/74519).

