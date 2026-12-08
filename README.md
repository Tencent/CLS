# 腾讯云 CLS · 日志服务

**一份给 AI 和开发者读的 CLS 使用手册 + 可运行代码库。**

CLS（Cloud Log Service，日志服务）是一体化可观测 PaaS、AI 云原生产品，覆盖日志与指标的
采集、存储、检索分析、加工、投递与告警。本仓库是一份面向 AI 与开发者的 CLS
使用手册 + 可运行代码库，把官网中「AI 最需要、开发者最常卡住」的部分重写为
自包含、可执行、可验证的内容。

**快速入口**

- 产品介绍：[https://cloud.tencent.com/product/cls](https://cloud.tencent.com/product/cls)
- 控制台：[https://console.cloud.tencent.com/cls](https://console.cloud.tencent.com/cls)

## 它能干什么

| 能力 | 一句话 | 目录 |
| --- | --- | --- |
| 采集接入 | 主机 / 容器 / SDK / Kafka 等 14 种方式送日志进来 | `docs/10-ingest/` |
| 检索分析 | CQL 检索 + SQL 统计 + 50 条现成配方 | `docs/20-search/` |
| 数据加工 | 入库前脱敏、提取、分发 | `docs/30-process/` |
| 投递消费 | 送到 COS / CKafka / SCF 等 | `docs/40-deliver/` |
| 可视化告警 | 仪表盘、告警、资源图谱 | `docs/50-observe/` |
| AI 能力 | MCP Server / Skill / 自然语言查日志 | `docs/60-ai/` |
| API | 40 分类 / 231 接口全量索引 | `docs/api-reference.md` |

## 5 分钟上手

1. 看概念：`docs/00-start/concepts.md`
2. 快速跑通：`docs/00-start/quickstart-5min.md`
3. 跑一个示例：`cd examples/python/put_logs && cp .env.example .env && make dry-run`

所有示例默认 **dry-run**，不写真实凭证、不碰真实资源；填好 `.env` 后
`make run` 才真正调用。

17 个示例的全量索引见 [`examples/README.md`](examples/README.md)。

> **API 参考会自动同步**：`docs/api-reference.md` 与 `schemas/api-index.json`
> 由 `scripts/sync_api.py` 从官方 API 中心生成；研发更新官网后，运行
> `python3 scripts/sync_api.py --descriptions` 重新生成即可，无需手改。

## 给 AI 用

- `llms.txt`：精简索引，先读这个。
- `llms.en.txt`：英文版索引。
- `llms-full.txt`：全量拼接，适合一次性塞进长上下文。
- `AGENTS.md`：意图路由表，回答 CLS 问题前先看它。
- `docs/api-reference.md` + `schemas/api-index.json`：全量 API 索引（机器可读）。
- 每篇文档带 front-matter（`question` / `outputs` / `official` / `verified`）。

## 目录

```
docs/          中文文档（默认入口）
en/docs/       英文文档
examples/      可运行示例（Python / Go / Node / Java / K8s / Docker）
schemas/       主题、索引、告警、CRD、采集配置的 JSON/YAML 契约
scripts/       校验、生成索引、官网漂移检测
llms.txt       中文 AI 索引（llms.en.txt 为英文索引）
```

## 与官网文档平台的关系

官网文档平台负责「完整、权威、合规」，本仓库负责「能被 AI 一次性读懂、能立刻
跑起来、能自查对不对」。每篇文档的 front-matter `official:` 字段回链官网原文，
正文为改写，关键结论保留原文出处。详见 `BUILD-PLAN.md`。

## 许可

- 文档（`docs/`、`*.md`）：[CC BY 4.0](LICENSE-docs)
- 代码（`examples/`、`scripts/`、`schemas/`）：[Apache-2.0](LICENSE)

---

仓库镜像对外名称建议为 `tencentcloud-cls`，工蜂仓库为 `echoosong/CLS`。

