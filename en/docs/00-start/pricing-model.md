---
title: Pricing model
question: How is CLS billed and how do I save money?
outputs: ["Cost structure and saving actions"]
official: https://cloud.tencent.com/document/product/614/45801
verified: 2026-12-07
tags: [start, billing]
status: ga
---

# Pricing model

This page explains where money goes; it does not hard-code prices (they change by
region and promotion — check the official page).

## Billing dimensions

| Dimension | Meaning | Saving direction |
| --- | --- | --- |
| Write traffic | Traffic from ingesting logs | Drop useless logs |
| Storage | Actual disk size | Lifecycle + infrequent storage |
| Index traffic/storage | Index usage | Index only necessary fields |
| Read/write requests | Search/API calls | Narrow time range |
| Partitions | Partition count | Avoid too many partitions |
| Process/delivery | Processing and delivery usage | Enable on demand |

## Three saving actions

1. **Index only necessary fields** — full-text body is the most expensive; disable it for debug logs.
2. **Lifecycle + infrequent storage** — hot data realtime, history to infrequent.
3. **Filter at ingestion** — dropping logs at the source is cheaper than deleting later.

See [计费概述](https://cloud.tencent.com/document/product/614/45801).

