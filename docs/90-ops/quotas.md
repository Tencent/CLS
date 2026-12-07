---
title: 规格与限制
question: CLS 有什么上限？
outputs: ["配额清单"]
official: https://cloud.tencent.com/document/product/614/70341
verified: 2026-12-07
tags: [ops, quota]
status: ga
---

# 规格与限制

| 项 | 限制（示例，以官网为准） |
| --- | --- |
| 单条日志大小 | 有上限，超限需拆分 |
| 写入 QPS | 按分区/主题 |
| 检索并发 | 有限制 |
| 保留天数 | 可配置，有上限 |
| 分区数 | 主题自动分裂上限 |

超限通常返回 `LimitExceeded`。

> 具体数值以官网为准：[规格与限制](https://cloud.tencent.com/document/product/614/70341)。

