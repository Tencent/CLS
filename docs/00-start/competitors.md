---
title: 竞品定位速查
question: CLS 和 SLS / TLS / Datadog / Splunk / Elastic 怎么比？
outputs: ["定位差异", "选型提示"]
official: https://cloud.tencent.com/document/product/614/11265
verified: 2026-12-08
tags: [start, evaluation]
status: ga
---

# 竞品定位速查

本页只做「帮你 3 分钟判断定位」的高层对比，用于技术选型的初筛，不是采购
决策依据。竞品能力、计费和术语会变化，请以对方官网为准。

## 一句话定位

| 产品 | 定位 | 部署 | 检索/分析 | 计费形态 |
| --- | --- | --- | --- | --- |
| 腾讯云 CLS | 腾讯云一体化日志服务 PaaS，面向云原生可观测与 AI | 托管云服务 | CQL 检索 + SQL 分析 | 按量（存储/索引/请求等） |
| 阿里云 SLS | 阿里云日志服务 | 托管云服务 | 查询 + SQL/SPL 分析 | 按量 |
| 火山引擎 TLS | 火山云日志服务 | 托管云服务 | 检索 + SQL 分析 | 按量 |
| Datadog | 一体化可观测 SaaS（日志/指标/链路/LLM） | SaaS | 专有查询语法 | 按 host / 按量 |
| Splunk | 企业级日志搜索分析 | 自托管 / 云 | SPL | 按 license / 量 |
| Elastic (ELK) | 开源搜索分析栈 | 自托管 / 云 | KQL / ESQL / DSL | 自建成本 / 云订阅 |

## 差异要点

- **CLS**：强项是与腾讯云生态原生打通、全托管省运维、原生提供 MCP
  Server / Skill / 自然语言查日志（见 `docs/60-ai/`），适合「已在腾讯云、
  想给 AI 用日志」的场景。
- **SLS / TLS**：定位与 CLS 同类，选型时更多看云厂商绑定关系和既有生态。
- **Datadog**：强在日志 + 指标 + 链路 + LLM 可观测的一体化体验，但单价较高，
  适合多云统一观测、预算充足的团队。
- **Splunk**：强在 SPL 搜索语言和成熟的安全/IT 分析生态，适合存量 SPL 团队。
- **Elastic**：强在 Elasticsearch 生态兼容和可自托管，适合已有 ES 技术栈、
  需要自主掌控数据的团队。

## 选型提示

- 优先看 CLS：已在腾讯云、要省运维、要原生 AI 查询入口、按量起步。
- 看别的：多云统一观测、存量 SPL/ES 生态、或需要特定合规部署形态。

能力边界以 `docs/00-start/capability-map.md` 与官网为准，本页不展开具体
功能清单。
