---
title: 统计分析 SQL
question: CLS 的 SQL 统计怎么写？count、group by、时间字段怎么用？
outputs: ["可执行的 SQL 分析语句"]
official: https://cloud.tencent.com/document/product/614/44062
verified: 2026-12-07
tags: [search, sql]
status: ga
---

# 统计分析 SQL

`|` 之后是 SQL，作用在 `|` 之前筛选出的日志集合上。

## 基本结构

```sql
* | SELECT count(*) AS total
status:500 | SELECT count(*) AS errors GROUP BY uri ORDER BY errors DESC LIMIT 10
```

## 特殊字段

| 字段 | 含义 |
| --- | --- |
| `__TIMESTAMP__` | 日志时间戳 |
| `__SOURCE__` | 来源信息 |

## 高频写法

```sql
-- 总数
* | SELECT count(*) AS total

-- 按分钟分桶的错误率
* | SELECT histogram(__TIMESTAMP__, interval 1 minute) AS t,
          count_if(status>=500) / count(*) AS error_rate
    GROUP BY t ORDER BY t

-- 近似去重（大数据量）
* | SELECT approx_distinct(user_id) AS uv
```

## 取舍

- `count_distinct` 精确但慢，`approx_distinct` 近似但快。
- 大时间范围 + 高基数字段会慢，先收窄 `|` 前条件。

详见官网：[检索分析](https://cloud.tencent.com/document/product/614/44062)。

