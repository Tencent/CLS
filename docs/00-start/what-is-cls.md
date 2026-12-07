---
title: CLS 是什么
question: CLS 是什么？能干什么？
outputs: ["CLS 的定位与能力边界"]
official: https://cloud.tencent.com/document/product/614/11254
verified: 2026-12-07
tags: [start, overview]
status: ga
---

# CLS 是什么

CLS（Cloud Log Service，日志服务）是一体化可观测 PaaS、AI 云原生产品，围绕「日志」这一
主线，把采集、存储、检索分析、加工、投递、告警串成一条链路。

一句话：**把分散在各处的日志收进来，存下来，快速查出来，按需送出去。**

## 它管的四件事

| 环节 | 做什么 | 入口目录 |
| --- | --- | --- |
| 采集 | 从主机、容器、应用、消息队列收日志 | `docs/10-ingest/` |
| 存储 | 实时/低频存储，按需索引 | `docs/20-search/index-tuning.md` |
| 检索分析 | CQL 检索 + SQL 统计 | `docs/20-search/` |
| 加工/投递/告警 | 清洗、转发、通知 | `docs/30-process/`、`docs/40-deliver/`、`docs/50-observe/` |

## 它不做什么

为避免误用，明确边界：

- **不是 APM**：不采样调用链（Trace），日志可关联 TraceID 但不做链路可视化。
- **不是 BI**：SQL 面向日志聚合，不是通用数仓报表。
- **不是消息队列**：Kafka 协议只是「接入通道」，不替代消息中间件的消费语义。

## 典型场景

1. **应用排障**：错误日志集中检索，按 TraceID/RequestID 关联上下文。
2. **安全审计**：操作日志留痕、关键词告警、合规归档到 COS。
3. **可观测大盘**：Nginx 可用性、接口延迟、错误率一站式看板。

详见官网：[产品概述](https://cloud.tencent.com/document/product/614/11254)。

