---
title: Query logs via MCP Server
question: How do I let Claude/Cursor query my CLS logs directly?
outputs: ["MCP Server setup and tool list"]
official: https://cloud.tencent.com/document/product/614/118699
verified: 2026-12-07
tags: [ai, mcp]
status: ga
---

# Query logs via MCP Server

CLS ships an MCP Server so MCP-capable clients (Claude, Cursor, other agents) can
run natural-language queries and topic queries directly.

## Setup

Add to your MCP client config (replace placeholders):

```json
{
  "mcpServers": {
    "cls": {
      "command": "npx",
      "args": ["-y", "@tencent-cloud/cls-mcp-server"],
      "env": {
        "TENCENTCLOUD_SECRET_ID": "<SecretId>",
        "TENCENTCLOUD_SECRET_KEY": "<SecretKey>",
        "TENCENTCLOUD_REGION": "<Region>"
      }
    }
  }
}
```

> Package name and args are illustrative; see
> [通过 MCP Server/Dify Tool 查询日志](https://cloud.tencent.com/document/product/614/118699).

## Tool list (example)

| Tool | Input | Returns |
| --- | --- | --- |
| `list_topics` | none/region | Topic list |
| `search_log` | topic, range, query | Log list |
| `sql_query` | topic, range, SQL | Aggregated result |

## Example dialogue

```text
User: which endpoint had the most 500s in the last hour?
Agent: list_topics → pick topic → search_log(status>=500, group by uri)
```

## Least privilege

- Use a read-only sub-account so the agent cannot delete resources.
- Scope to specific topics.

