---
title: 投递到 CKafka
question: 怎么把日志送到消息队列做二次消费？
outputs: ["CKafka 投递配置"]
official: https://cloud.tencent.com/document/product/614/14034
verified: 2026-12-07
tags: [deliver, ckafka]
status: ga
---

# 投递到 CKafka

适合下游已有实时消费链路的场景。

## 注意

- Topic 映射：一个主题可投到一个或多个 Kafka topic。
- 消费组：下游消费者各自独立消费组，避免互相影响。
- 积压排查：优先看消费速度 vs 投递速度。

详见官网：[投递到 CKafka](https://cloud.tencent.com/document/product/614/14034)。

