---
title: 高频 SQL 函数速查
question: CLS 有哪些 SQL 函数？日期、JSON、正则、聚合怎么写？
outputs: ["函数签名与示例"]
official: https://cloud.tencent.com/document/product/614/44063
verified: 2026-12-07
tags: [search, sql, functions]
status: ga
---

# 高频 SQL 函数速查

## 日期时间

| 函数 | 作用 | 示例 |
| --- | --- | --- |
| `histogram(field, interval N unit)` | 时间分桶 | `histogram(__TIMESTAMP__, interval 1 minute)` |
| `date_format(ts, fmt)` | 格式化 | `date_format(__TIMESTAMP__, '%Y-%m-%d')` |

## 字符串

| 函数 | 作用 | 示例 |
| --- | --- | --- |
| `concat(a, b)` | 拼接 | `concat('code=', code)` |
| `lower(s)` / `upper(s)` | 大小写 | `lower(uri)` |
| `substr(s, i, n)` | 截取 | `substr(uri, 1, 20)` |
| `split(s, sep, idx)` | 分割取第 idx | `split(path, '/', 2)` |

## JSON

| 函数 | 作用 | 示例 |
| --- | --- | --- |
| `json_extract_scalar(j, '$.k')` | 取标量 | `json_extract_scalar(body, '$.uid')` |
| `json_array_length(j, '$.list')` | 数组长度 | `json_array_length(body, '$.tags')` |

## 聚合

| 函数 | 作用 | 示例 |
| --- | --- | --- |
| `count(*)` | 计数 | `count(*)` |
| `count_if(cond)` | 条件计数 | `count_if(status>=500)` |
| `avg(x)` / `sum(x)` / `min(x)` / `max(x)` | 基础聚合 | `avg(latency)` |
| `approx_percentile(x, p)` | 近似分位 | `approx_percentile(latency, 0.95)` |
| `approx_distinct(x)` | 近似去重 | `approx_distinct(ip)` |

> 完整函数与参数以官网为准：[SQL 函数](https://cloud.tencent.com/document/product/614/44063)。

