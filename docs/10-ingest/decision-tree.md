---
title: 接入方式决策树
question: 我该用哪种方式把日志接入 CLS？
outputs: ["推荐接入方式与理由"]
official: https://cloud.tencent.com/document/product/614/33494
verified: 2026-12-07
tags: [ingest, decision]
status: ga
---

# 接入方式决策树

```mermaid
flowchart TD
    A[日志在哪] --> B{运行环境}
    B -->|主机| C[LogListener]
    B -->|K8s 自建| D[CRD / 控制台]
    B -->|TKE| E[TKE 一键]
    B -->|Serverless/自定义| F{有无 SDK}
    F -->|有| G[SDK 上传]
    F -->|无/已有采集器| H[FluentBit/Logstash/Kafka]
    A -->|网络设备| I[Syslog]
    A -->|历史文件| J[数据导入]
```

## 对照表

| 方式 | 适用场景 | 需装组件 | 延迟 | 目录 |
| --- | --- | --- | --- | --- |
| LogListener | 主机/自建 K8s 标准采集 | 是 | 秒级 | `loglistener.md` |
| CRD | 自建 K8s GitOps | LogListener | 秒级 | `kubernetes.md` |
| TKE 一键 | 托管 K8s | 否 | 秒级 | `tke.md` |
| SDK | 应用内打点 | 是 | 实时 | `sdk-upload.md` |
| API | 无 SDK 语言 | 否 | 实时 | `api-upload.md` |
| Appender | Java 零改造 | 是 | 实时 | `appender.md` |
| FluentBit/Logstash | 已有采集器 | 是 | 秒级 | `fluentbit.md`/`logstash.md` |
| Syslog | 网络设备 | 否 | 秒级 | `syslog.md` |
| Kafka | 走消息通道 | 否 | 秒级 | `kafka.md` |
| 数据导入 | 历史文件 | 否 | 分钟级 | `data-import.md` |

> 采集方式总览见官网：[采集概述](https://cloud.tencent.com/document/product/614/33494)。

