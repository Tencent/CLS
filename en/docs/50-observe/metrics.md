---
title: Metric topics
question: Can metrics and logs be viewed together?
outputs: ["Metric topic boundaries"]
official: https://cloud.tencent.com/document/product/614/11254
verified: 2026-12-07
tags: [observe, metrics]
status: ga
---

# Metric topics

CLS supports metrics, compatible with Prometheus-style ingestion (per official
support).

## Boundaries

- Metric and log topics coexist and can be analyzed together.
- Metric topics serve time-series; log topics serve full-text/aggregation.

## Combined use

- Metrics for trend, logs for detail, correlated by time/labels.
- Alerts on metrics (fast), drill into logs (complete).

