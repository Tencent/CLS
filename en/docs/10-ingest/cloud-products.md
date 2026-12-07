---
title: Cloud product log ingestion
question: How do cloud products ship logs to CLS with one click?
outputs: ["Cloud product list"]
official: https://cloud.tencent.com/document/product/614/33494
verified: 2026-12-07
tags: [ingest, cloud-products]
status: ga
---

# Cloud product log ingestion

Some cloud products ship logs to CLS with one click, no collector needed.

## Examples

| Product | Log type | Toggle |
| --- | --- | --- |
| CDN | Access logs | CDN console |
| CLB | Access/health logs | CLB console |
| COS | Operation audit | COS console |
| WAF | Attack/access logs | WAF console |

> Exact list per the official ingest overview:
> [采集概述](https://cloud.tencent.com/document/product/614/33494).

## Notes

- One-click usually auto-creates topics; check naming and indexes.
- Cloud product volume is large; disable unneeded index fields.

