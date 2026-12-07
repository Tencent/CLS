---
title: 能力全景图
question: CLS 有哪些能力？能帮我干什么？
outputs: ["CLS 能力清单与状态"]
official: https://cloud.tencent.com/document/product/614/11265
verified: 2026-12-07
tags: [start, capability]
status: ga
---

# 能力全景图

```mermaid
flowchart LR
    A[采集 Ingest] --> B[存储 Store]
    B --> C[检索分析 Search & SQL]
    B --> D[数据加工 Process]
    C --> E[可视化/告警 Observe]
    D --> B
    D --> F[投递 Deliver]
    B --> F
    E --> G[AI: MCP / Skill]
    C --> G
```

## 能力矩阵

| 能力块 | 包含 | 状态 | 目录 |
| --- | --- | --- | --- |
| 采集接入 | LogListener、K8s/TKE、SDK、API、Appender、FluentBit、Logstash、Syslog、Kafka、Nginx、数据导入 | ga | `10-ingest/` |
| 存储与索引 | 实时/低频存储、全文/键值/分隔符/JSON 索引 | ga | `20-search/` |
| 检索分析 | CQL、SQL、聚合函数 | ga | `20-search/` |
| 数据加工 | 脱敏、提取、分发、定时 SQL | ga | `30-process/` |
| 投递消费 | COS、CKafka、SCF、DLC、Splunk | ga | `40-deliver/` |
| 可视化告警 | 仪表盘、告警、指标、资源图谱 | ga | `50-observe/` |
| AI 能力 | MCP Server、Skill、自然语言查询 | ga | `60-ai/` |

`status` 取值：`ga` 已正式、`beta` 邀测、`unsupported` 不支持。能力以官网最新
为准，详见官网：[产品优势](https://cloud.tencent.com/document/product/614/11265)。

