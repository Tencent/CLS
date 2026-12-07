---
title: 计费与成本归因
question: 钱花在哪？怎么按主题归因成本？
outputs: ["成本归因方案"]
official: https://cloud.tencent.com/document/product/614/45801
verified: 2026-12-07
tags: [ops, billing]
status: ga
---

# 计费与成本归因

## 成本归因

- 给主题打 tag（部门/应用/环境）。
- 按 tag 分账，定位成本大户。

## 省钱前后对比

| 动作 | 效果 |
| --- | --- |
| 关闭 debug 正文索引 | 索引量大幅下降 |
| 历史转低频存储 | 存储单价下降 |
| 采集端丢弃无用日志 | 全程成本下降 |

详见官网：[计费概述](https://cloud.tencent.com/document/product/614/45801)。

