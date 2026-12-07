---
title: Delivery matrix
question: Where should I ship my logs, and what are the trade-offs?
outputs: ["Delivery target selection"]
official: https://cloud.tencent.com/document/product/614/14034
verified: 2026-12-07
tags: [deliver]
status: ga
---

# Delivery matrix

| Target | Fit | Latency | Compress | Pitfall |
| --- | --- | --- | --- | --- |
| COS | Archive, compliance | minutes | yes | File/partition rules |
| CKafka | Realtime re-consume | seconds | optional | Consumer lag |
| SCF | Function triggers | seconds | no | Idempotency |
| DLC | Data lake | minutes | yes | Schema management |
| Splunk/ES | Existing platform | varies | varies | Format conversion |

Beyond delivery tasks, there are three egress channels:

| Channel | Downstream examples | Fit |
| --- | --- | --- |
| Kafka protocol | Flink, Spark, ClickHouse, self-hosted Kafka | Realtime streaming |
| Prometheus protocol | Grafana, VictoriaMetrics | Metric consumption |
| API/SDK | Custom programs | Custom consumption |

See [投递与消费](https://cloud.tencent.com/document/product/614/14034).

