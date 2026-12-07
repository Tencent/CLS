---
title: 投递与消费矩阵
question: 日志要送出去，送哪？各有什么取舍？
outputs: ["投递目标选型"]
official: https://cloud.tencent.com/document/product/614/14034
verified: 2026-12-07
tags: [deliver]
status: ga
---

# 投递与消费矩阵

| 目标 | 适用场景 | 延迟 | 压缩 | 坑 |
| --- | --- | --- | --- | --- |
| COS | 归档、合规、分析 | 分钟级 | 是 | 文件名/分区规则 |
| CKafka | 二次实时消费 | 秒级 | 可选 | 消费组积压 |
| SCF | 触发函数实时处理 | 秒级 | 否 | 幂等设计 |
| DLC | 数据湖分析 | 分钟级 | 是 | schema 管理 |
| Splunk/自建 ES | 已有平台 | 视目标 | 视目标 | 格式转换 |

除「投递任务」外，还有三条出向通道：

| 通道 | 下游示例 | 适用 |
| --- | --- | --- |
| Kafka 协议 | Flink、Spark、ClickHouse、自建 Kafka | 实时流处理 |
| Prometheus 协议 | Grafana、VictoriaMetrics | 指标消费 |
| API/SDK | 自定义程序 | 定制消费 |

详见官网：[投递与消费](https://cloud.tencent.com/document/product/614/14034)。

