---
title: SQL function cheat sheet
question: What date, JSON, regex, and aggregate functions exist?
outputs: ["Function signatures and examples"]
official: https://cloud.tencent.com/document/product/614/44063
verified: 2026-12-07
tags: [search, sql, functions]
status: ga
---

# SQL function cheat sheet

## Date/time

| Function | Use | Example |
| --- | --- | --- |
| `histogram(field, interval N unit)` | Time buckets | `histogram(__TIMESTAMP__, interval 1 minute)` |
| `date_format(ts, fmt)` | Format | `date_format(__TIMESTAMP__, '%Y-%m-%d')` |

## String

| Function | Use | Example |
| --- | --- | --- |
| `concat(a, b)` | Join | `concat('code=', code)` |
| `lower(s)` / `upper(s)` | Case | `lower(uri)` |
| `substr(s, i, n)` | Substring | `substr(uri, 1, 20)` |
| `split(s, sep, idx)` | Split, take idx | `split(path, '/', 2)` |

## JSON

| Function | Use | Example |
| --- | --- | --- |
| `json_extract_scalar(j, '$.k')` | Scalar | `json_extract_scalar(body, '$.uid')` |
| `json_array_length(j, '$.list')` | Array length | `json_array_length(body, '$.tags')` |

## Aggregation

| Function | Use | Example |
| --- | --- | --- |
| `count(*)` | Count | `count(*)` |
| `count_if(cond)` | Conditional count | `count_if(status>=500)` |
| `avg(x)` / `sum(x)` / `min(x)` / `max(x)` | Basic | `avg(latency)` |
| `approx_percentile(x, p)` | Approx quantile | `approx_percentile(latency, 0.95)` |
| `approx_distinct(x)` | Approx distinct | `approx_distinct(ip)` |

See [SQL 函数](https://cloud.tencent.com/document/product/614/44063) for the full list.

