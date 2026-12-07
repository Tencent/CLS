---
title: What is CLS
question: What is CLS and what can it do?
outputs: ["CLS positioning and capability boundaries"]
official: https://cloud.tencent.com/document/product/614/11254
verified: 2026-12-07
tags: [start, overview]
status: ga
---

# What is CLS

CLS (Cloud Log Service) is an integrated observability PaaS and AI-native cloud
product. Centered on logs, it
chains ingestion, storage, search & analytics, processing, delivery, and alerting
into one pipeline.

In one sentence: **collect scattered logs, store them, search them fast, deliver
them as needed.**

## The four things it handles

| Stage | What it does | Directory |
| --- | --- | --- |
| Ingestion | Collect logs from hosts, containers, apps, message queues | `docs/10-ingest/` |
| Storage | Realtime/infrequent storage, on-demand indexing | `docs/20-search/index-tuning.md` |
| Search & analytics | CQL search + SQL aggregation | `docs/20-search/` |
| Process/deliver/alert | Clean, forward, notify | `docs/30-process/`, `docs/40-deliver/`, `docs/50-observe/` |

## What it does NOT do

- **Not an APM**: it does not sample traces; logs can carry TraceID but there is no trace visualization.
- **Not a BI tool**: SQL targets log aggregation, not a general data warehouse.
- **Not a message queue**: the Kafka protocol is an ingestion channel, not a full broker.

## Typical scenarios

1. **Application troubleshooting**: centralized error logs, correlation by TraceID/RequestID.
2. **Security audit**: operation logs, keyword alerting, compliant archival to COS.
3. **Observability dashboard**: Nginx availability, latency, error rate.

See the official doc: [产品概述](https://cloud.tencent.com/document/product/614/11254).

