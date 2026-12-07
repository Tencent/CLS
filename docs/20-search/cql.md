---
title: 检索语句怎么写（CQL）
question: CQL 检索语句怎么写？key:value、通配符、正则怎么用？
outputs: ["可执行的检索语句"]
official: https://cloud.tencent.com/document/product/614/47044
verified: 2026-12-07
tags: [search, cql]
status: ga
---

# 检索语句怎么写（CQL）

检索语句骨架：

```
[检索条件] | [SQL 统计语句]
```

`|` 前是筛选条件，`|` 后是可选的统计分析。本页讲 `|` 前。

## 语法元素

| 写法 | 含义 | 示例 |
| --- | --- | --- |
| `key:value` | 键值精确/分词匹配 | `status:500` |
| `"phrase"` | 短语，不分词 | `"connection refused"` |
| `*` / `?` | 通配 0 或多个 / 1 个 | `app-serv*` |
| `[a TO b]` | 闭区间范围 | `status:[400 TO 499]` |
| `{a TO b}` | 开区间范围 | `latency:{1000 TO *}` |
| `/regex/` | 正则 | `ip:/10\.0\..*/` |
| `AND` / `OR` / `NOT` | 布尔 | `error AND NOT debug` |

## 正例

```
status:500
status:[400 TO 499] AND uri:"/api/login"
ip:/10\.0\.1\..*/ OR ip:/10\.0\.2\..*/
level:ERROR AND NOT message:"heartbeat"
```

## 反例（错在哪）

| 写法 | 错误 |
| --- | --- |
| `status=500` | 应该用 `:` 不是 `=` |
| `status:[400 - 499]` | 范围用 `TO`，不是 `-` |
| `ip:10.0.*` | `.` 是任意单字符，应转义或用正则 |
| `"status":"500"` | 键不要加引号 |

详见官网：[语法规则](https://cloud.tencent.com/document/product/614/47044)。

