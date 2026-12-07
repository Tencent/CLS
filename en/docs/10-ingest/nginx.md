---
title: Collect Nginx access logs
question: How do I collect Nginx logs and extract fields?
outputs: ["Nginx log format and index mapping"]
official: https://cloud.tencent.com/document/product/614/37735
verified: 2026-12-07
tags: [ingest, nginx]
status: ga
---

# Collect Nginx access logs

## Log format

```nginx
log_format main '$remote_addr [$time_local] "$request" '
                '$status $body_bytes_sent "$http_referer" '
                '"$http_user_agent" $request_time $upstream_response_time';
```

## Field mapping

| Field | Meaning | Suggested index |
| --- | --- | --- |
| `remote_addr` | Source IP | key-value |
| `status` | Status code | key-value |
| `request` | Request line | full-text |
| `request_time` | Total time | key-value (numeric) |
| `upstream_response_time` | Upstream time | key-value (numeric) |

See [采集 Nginx 访问日志](https://cloud.tencent.com/document/product/614/37735).

