---
title: Integrate your own agent
question: How do I wire CLS into my own agent?
outputs: ["Reusable AGENTS snippet and context trimming"]
official: null
verified: 2026-12-07
tags: [ai, integration]
status: ga
---

# Integrate your own agent

## Three ways

| Way | Fit | Notes |
| --- | --- | --- |
| MCP Server | Claude/Cursor | `60-ai/mcp-server.md` |
| Skill | WorkBuddy etc. | `60-ai/skill.md` |
| Custom agent + SDK | Full control | `examples/python/search_log` as the backend |

## Context trimming

Don't dump raw results into the model:

1. Aggregate first, then detail: run SQL for Top N, fetch only Top N raw logs.
2. Field projection: keep `timestamp/level/message/trace_id`.
3. Truncate and sample: 500 chars per record, 20 records max.
4. Output as table/JSON, not prose.

## Reusable AGENTS snippet

```markdown
## CLS query rules
1. Read docs/60-ai/nl2query.md first.
2. Use credential placeholders; require confirmation for writes.
3. Trim results before answering.
```

Feed this repo's `AGENTS.md` and `llms.txt` as retrieval corpus to give any agent
CLS domain knowledge.

