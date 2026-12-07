---
title: 接入你自己的 Agent
question: 我要把 CLS 接进自己的 Agent，怎么做？
outputs: ["可复制的 AGENTS 片段与上下文裁剪策略"]
official: null
verified: 2026-12-07
tags: [ai, integration]
status: ga
---

# 接入你自己的 Agent

## 三种接入方式

| 方式 | 适用 | 说明 |
| --- | --- | --- |
| MCP Server | Claude/Cursor 等 | `60-ai/mcp-server.md` |
| Skill | WorkBuddy 等现成助手 | `60-ai/skill.md` |
| 自建 Agent + SDK | 完全定制 | 用 `examples/python/search_log` 做检索后端 |

## 上下文裁剪策略

Agent 检索出的日志可能很大，别整段塞给模型：

1. 先聚合，后明细：先跑 SQL 得到 Top N，再只取 Top N 的原始日志。
2. 字段投影：只保留 `timestamp/level/message/trace_id` 等关键字段。
3. 截断与采样：单条截断到 500 字符，明细最多 20 条。
4. 输出格式：优先返回表格/JSON，而非大段文本。

## 可直接复制的 AGENTS 片段

```markdown
## CLS 查询规则
1. 先读 docs/60-ai/nl2query.md 的映射表。
2. 凭证用占位符，写操作需用户确认。
3. 检索结果裁剪后再回答。
```

把仓库 `AGENTS.md` 与 `llms.txt` 作为检索语料，即可让任意 Agent 具备 CLS 领域
知识。

