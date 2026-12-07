---
title: Why search returns nothing
question: Why can't I find my logs, and how do I configure indexes?
outputs: ["Root cause and fix for empty search"]
official: https://cloud.tencent.com/document/product/614/50922
verified: 2026-12-07
tags: [search, index]
status: ga
---

# Why search returns nothing

90% of empty results come down to index and time range.

## Four index types

| Type | Use | Example |
| --- | --- | --- |
| Full-text | Tokenize whole log | `error` matches body |
| Key-value | Exact match on a field | `status:500` |
| Delimiter | Split by separator | `key1:val1` |
| JSON | Parse JSON, nested fields | `user.id:1001` |

## Search semantics

- `*` matches 0+ chars; `?` matches one.
- `""` is a phrase, not split.
- Key-value search depends on field type: numeric uses range `[1 TO 100]`, text uses `value`.

## Seven reasons for empty results

| Symptom | Cause | Fix |
| --- | --- | --- |
| Nothing | Time range excludes data | Widen window |
| Partial | Partition lag | Wait 1–2 min |
| Field not found | Field not indexed | Add key-value index |
| Chinese not found | No full-text/tokenizer | Check full-text index |
| Case mismatch | Case-sensitive index | Normalize or use key-value |
| `status:500` empty | `status` not key-indexed | Add key-value index |
| New field empty | Index config not updated | Update index |

See [索引配置](https://cloud.tencent.com/document/product/614/50922).

