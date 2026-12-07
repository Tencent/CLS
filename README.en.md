# Tencent Cloud CLS · Cloud Log Service

**A machine- and developer-readable handbook + runnable examples for CLS.**

CLS (Cloud Log Service) is an integrated observability PaaS and AI-native cloud
product covering ingestion,
storage, search & analytics, processing, delivery, and alerting for logs and
metrics. This repository is an AI- and developer-oriented handbook plus runnable
examples for CLS, rewriting the parts an AI or developer needs most into
self-contained, runnable, verifiable content.

**Quick links**

- Product: [https://cloud.tencent.com/product/cls](https://cloud.tencent.com/product/cls)
- Console: [https://console.cloud.tencent.com/cls](https://console.cloud.tencent.com/cls)

## Capabilities

| Area | One-liner | Directory |
| --- | --- | --- |
| Ingestion | 14 ways to ship logs: host, container, SDK, Kafka, etc. | `docs/10-ingest/` |
| Search & analytics | CQL search + SQL aggregation + 50 ready recipes | `docs/20-search/` |
| Processing | Mask, extract, route before storage | `docs/30-process/` |
| Delivery | Ship to COS / CKafka / SCF / more | `docs/40-deliver/` |
| Visualize & alert | Dashboards, alarms, resource graph | `docs/50-observe/` |
| AI | MCP Server / Skill / natural-language query | `docs/60-ai/` |
| API | Full index: 40 categories / 231 actions | `docs/api-reference.md` |

## Quick start

1. Concepts: `docs/00-start/concepts.md`
2. Walkthrough: `docs/00-start/quickstart-5min.md`
3. Run an example: `cd examples/python/put_logs && cp .env.example .env && make dry-run`

All examples default to **dry-run**: no real credentials, no real resources.
Fill `.env` and use `make run` to actually call the service.

## For AI agents

- `llms.txt`: concise index, read first.
- `llms-full.txt`: full concatenation for long-context models.
- `AGENTS.md`: intent-routing table; read before answering CLS questions.
- Every doc has front-matter (`question` / `outputs` / `official` / `verified`).

## Layout

```
docs/          Chinese docs (default)
en/docs/       English docs
examples/      Runnable examples (Python / Go / Node / Java / K8s / Docker)
schemas/       JSON/YAML contracts for topics, indexes, alarms, CRDs
scripts/       Validation, index generation, official-doc drift detection
```

## Relationship to the official doc site

The official site is authoritative and complete; this repo is the AI interface
layer: readable in one pass, runnable, and self-checking. Every doc links back
via its front-matter `official:` field. See `BUILD-PLAN.md`.

## License

- Docs (`docs/`, `*.md`): [CC BY 4.0](LICENSE-docs)
- Code (`examples/`, `scripts/`, `schemas/`): [Apache-2.0](LICENSE)

---

Suggested public mirror name: `tencentcloud-cls`. Internal repo: `echoosong/CLS`.

