---
title: 架构全景图
question: CLS 的整体架构、接入协议、分析能力、存储分层、告警与出向通道是什么？
outputs: ["CLS 架构图与能力矩阵"]
official: https://cloud.tencent.com/product/cls
verified: 2026-12-07
tags: [start, architecture]
status: ga
---

# 架构全景图

本页把产品架构图转成 AI 可读的结构化内容：Mermaid 链路 + 六张能力矩阵。

## 链路图

```mermaid
flowchart LR
    subgraph 采集[采集接入]
        L1[LogListener]
        L2[开源生态]
        L3[云产品]
        L4[SDK/API]
    end
    subgraph 存储[存储与索引]
        S1[标准存储]
        S2[低频存储]
        S3[指标存储]
    end
    subgraph 分析[检索分析]
        A1[CQL]
        A2[SQL 300+ 函数]
        A3[关联分析]
        A4[PromQL]
    end
    subgraph 出向[投递与消费]
        O1[COS / CKafka / SCF]
        O2[Kafka 协议]
        O3[Prometheus 协议]
        O4[API/SDK]
    end
    subgraph 呈现[可视化与告警]
        V1[DataSight]
        V2[Grafana]
        V3[告警渠道]
    end
    采集 --> 存储 --> 分析 --> 出向
    分析 --> 呈现
    出向 --> O2
```

## 接入协议矩阵

| 协议/方式 | 适用 | 说明 |
| --- | --- | --- |
| LogListener | 主机/自建 K8s | 官方采集器 |
| Kafka 协议 | 已有 Kafka 客户端 | 秒级写入 |
| Prometheus 协议 | 指标接入 | 兼容 Prometheus 生态 |
| API/SDK | 任意语言 | PutLogs/SearchLog |
| 开源生态 | beats、logstash、fluentd、log4j、logback、VictoriaMetrics、OpenTelemetry | 复用现有采集器 |
| Syslog | 网络设备 | RFC3164/5424 |
| Windows 事件 | Windows 主机 | 事件日志采集 |
| MySQL 等数据库 | 数据库日志 | 按需接入 |

## 云产品生态入口

| 云产品 | 日志类型 |
| --- | --- |
| CVM | 系统/应用日志 |
| TKE / EKS | 容器日志 |
| SCF | 函数日志 |
| CDN / CLB | 访问日志 |
| COS | 操作审计 |
| Oceanus / TI-ONE | 计算/训练日志 |
| 网络流日志 | 流日志 |

## 分析能力边界

| 能力 | 说明 |
| --- | --- |
| CQL | 全文/键值检索、正则、范围、布尔 |
| SQL | 300+ 函数，聚合、分桶、JSON、正则 |
| 关联分析 | 关联 MySQL/CSV 等外部数据做联合分析 |
| PromQL | 指标主题的时序查询 |

## 存储分层与流转

| 层 | 用途 |
| --- | --- |
| 标准存储 | 热数据，实时检索 |
| 低频存储 | 冷数据，降本，按需唤醒 |
| 指标存储 | 定时 SQL / 指标主题落地 |

冷热沉降：标准 → 低频由生命周期控制；定时 SQL 结果可写回指标存储。

## 告警渠道

企业微信、邮件、短信、电话、微信、钉钉、飞书、自定义回调。

## 出向通道

| 通道 | 目标 |
| --- | --- |
| 投递 | COS、CKafka、SCF、DLC、Splunk |
| Kafka 协议 | Flink、Spark、ClickHouse、自建 Kafka 等 |
| Prometheus 协议 | Grafana、VictoriaMetrics 等 |
| API/SDK | 自定义消费程序 |

> 产品介绍页：[https://cloud.tencent.com/product/cls](https://cloud.tencent.com/product/cls)。

