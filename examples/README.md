# 示例索引

17 个可运行示例，按语言/场景分组。所有示例默认 dry-run，不碰真实资源；
`make dry-run` 只需 `python3`（部分需 `PyYAML`），真正执行要填 `.env` 并显式
`APPLY=1 make run`（或 `make run`）。

| 示例 | 场景 | 真正执行依赖 |
| --- | --- | --- |
| `python/put_logs` | SDK 批量写日志 | `tencentcloud-sdk-python-cls` |
| `python/search_log` | CQL 检索 | 同上 |
| `python/sql_query` | SQL 统计 | 同上 |
| `python/topic_crud` | 主题建/查/改/删 | 同上 |
| `python/alarm_crud` | 告警策略建/查/改/删 | 同上 |
| `python/mcp_client` | MCP Server 接入配置 | `@tencent-cloud/cls-mcp-server` |
| `go/kafka_producer` | Kafka 协议写入 | Go + Kafka 客户端 |
| `go/sdk_put_logs` | SDK 写入 | `tencentcloud-sdk-go` |
| `go/search` | SDK 检索 | 同上 |
| `node/kafka_producer` | Kafka 协议写入 | Node + kafkajs |
| `node/fluentbit_alternative` | 轻量采集器最小实现 | Node |
| `java/log4j2_appender` | 零改造接入（log4j2） | Maven |
| `java/logback_appender` | 零改造接入（logback） | Maven |
| `k8s/crd` | `LogConfig` CRD GitOps | kubectl |
| `k8s/daemonset` | DaemonSet + ConfigMap 自建采集 | kubectl |
| `docker/compose-nginx-fluentbit` | nginx + fluentbit 全链路 | Docker |
| `docker/compose-loglistener` | LogListener 容器化采集 | Docker |

## 约定

- 每个示例四件套：`README.md`、`.env.example`、`Makefile`、源码。
- 凭证一律占位符：`<SecretId>` `<SecretKey>` `<Region>` `<LogsetId>` `<TopicId>`。
- `python/common.py` 只抽取 `topic_crud` / `alarm_crud` 共用的 SDK 连接与请求样板，
  两个示例的请求参数与 CRUD 流程仍各自完整写在 `main.py` 中。
- 一键回归所有 dry-run：`python3 scripts/run_examples.py`。
