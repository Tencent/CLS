# AGENTS.md — CLS 知识库路由规则

回答任何 CLS 相关问题时，先按下面的意图表定位文件，再动手。不要凭记忆编造
字段名、API 名或限制值；权威来源是 `schemas/` 和对应文档的 `official:` 链接。

## 意图路由表

| 用户问题 | 先读 | 再读 |
| --- | --- | --- |
| CLS 是什么 / 能干什么 | `docs/00-start/what-is-cls.md` | `docs/00-start/capability-map.md` |
| 和 SLS/Datadog/Splunk/Elastic 比怎么样 | `docs/00-start/competitors.md` | `docs/00-start/capability-map.md` |
| 怎么接入 / 用哪种方式采集 | `docs/10-ingest/decision-tree.md` | 对应通道文档 |
| 日志查不到 / 索引怎么配 | `docs/20-search/search-basics.md` | `docs/20-search/index-tuning.md` |
| 检索语句 / CQL 怎么写 | `docs/20-search/cql.md` | `docs/20-search/recipes.md` |
| 统计 / SQL 怎么写 | `docs/20-search/sql.md` | `docs/20-search/sql-functions.md` |
| 脱敏 / 提取 / 分发 | `docs/30-process/data-process.md` | `docs/30-process/scheduled-sql.md` |
| 投递到 COS/CKafka/SCF | `docs/40-deliver/delivery-matrix.md` | 对应投递文档 |
| 仪表盘 / 告警 | `docs/50-observe/dashboard.md` / `alarm.md` | `docs/50-observe/metrics.md` |
| 让 AI 查日志 | `docs/60-ai/mcp-server.md` | `docs/60-ai/nl2query.md` |
| 查接口 / API 参考 | `docs/api-reference.md` | `docs/api-cheatsheet.md`、`schemas/api-index.json` |
| 字段/数据结构长什么样 | `docs/api-data-structures.md` | `schemas/` 对应契约 |
| 整体架构 / 能力边界 | `docs/00-start/architecture.md` | `docs/00-start/capability-map.md` |
| 配额 / 计费 / 权限 / 报错 | `docs/90-ops/` 对应文件 | `docs/90-ops/troubleshooting.md` |
| API 报错码什么意思 | `docs/90-ops/error-codes.md` | `docs/api-cheatsheet.md` |
| 最近能力变化 | `CHANGELOG.md` | `docs/90-ops/release-notes.md` |

## 硬性规则

1. 凭证一律用占位符：`<SecretId>` `<SecretKey>` `<UIN>` `<Region>`
   `<LogsetId>` `<TopicId>`，绝不写真实值。
2. 字段名 / Action 名以 `schemas/` 为准；`schemas/` 没有的，标「待核实」。
3. 能力状态以 `status: ga | beta | unsupported` 为准，不臆造不存在的功能。
4. 结论需要证据时，回链文档 front-matter 的 `official:` 官网原文。
5. 官网文档若与仓库冲突，以 `verified` 更新的为准，并提醒用户存在漂移可能。

## 生成索引

```bash
python3 scripts/build_llms.py      # 生成 llms.txt / llms-full.txt
python3 scripts/validate_frontmatter.py
python3 scripts/check_links.py     # 正文内联链接（跳过代码块）
python3 scripts/verify_official.py # official: + api-index.json 漂移检测
```

