---
title: Index tuning
question: Search is slow or indexing is too expensive?
outputs: ["Index pruning decisions"]
official: https://cloud.tencent.com/document/product/614/50922
verified: 2026-12-07
tags: [search, index, cost]
status: ga
---

# Index tuning

Indexes cut both ways: more makes queries fast but expensive; fewer is cheap but
may return nothing.

## Decision table

| Field | Suggestion | Why |
| --- | --- | --- |
| Log body | Full-text on demand | Most expensive; disable for debug |
| `status`, `level` | Key-value | High-frequency exact filter |
| `uri`, `ip` | Key-value | High-frequency grouping |
| `user_id`, `trace_id` | Key-value | High-frequency exact match |
| Large JSON body | Index only key subfields | Reduce index size |
| Time | Default | Handled by `__TIMESTAMP__` |

## Common mistakes

- Full-text on everything → cost explosion.
- Exact-match fields only full-text → empty or false hits.
- Wrong field type: numeric stored as text breaks range queries.

## Narrowing queries

1. Limit time range, then key-value fields, then full-text.
2. Avoid `*` full scans feeding high-cardinality `GROUP BY`.

See [索引配置](https://cloud.tencent.com/document/product/614/50922).

