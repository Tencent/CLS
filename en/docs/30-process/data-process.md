---
title: Data processing
question: How do I mask, extract, or route before storage?
outputs: ["Data processing task templates"]
official: https://cloud.tencent.com/document/product/614/63923
verified: 2026-12-07
tags: [process]
status: ga
---

# Data processing

Data processing inserts a SQL step between ingestion and storage, writing cleaned
data from a source topic to a target topic.

## Model

```mermaid
flowchart LR
    A[Source topic] --> B[Processing SQL] --> C[Target topic]
```

## Five templates

| Scenario | Logic |
| --- | --- |
| Masking | Mask/drop phone, ID fields |
| Extract | Flatten JSON fields |
| Drop debug | `WHERE level != 'DEBUG'` |
| Enrich | Add region/env tags |
| Fan-out | `WHERE` route to multiple topics |

See [数据处理](https://cloud.tencent.com/document/product/614/63923).

