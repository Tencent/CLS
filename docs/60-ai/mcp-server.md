---
title: 通过 MCP Server 查日志
question: 怎么让 Claude/Cursor 直接查我的 CLS 日志？
outputs: ["MCP Server 安装配置与工具清单"]
official: https://cloud.tencent.com/document/product/614/118699
verified: 2026-12-07
tags: [ai, mcp]
status: ga
---

# 通过 MCP Server 查日志

CLS 提供 MCP Server，让支持 MCP 的客户端（Claude、Cursor、其他 Agent）直接
执行自然语言查询、日志主题查询等操作。

## 安装配置

在 MCP 客户端配置中加入如下 JSON（占位符替换成真实值）：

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

> 具体包名与参数以官网为准：[通过 MCP Server/Dify Tool 查询日志](https://cloud.tencent.com/document/product/614/118699)。

## 工具清单（示例）

| 工具 | 入参 | 返回 |
| --- | --- | --- |
| `list_topics` | 无/地域 | 主题列表 |
| `search_log` | 主题、时间范围、查询语句 | 日志列表 |
| `sql_query` | 主题、时间范围、SQL | 聚合结果 |

## 对话示例

```text
用户：最近 1 小时 500 错误最多的是哪个接口？
Agent：list_topics → 选主题 → search_log(status>=500, group by uri)
```

## 权限最小化

- 用只读子账号，避免 Agent 误删资源。
- 限定主题范围，按最小权限授权。

