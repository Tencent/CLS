---
title: 指标主题
question: 指标能不能和日志一起看？
outputs: ["指标主题能力边界"]
official: https://cloud.tencent.com/document/product/614/11254
verified: 2026-12-07
tags: [observe, metrics]
status: ga
---

# 指标主题

CLS 支持指标数据，可兼容 Prometheus 接入方式（以官方支持为准）。

## 能力边界

- 指标与日志主题并存，可联合分析。
- 指标主题面向时序查询，日志主题面向全文/聚合检索。

## 联合使用

- 指标看趋势，日志看明细，用时间/标签关联。
- 告警优先走指标（快），根因下钻走日志（全）。

> 指标能力以官网产品概述最新说明为准。

