---
title: Ingestion decision tree
question: Which ingestion method should I use?
outputs: ["Recommended method and rationale"]
official: https://cloud.tencent.com/document/product/614/33494
verified: 2026-12-07
tags: [ingest, decision]
status: ga
---

# Ingestion decision tree

```mermaid
flowchart TD
    A[Where are logs] --> B{Runtime}
    B -->|Host| C[LogListener]
    B -->|Self-hosted K8s| D[CRD / Console]
    B -->|TKE| E[TKE one-click]
    B -->|Serverless/custom| F{SDK available?}
    F -->|Yes| G[SDK upload]
    F -->|No / existing collector| H[FluentBit/Logstash/Kafka]
    A -->|Network devices| I[Syslog]
    A -->|Historical files| J[Import]
```

## Comparison

| Method | Fit | Component | Latency | Doc |
| --- | --- | --- | --- | --- |
| LogListener | Host/self-hosted K8s | Yes | seconds | `loglistener.md` |
| CRD | Self-hosted K8s GitOps | LogListener | seconds | `kubernetes.md` |
| TKE one-click | Managed K8s | No | seconds | `tke.md` |
| SDK | In-app logging | Yes | realtime | `sdk-upload.md` |
| API | No SDK | No | realtime | `api-upload.md` |
| Appender | Java zero-change | Yes | realtime | `appender.md` |
| FluentBit/Logstash | Existing collector | Yes | seconds | `fluentbit.md`/`logstash.md` |
| Syslog | Network devices | No | seconds | `syslog.md` |
| Kafka | Message channel | No | seconds | `kafka.md` |
| Import | Historical files | No | minutes | `data-import.md` |

See [采集概述](https://cloud.tencent.com/document/product/614/33494).

