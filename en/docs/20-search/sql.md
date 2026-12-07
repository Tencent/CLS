---
title: SQL analytics
question: How do I write count, group by, and time queries?
outputs: ["Executable SQL queries"]
official: https://cloud.tencent.com/document/product/614/44062
verified: 2026-12-07
tags: [search, sql]
status: ga
---

# SQL analytics

The part after `|` is SQL, applied to the logs filtered before `|`.

## Structure

```sql
* | SELECT count(*) AS total
status:500 | SELECT count(*) AS errors GROUP BY uri ORDER BY errors DESC LIMIT 10
```

## Special fields

| Field | Meaning |
| --- | --- |
| `__TIMESTAMP__` | Log timestamp |
| `__SOURCE__` | Source info |

## Common queries

```sql
* | SELECT count(*) AS total

* | SELECT histogram(__TIMESTAMP__, interval 1 minute) AS t,
          count_if(status>=500) / count(*) AS error_rate
    GROUP BY t ORDER BY t

* | SELECT approx_distinct(user_id) AS uv
```

## Trade-offs

- `count_distinct` is exact but slow; `approx_distinct` is approximate but fast.
- Large time range + high cardinality is slow; narrow the filter first.

See [检索分析](https://cloud.tencent.com/document/product/614/44062).

