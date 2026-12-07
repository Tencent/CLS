---
title: Capability map
question: What capabilities does CLS have?
outputs: ["Capability list and status"]
official: https://cloud.tencent.com/document/product/614/11265
verified: 2026-12-07
tags: [start, capability]
status: ga
---

# Capability map

```mermaid
flowchart LR
    A[Ingest] --> B[Store]
    B --> C[Search & SQL]
    B --> D[Process]
    C --> E[Visualize & Alert]
    D --> B
    D --> F[Deliver]
    B --> F
    E --> G[AI: MCP / Skill]
    C --> G
```

## Capability matrix

| Block | Includes | Status | Directory |
| --- | --- | --- | --- |
| Ingestion | LogListener, K8s/TKE, SDK, API, Appender, FluentBit, Logstash, Syslog, Kafka, Nginx, import | ga | `10-ingest/` |
| Storage & index | Realtime/infrequent storage, full-text/key-value/delimiter/JSON indexes | ga | `20-search/` |
| Search & analytics | CQL, SQL, aggregations | ga | `20-search/` |
| Processing | Mask, extract, route, scheduled SQL | ga | `30-process/` |
| Delivery | COS, CKafka, SCF, DLC, Splunk | ga | `40-deliver/` |
| Visualize & alert | Dashboards, alarms, metrics, resource graph | ga | `50-observe/` |
| AI | MCP Server, Skill, NL query | ga | `60-ai/` |

`status`: `ga` generally available, `beta`, `unsupported`. See
[产品优势](https://cloud.tencent.com/document/product/614/11265).

