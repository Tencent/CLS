---
title: 仪表盘
question: 怎么做一块日志看板？
outputs: ["图表类型选择与看板配置"]
official: https://cloud.tencent.com/document/product/614/74519
verified: 2026-12-07
tags: [observe, dashboard]
status: ga
---

# 仪表盘

## 图表类型选择

| 图表 | 适用 |
| --- | --- |
| 折线 | 时间趋势（QPS、错误数） |
| 柱状 | 分类对比（Top 接口） |
| 饼图 | 占比（状态码分布） |
| 表格 | 明细清单 |
| 数字 | 关键指标（今日错误率） |

## 三个可直接抄的看板

1. **Nginx 可用性**：QPS 折线 + 非 200 占比 + Top 慢接口表格。
2. **应用错误率**：错误数折线 + 错误 Top 接口 + 异常关键词聚类。
3. **成本趋势**：写入量折线 + 存储量折线 + 分区数。

## 变量与联动

使用仪表盘变量（地域/环境/应用）实现多维度切换，图表间联动过滤。

详见官网：[仪表盘](https://cloud.tencent.com/document/product/614/74519)。

