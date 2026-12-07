---
title: 直接消费日志
question: 我程序里怎么直接消费 CLS 日志？
outputs: ["消费组/游标/断点续传方案"]
official: https://cloud.tencent.com/document/product/614/14034
verified: 2026-12-07
tags: [deliver, consume]
status: ga
---

# 直接消费日志

## 消费模型

- 消费组：多个消费者共享。
- 游标：记录消费位置。
- 并发：按分区并发。

## 与投递的取舍

| 维度 | 直接消费 | 投递 CKafka |
| --- | --- | --- |
| 实时性 | 高 | 略高延迟 |
| 运维 | 需管理游标 | 复用 Kafka 生态 |
| 适用 | 轻量消费 | 复杂下游 |

## 断点续传

保存游标，异常恢复后从上次位置继续。

详见官网：[投递与消费](https://cloud.tencent.com/document/product/614/14034)。

