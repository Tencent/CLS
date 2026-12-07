---
title: Kafka protocol upload
question: How do I ship logs to CLS over Kafka protocol?
outputs: ["Kafka producer config"]
official: https://cloud.tencent.com/document/product/614/64157
verified: 2026-12-07
tags: [ingest, kafka]
status: ga
---

# Kafka protocol upload

CLS exposes a Kafka-protocol endpoint; apps can write with existing Kafka clients.

## Mapping

| Kafka concept | CLS concept |
| --- | --- |
| bootstrap server | CLS endpoint |
| topic | Log topic |
| key | Partition routing key |

## Producer tips

- `acks=1` balances reliability and throughput.
- Enable batching and `compression.type=lz4`.
- Even keys avoid partition hotspots.

## Auth

Use `<SecretId>/<SecretKey>` for SASL auth (per official support).

> Examples: `examples/go/kafka_producer`, `examples/node/kafka_producer`.
> See [使用 Kafka 协议上传日志](https://cloud.tencent.com/document/product/614/64157).

