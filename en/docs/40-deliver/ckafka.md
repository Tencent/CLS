---
title: Deliver to CKafka
question: How do I ship logs to a message queue for re-consumption?
outputs: ["CKafka delivery config"]
official: https://cloud.tencent.com/document/product/614/14034
verified: 2026-12-07
tags: [deliver, ckafka]
status: ga
---

# Deliver to CKafka

For downstream realtime pipelines.

## Notes

- Topic mapping: one topic can deliver to one or more Kafka topics.
- Consumer groups: independent groups per consumer.
- Lag: compare consume speed vs deliver speed.

See [投递到 CKafka](https://cloud.tencent.com/document/product/614/14034).

