---
title: 索引调优
question: 查询慢、索引太贵怎么办？
outputs: ["索引裁剪决策"]
official: https://cloud.tencent.com/document/product/614/50922
verified: 2026-12-07
tags: [search, index, cost]
status: ga
---

# 索引调优

索引是把双刃剑：多了查询快但贵，少了便宜但查不到。

## 决策表

| 字段 | 建议 | 原因 |
| --- | --- | --- |
| 日志正文 | 按需开全文 | 最贵，debug 日志可关 |
| `status`、`level` | 键值索引 | 高频精确过滤 |
| `uri`、`ip` | 键值索引 | 高频分组 |
| `user_id`、`trace_id` | 键值索引 | 高频精确匹配 |
| 大 JSON 正文 | 只对关键子字段建 JSON 索引 | 减少索引量 |
| 时间字段 | 默认 | 由 `__TIMESTAMP__` 处理 |

## 常见错误

- 所有字段都开全文索引 → 成本爆炸。
- 需要精确匹配的字段只建了全文 → 查不到或误命中。
- 字段类型选错：数字当成文本，范围查询失效。

## 收窄查询的通用动作

1. 先限定时间范围，再限定键值字段，最后才全文。
2. 避免 `*` 全量扫描后做高基数 `GROUP BY`。

详见官网：[索引配置](https://cloud.tencent.com/document/product/614/50922)。

