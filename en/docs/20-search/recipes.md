---
title: 50 query recipes
question: Give me ready-to-use CLS queries
outputs: ["Reusable queries by scenario"]
official: https://cloud.tencent.com/document/product/614/103751
verified: 2026-12-07
tags: [search, recipes]
status: ga
---

# 50 query recipes

Field names (`status`, `uri`, `latency`, `level`, `ip`, `user_id`, `message`)
assume they are indexed; replace with your own.

## Error rate & status codes

1. All errors: `status:>=500`
2. Status distribution: `* | SELECT status, count(*) AS c GROUP BY status ORDER BY c DESC`
3. Errors per minute: `status:>=500 | SELECT histogram(__TIMESTAMP__, interval 1 minute) AS t, count(*) AS c GROUP BY t ORDER BY t`
4. 5xx ratio: `* | SELECT round(count_if(status>=500)*1.0/count(*),4) AS err_rate`
5. Top 404 endpoints: `status:404 | SELECT uri, count(*) AS c GROUP BY uri ORDER BY c DESC LIMIT 10`

## Latency

6. P99: `* | SELECT approx_percentile(latency, 0.99) AS p99`
7. Slow endpoints: `* | SELECT uri, approx_percentile(latency,0.95) AS p95 GROUP BY uri ORDER BY p95 DESC LIMIT 10`
8. Timeouts: `latency:>3000 | SELECT count(*) AS c`
9. Latency buckets: `* | SELECT histogram(latency, interval 100) AS bucket, count(*) AS c GROUP BY bucket ORDER BY bucket`
10. Avg by endpoint: `* | SELECT uri, avg(latency) AS avg_l GROUP BY uri ORDER BY avg_l DESC`

## Top N & sources

11. Top source IPs: `* | SELECT ip, count(*) AS c GROUP BY ip ORDER BY c DESC LIMIT 20`
12. Top users: `* | SELECT user_id, count(*) AS c GROUP BY user_id ORDER BY c DESC LIMIT 20`
13. Hot endpoints: `* | SELECT uri, count(*) AS c GROUP BY uri ORDER BY c DESC LIMIT 10`
14. IP spike: `* | SELECT ip, count(*) AS c GROUP BY ip HAVING c > 1000 ORDER BY c DESC`

## Nginx / gateway

15. 2xx count: `status:[200 TO 299] | SELECT count(*) AS c`
16. Non-200: `NOT status:200 | SELECT uri, status, count(*) AS c GROUP BY uri,status ORDER BY c DESC LIMIT 20`
17. Slow upstream: `upstream_time:>1 | SELECT uri, upstream_time ORDER BY upstream_time DESC LIMIT 10`
18. QPS: `* | SELECT histogram(__TIMESTAMP__, interval 1 second) AS t, count(*) AS qps GROUP BY t`

## JSON fields

19. JSON scalar: `* | SELECT json_extract_scalar(body, '$.uid') AS uid LIMIT 10`
20. Group by JSON: `* | SELECT json_extract_scalar(body,'$.app') AS app, count(*) AS c GROUP BY app`
21. Array length filter: `* | SELECT count(*) AS c WHERE json_array_length(body,'$.tags') > 2`

## Anomalies & keywords

22. Error clustering: `level:ERROR | SELECT message, count(*) AS c GROUP BY message ORDER BY c DESC LIMIT 20`
23. Exceptions: `"Exception" OR "Panic" OR "Traceback"`
24. Heartbeat filter: `NOT message:"heartbeat"`
25. Keyword count: `* | SELECT count_if(message LIKE '%timeout%') AS timeouts`

## Period-over-period

26. Today vs yesterday: `* | SELECT count(*) AS c, date_format(__TIMESTAMP__,'%Y-%m-%d') AS d GROUP BY d ORDER BY d DESC LIMIT 2`
27. Growth: fetch two window counts, compute difference downstream.

## Security audit

28. Login failures: `"login failed" | SELECT ip, count(*) AS c GROUP BY ip ORDER BY c DESC LIMIT 50`
29. High-risk ops: `action:DELETE OR action:DROP OR action:rm`
30. Permission changes: `action:"UpdateRole" OR action:"AttachPolicy"`

## Cost & ops

31. Write volume estimate: `* | SELECT count(*) AS c`
32. Partition hotspots: `* | SELECT __SOURCE__, count(*) AS c GROUP BY __SOURCE__ ORDER BY c DESC`
33. Empty topic: check time range first, then ingest config.

These are skeletons; adapt field names. See
[SQL 案例](https://cloud.tencent.com/document/product/614/103751).

