---
title: 定时 SQL 分析
question: 想定时跑统计、把结果落地，怎么做？
outputs: ["定时 SQL 任务配置"]
official: https://cloud.tencent.com/document/product/614/102533
verified: 2026-12-07
tags: [process, scheduled]
status: ga
---

# 定时 SQL 分析

定时 SQL 按调度表达式周期执行统计，结果可写回主题、投递或通知。

## 调度表达式

使用 Cron 语义（以控制台为准），如每小时：`0 * * * *`。

## 结果落地方式

| 方式 | 适用 |
| --- | --- |
| 写回主题 | 结果再检索/告警 |
| 投递 | 送 COS/CKafka |
| 通知 | 告警联动 |

## 与仪表盘的取舍

- 一次性看趋势 → 仪表盘。
- 需要保留历史结果、做二次加工 → 定时 SQL。

详见官网：[定时 SQL 分析](https://cloud.tencent.com/document/product/614/102533)。

