---
title: FluentBit 日志上传
question: 已有 FluentBit，怎么把日志送到 CLS？
outputs: ["FluentBit output 配置"]
official: https://cloud.tencent.com/document/product/614/95270
verified: 2026-12-07
tags: [ingest, fluentbit]
status: ga
---

# FluentBit 日志上传

已有 FluentBit 采集链时，加一个 output 插件即可，避免重装采集器。

## 配置（占位）

```ini
[OUTPUT]
    Name     cls
    Match    *
    region   <Region>
    topic_id <TopicId>
    secret_id <SecretId>
    secret_key <SecretKey>
```

## 与 LogListener 的取舍

| 维度 | FluentBit | LogListener |
| --- | --- | --- |
| 生态 | CNCF 通用 | CLS 专属 |
| 配置 | 通用语法 | CLS 采集配置 |
| 选型 | 已有统一采集层 | 纯 CLS 场景 |

## 缓冲与重试

- 开启磁盘缓冲，避免服务不可用时丢日志。
- 设置合理的 `Retry_Limit`，防止无限重试。

详见官网：[FluentBit 日志上传](https://cloud.tencent.com/document/product/614/95270)。

