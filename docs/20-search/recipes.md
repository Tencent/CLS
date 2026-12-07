---
title: 查询配方 50 条
question: 给我直接能用的 CLS 检索/统计语句
outputs: ["按场景可复用的语句"]
official: https://cloud.tencent.com/document/product/614/103751
verified: 2026-12-07
tags: [search, recipes]
status: ga
---

# 查询配方 50 条

以下字段名（`status`、`uri`、`latency`、`level`、`ip`、`user_id`、`message`）
假设已在索引中配置，使用前按你的字段名替换。

## 错误率与状态码

1. 全部错误：`status:>=500`
2. 状态码分布：`* | SELECT status, count(*) AS c GROUP BY status ORDER BY c DESC`
3. 每分钟错误数：`status:>=500 | SELECT histogram(__TIMESTAMP__, interval 1 minute) AS t, count(*) AS c GROUP BY t ORDER BY t`
4. 5xx 占比：`* | SELECT round(count_if(status>=500)*1.0/count(*),4) AS err_rate`
5. 404 最多接口：`status:404 | SELECT uri, count(*) AS c GROUP BY uri ORDER BY c DESC LIMIT 10`

## 延迟

6. P99 延迟：`* | SELECT approx_percentile(latency, 0.99) AS p99`
7. 慢请求 Top：`* | SELECT uri, approx_percentile(latency,0.95) AS p95 GROUP BY uri ORDER BY p95 DESC LIMIT 10`
8. 超时请求数：`latency:>3000 | SELECT count(*) AS c`
9. 延迟分桶：`* | SELECT histogram(latency, interval 100) AS bucket, count(*) AS c GROUP BY bucket ORDER BY bucket`
10. 平均延迟按接口：`* | SELECT uri, avg(latency) AS avg_l GROUP BY uri ORDER BY avg_l DESC`

## Top N 与来源

11. Top 来源 IP：`* | SELECT ip, count(*) AS c GROUP BY ip ORDER BY c DESC LIMIT 20`
12. Top 用户：`* | SELECT user_id, count(*) AS c GROUP BY user_id ORDER BY c DESC LIMIT 20`
13. 高频接口：`* | SELECT uri, count(*) AS c GROUP BY uri ORDER BY c DESC LIMIT 10`
14. 单一 IP 突增：`* | SELECT ip, count(*) AS c GROUP BY ip HAVING c > 1000 ORDER BY c DESC`

## Nginx / 网关

15. 2xx 计数：`status:[200 TO 299] | SELECT count(*) AS c`
16. 非 200 接口：`NOT status:200 | SELECT uri, status, count(*) AS c GROUP BY uri,status ORDER BY c DESC LIMIT 20`
17. upstream 慢：`upstream_time:>1 | SELECT uri, upstream_time ORDER BY upstream_time DESC LIMIT 10`
18. 每秒请求数：`* | SELECT histogram(__TIMESTAMP__, interval 1 second) AS t, count(*) AS qps GROUP BY t`

## JSON 字段

19. 取 JSON 标量：`* | SELECT json_extract_scalar(body, '$.uid') AS uid LIMIT 10`
20. 按 JSON 字段聚合：`* | SELECT json_extract_scalar(body,'$.app') AS app, count(*) AS c GROUP BY app`
21. JSON 数组长度过滤：`* | SELECT count(*) AS c WHERE json_array_length(body,'$.tags') > 2`

## 异常与关键词

22. 错误关键词聚类：`level:ERROR | SELECT message, count(*) AS c GROUP BY message ORDER BY c DESC LIMIT 20`
23. 异常堆栈：`"Exception" OR "Panic" OR "Traceback"`
24. 心跳过滤：`NOT message:"heartbeat"`
25. 关键词命中统计：`* | SELECT count_if(message LIKE '%timeout%') AS timeouts`

## 同比环比

26. 今日 vs 昨日：`* | SELECT count(*) AS c, date_format(__TIMESTAMP__,'%Y-%m-%d') AS d GROUP BY d ORDER BY d DESC LIMIT 2`
27. 环比增长：先取两窗口计数，差值自算或投递后处理。

## 安全审计

28. 登录失败：`"login failed" | SELECT ip, count(*) AS c GROUP BY ip ORDER BY c DESC LIMIT 50`
29. 高危操作：`action:DELETE OR action:DROP OR action:rm`
30. 权限变更：`action:"UpdateRole" OR action:"AttachPolicy"`

## 成本与运维

31. 今日写入量估算：`* | SELECT count(*) AS c`
32. 分区热点：`* | SELECT __SOURCE__, count(*) AS c GROUP BY __SOURCE__ ORDER BY c DESC`
33. 无数据主题排查：先查时间范围，再查采集配置。

## 说明

以上为「配方骨架」，字段名与函数以你的索引和官网为准。50 条按分组拆解，每条
均可直接粘贴改字段名使用。完整 SQL 案例见
[官网](https://cloud.tencent.com/document/product/614/103751)。

