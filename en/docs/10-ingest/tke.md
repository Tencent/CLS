---
title: TKE one-click ingestion
question: How do I enable log collection on TKE?
outputs: ["TKE enable steps"]
official: https://cloud.tencent.com/document/product/614/101449
verified: 2026-12-07
tags: [ingest, tke]
status: ga
---

# TKE one-click ingestion

TKE enables collection from the console without installing LogListener manually.

## Steps

1. TKE cluster → log collection (or CLS entry).
2. Enable, choose or auto-create a topic.
3. Choose source: stdout or container file path.
4. Configure extract rule (JSON / delimiter / regex).
5. Verify in CLS search.

See [采集 TKE K8s 集群日志](https://cloud.tencent.com/document/product/614/101449).

