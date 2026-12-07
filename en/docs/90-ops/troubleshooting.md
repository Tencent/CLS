---
title: Troubleshooting
question: What do I do when something breaks?
outputs: ["Symptom → cause → fix"]
official: https://cloud.tencent.com/document/product/614/39707
verified: 2026-12-07
tags: [ops, troubleshoot]
status: ga
---

# Troubleshooting

Four groups: ingest, search, delivery, alarm.

## Nothing ingested

| Symptom | Cause | Fix |
| --- | --- | --- |
| No logs | Wrong path/group | Check config and binding |
| Logs not sent | Auth/network | Check keys and network |
| Partial | Partition lag | Wait/retry |

## Search returns nothing

| Symptom | Cause | Fix |
| --- | --- | --- |
| No result | Time/index | `20-search/search-basics.md` |
| Few results | Tokenizer/case | Check index type |

## Delivery fails

| Symptom | Cause | Fix |
| --- | --- | --- |
| Task fails | No target permission | Check delivery auth |
| Lag | Slow consume | Scale consumers |

## Alarm silent

| Symptom | Cause | Fix |
| --- | --- | --- |
| Not fired | Condition/period | Check expression |
| Fired, no notify | Channel | Check recipients |

See [常见问题](https://cloud.tencent.com/document/product/614/39707).

