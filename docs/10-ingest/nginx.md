---
title: 采集 Nginx 访问日志
question: Nginx 访问日志怎么采、字段怎么提取？
outputs: ["Nginx 日志格式与索引映射"]
official: https://cloud.tencent.com/document/product/614/37735
verified: 2026-12-07
tags: [ingest, nginx]
status: ga
---

# 采集 Nginx 访问日志

## 日志格式

先统一 Nginx 日志格式：

```nginx
log_format main '$remote_addr [$time_local] "$request" '
                '$status $body_bytes_sent "$http_referer" '
                '"$http_user_agent" $request_time $upstream_response_time';
```

## 字段映射

| 字段 | 含义 | 建议索引 |
| --- | --- | --- |
| `remote_addr` | 来源 IP | 键值 |
| `status` | 状态码 | 键值 |
| `request` | 请求行 | 全文 |
| `request_time` | 总耗时 | 键值(数值) |
| `upstream_response_time` | 上游耗时 | 键值(数值) |

## 一条完整配置

用 LogListener 采集 `/var/log/nginx/access.log`，按空格分隔提取上述字段，再在
索引中开启对应键值索引。

详见官网：[采集 Nginx 访问日志](https://cloud.tencent.com/document/product/614/37735)。

