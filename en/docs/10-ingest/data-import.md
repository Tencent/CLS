---
title: Data import
question: How do I import historical log files?
outputs: ["Historical import options"]
official: https://cloud.tencent.com/document/product/614/66675
verified: 2026-12-07
tags: [ingest, import]
status: ga
---

# Data import

Import historical files from object storage or local files.

## Options

| Way | Fit | Note |
| --- | --- | --- |
| COS import | Large, archived | Reads from a bucket |
| Local import | Small, one-off | Console/tool upload |

## Requirements

- Files follow the import spec (line-based / archives).
- One-off for archive; periodic for incremental.

See [数据导入](https://cloud.tencent.com/document/product/614/66675).

