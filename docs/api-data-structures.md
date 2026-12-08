---
title: 核心数据结构速查
question: 构造请求/解析响应时，CLS 的 LogGroup / Topic / Rule / Filter / AlarmTarget 长什么样？
outputs: ["核心结构 JSON 形状与字段说明"]
official: https://cloud.tencent.com/document/api/614/56480
verified: 2026-12-08
tags: [api]
status: ga
---

# 核心数据结构速查

只列 AI 构造请求、解析响应时最高频的几个结构，字段名与 SDK
`tencentcloud.cls.v20201016.models` 一致。完整字段与取值以官网各 Action 文档
为准。

## 写入日志（UploadLog）

```json
{
  "TopicId": "<TopicId>",
  "LogGroupList": [
    {
      "Logs": [
        {
          "Time": 1700000000,
          "Contents": [
            {"Key": "level", "Value": "INFO"},
            {"Key": "message", "Value": "hello"}
          ]
        }
      ]
    }
  ]
}
```

- `Logs[].Time`：秒级时间戳。
- `Contents[].Key` / `Value`：键值对，一条日志可多个。

## 检索结果（LogInfo）

| 字段 | 含义 |
| --- | --- |
| `Time` | 日志时间戳 |
| `TopicId` / `TopicName` | 主题 ID / 名称 |
| `Source` / `FileName` | 来源、文件名 |
| `RawLog` | 原文（未索引时） |
| `LogJson` | JSON 化后的日志内容 |
| `HighLights` | 命中高亮片段 |

## 主题（TopicInfo）

常用字段：`TopicId`、`TopicName`、`LogsetId`、`PartitionCount`、
`StorageType`（hot/cold）、`Period`（保留天数）、`Status`、`Tags`。

## 列表过滤（Filter）

```json
{"Key": "logsetId", "Values": ["<LogsetId>"]}
```

`Key` 是过滤字段名，`Values` 是取值列表；多个 Filter 是 AND 关系。

## 索引（RuleInfo）

```json
{
  "TopicId": "<TopicId>",
  "Rule": {
    "FullText": {"CaseSensitive": false, "Tokenizer": "", "ContainZH": true},
    "KeyValue": {
      "CaseSensitive": false,
      "KeyValues": [
        {"Key": "status", "Value": {"Type": "long", "SqlFlag": true}}
      ]
    }
  }
}
```

- `FullText`：全文索引；`KeyValue.KeyValues[].Value.Type` 取值 `text` /
  `long` / `double`。
- `Rule` 还可带 `Tag`、`DynamicIndex`，见 `schemas/index.json` 与官网。

## 告警（AlarmTarget / MonitorTime）

```json
{
  "AlarmTargets": [
    {
      "TopicId": "<TopicId>",
      "Query": "status:>=500 | SELECT count(*) AS c",
      "Number": 1,
      "StartTimeOffset": -5,
      "EndTimeOffset": 0,
      "SyntaxRule": 1
    }
  ],
  "MonitorTime": {"Type": "Period", "Time": 5}
}
```

- `AlarmTarget.Number`：查询结果里用于比较的序号，从 1 开始。
- `MonitorTime.Type`：`Period` / `Fixed` / `Cron`。

完整机器可读契约见 `schemas/`（topic / index / alarm-policy / loglistener-config /
crd-cls），完整接口见 `docs/api-reference.md`。
