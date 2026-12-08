# Changelog

本文件只记录「能力级」变化，不记录措辞修改。格式遵循 Keep a Changelog。

## 2026-12

### Added

- 初始化仓库：46 篇文档（含英文版）、17 个示例、5 份 schema、5 个脚本。
- 新增 `llms.txt` / `llms-full.txt` 与 `AGENTS.md` 意图路由。
- 新增官网漂移检测脚本 `scripts/verify_official.py`。

### Changed

- 产品定位改为 PaaS 与 AI 云原生产品（去除 SaaS 表述）。
- 新增 `docs/00-start/architecture.md`（中英）与出向通道、告警渠道矩阵。
- 新增 `docs/api-reference.md`（中英）与 `schemas/api-index.json`：40 分类 /
  231 接口，含中文名与用途，由 `scripts/sync_api.py` 从官方 API 中心生成。
- 新增 `docs/00-start/competitors.md` 与 `docs/90-ops/error-codes.md`（中英）。
- `examples/python/topic_crud`、`alarm_crud` 改为真实 SDK 调用，支持单步与
  `CLS_ACTION=all` 一键建→查→改→删并清理。
- `schemas/alarm-policy.json` 对齐真实 API 字段（`AlarmNoticeIds` /
  `MonitorTime` / `AlarmLevel` / `Status`），移除虚构的 `NoticeReceivers`。
- 新增英文 AI 索引 `llms.en.txt`；k8s / docker 示例 `make dry-run` 改为离线
  YAML 校验，移除未核实的 `MachineGroup` CRD 示例。

