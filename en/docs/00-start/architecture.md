---
title: Architecture overview
question: What are CLS's architecture, protocols, analytics, storage tiers, alerts, and egress?
outputs: ["Architecture diagram and capability matrices"]
official: https://cloud.tencent.com/product/cls
verified: 2026-12-07
tags: [start, architecture]
status: ga
---

# Architecture overview

This page turns the product architecture diagram into AI-readable structure:
a Mermaid pipeline plus six capability matrices.

## Pipeline

```mermaid
flowchart LR
    subgraph I[Ingestion]
        L1[LogListener]
        L2[Open-source ecosystem]
        L3[Cloud products]
        L4[SDK/API]
    end
    subgraph S[Storage & index]
        S1[Standard]
        S2[Infrequent]
        S3[Metric]
    end
    subgraph A[Analytics]
        A1[CQL]
        A2[SQL 300+ functions]
        A3[Join analysis]
        A4[PromQL]
    end
    subgraph E[Egress]
        O1[COS / CKafka / SCF]
        O2[Kafka protocol]
        O3[Prometheus protocol]
        O4[API/SDK]
    end
    subgraph V[Visualize & alert]
        V1[DataSight]
        V2[Grafana]
        V3[Alert channels]
    end
    I --> S --> A --> E
    A --> V
    E --> O2
```

## Ingestion protocol matrix

| Protocol / way | Fit | Note |
| --- | --- | --- |
| LogListener | Host/self-hosted K8s | Official collector |
| Kafka protocol | Existing Kafka clients | Second-level write |
| Prometheus protocol | Metrics | Prometheus ecosystem |
| API/SDK | Any language | PutLogs/SearchLog |
| Open-source ecosystem | beats, logstash, fluentd, log4j, logback, VictoriaMetrics, OpenTelemetry | Reuse collectors |
| Syslog | Network devices | RFC3164/5424 |
| Windows events | Windows hosts | Event log |
| MySQL etc. | Database logs | On demand |

## Cloud product entry points

| Product | Log type |
| --- | --- |
| CVM | System/app logs |
| TKE / EKS | Container logs |
| SCF | Function logs |
| CDN / CLB | Access logs |
| COS | Operation audit |
| Oceanus / TI-ONE | Compute/training logs |
| Flow logs | Network flow logs |

## Analytics boundaries

| Capability | Note |
| --- | --- |
| CQL | Full-text/key-value, regex, range, boolean |
| SQL | 300+ functions, aggregation, bucketing, JSON, regex |
| Join analysis | Join MySQL/CSV external data |
| PromQL | Time-series on metric topics |

## Storage tiers and flow

| Tier | Use |
| --- | --- |
| Standard | Hot data, realtime search |
| Infrequent | Cold data, lower cost |
| Metric | Scheduled SQL / metric topics |

Hot-to-cold is lifecycle-controlled; scheduled SQL can write back to metric
storage.

## Alert channels

WeCom Work, email, SMS, phone, WeChat, DingTalk, Feishu, custom callback.

## Egress channels

| Channel | Target |
| --- | --- |
| Delivery | COS, CKafka, SCF, DLC, Splunk |
| Kafka protocol | Flink, Spark, ClickHouse, self-hosted Kafka |
| Prometheus protocol | Grafana, VictoriaMetrics |
| API/SDK | Custom consumers |

> Product page: [https://cloud.tencent.com/product/cls](https://cloud.tencent.com/product/cls).

