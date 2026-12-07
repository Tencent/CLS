---
title: Use CLS via Skill
question: Is there a CLS AI Skill, and how do I install it?
outputs: ["Skill install and trigger words"]
official: https://cloud.tencent.com/document/product/614/134711
verified: 2026-12-07
tags: [ai, skill]
status: ga
---

# Use CLS via Skill

The CLS expert skill supports natural-language search, root-cause analysis,
resource management, and alert ops without signing into the console.

## What it can do

- Natural-language search and aggregation.
- Root-cause analysis and anomaly location.
- Topic/index/alarm resource management (writes require confirmation).

## What it cannot do

- It does not bypass CAM; writes still respect permissions.
- Large scans need topic + time-range confirmation to avoid runaway cost.

## MCP vs Skill

| Dimension | MCP Server | Skill |
| --- | --- | --- |
| Form | Tool set | Packaged workflow |
| Fit | Custom agents | Turnkey assistants |
| Writes | Depends on tools | Usually confirmed |

See [通过 Skill 使用 CLS](https://cloud.tencent.com/document/product/614/134711).

