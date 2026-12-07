---
title: 使用 Kafka 协议上传
question: 我走 Kafka 协议怎么把日志送到 CLS？
outputs: ["Kafka 生产端配置"]
official: https://cloud.tencent.com/document/product/614/64157
verified: 2026-12-07
tags: [ingest, kafka]
status: ga
---

# 使用 Kafka 协议上传

CLS 提供 Kafka 协议接入点，业务可用现成 Kafka 客户端写入。

## 映射

| Kafka 概念 | CLS 概念 |
| --- | --- |
| bootstrap server | CLS 提供的接入地址 |
| topic | 日志主题 |
| key | 分区路由键 |

## 生产端建议

- `acks=1` 平衡可靠性与吞吐。
- 开启批量与压缩（`compression.type=lz4`）。
- key 均匀，避免分区热点。

## 鉴权

使用 `<SecretId>/<SecretKey>` 做 SASL 鉴权（以官方支持为准）。

> 示例见 `examples/go/kafka_producer`、`examples/node/kafka_producer`。
> 详见官网：[使用 Kafka 协议上传日志](https://cloud.tencent.com/document/product/614/64157)。

