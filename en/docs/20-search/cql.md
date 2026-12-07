---
title: CQL search syntax
question: How do I write key:value, wildcard, and regex search?
outputs: ["Executable CQL queries"]
official: https://cloud.tencent.com/document/product/614/47044
verified: 2026-12-07
tags: [search, cql]
status: ga
---

# CQL search syntax

Query skeleton:

```
[search condition] | [SQL aggregation]
```

The part before `|` filters; the part after is optional SQL. This page covers the
filter part.

## Elements

| Syntax | Meaning | Example |
| --- | --- | --- |
| `key:value` | Key-value match | `status:500` |
| `"phrase"` | Phrase, not split | `"connection refused"` |
| `*` / `?` | Wildcard 0+ / 1 | `app-serv*` |
| `[a TO b]` | Closed range | `status:[400 TO 499]` |
| `{a TO b}` | Open range | `latency:{1000 TO *}` |
| `/regex/` | Regex | `ip:/10\.0\..*/` |
| `AND` / `OR` / `NOT` | Boolean | `error AND NOT debug` |

## Good examples

```
status:500
status:[400 TO 499] AND uri:"/api/login"
ip:/10\.0\.1\..*/ OR ip:/10\.0\.2\..*/
level:ERROR AND NOT message:"heartbeat"
```

## Bad examples

| Query | Why wrong |
| --- | --- |
| `status=500` | Use `:` not `=` |
| `status:[400 - 499]` | Range uses `TO` |
| `ip:10.0.*` | `.` is any char; escape or use regex |
| `"status":"500"` | Don't quote the key |

See [语法规则](https://cloud.tencent.com/document/product/614/47044).

