---
title: API 速查
question: 高频 API 有哪些？签名怎么做？
outputs: ["高频接口与调用要点"]
official: https://cloud.tencent.com/document/product/614/16873
verified: 2026-12-07
tags: [api]
status: ga
---

# API 速查

本页是高频接口速查，不搬官网 286 篇 API 文档。

## 高频接口

| Action | 用途 | 关键入参 | 常见错误码 |
| --- | --- | --- | --- |
| `UploadLog` | 写日志 | TopicId, LogGroupList | AuthFailure, LimitExceeded |
| `SearchLog` | 检索 | TopicId, Query, From, To | InvalidParameter |
| `CreateTopic` | 建主题 | LogsetId, TopicName | LimitExceeded |
| `ModifyIndex` | 改索引 | TopicId, Rule | InvalidParameter |
| `CreateAlarm` | 建告警 | Name, AlarmTargets, Condition | InvalidParameter |

## 签名

统一使用 TC3-HMAC-SHA256 签名，方法 POST，服务 `cls`，版本 `2020-10-16`。

## 完整 API

全量 40 个分类、231 个接口见 `docs/api-reference.md`（机器可读索引见
`schemas/api-index.json`）。参数与数据结构见官网 API 中心（`/document/api/614`）。

