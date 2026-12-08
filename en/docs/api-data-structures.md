---
title: Core data structures
question: What do LogGroup / Topic / Rule / Filter / AlarmTarget look like when building requests or parsing responses?
outputs: ["JSON shapes and field notes for core structures"]
official: https://cloud.tencent.com/document/api/614/56480
verified: 2026-12-08
tags: [api]
status: ga
---

# Core data structures

Only the structures you need most when building requests or parsing responses.
Field names match the `tencentcloud.cls.v20201016.models` SDK. Full fields and
value ranges live in each action's official doc.

## Write logs (UploadLog)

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

- `Logs[].Time`: epoch seconds.
- `Contents[].Key` / `Value`: key-value pairs; a log may have many.

## Search result (LogInfo)

| Field | Meaning |
| --- | --- |
| `Time` | Log timestamp |
| `TopicId` / `TopicName` | Topic id / name |
| `Source` / `FileName` | Source and file name |
| `RawLog` | Raw text (when not indexed) |
| `LogJson` | Parsed log as JSON |
| `HighLights` | Hit highlight fragments |

## Topic (TopicInfo)

Common fields: `TopicId`, `TopicName`, `LogsetId`, `PartitionCount`,
`StorageType` (hot/cold), `Period` (retention days), `Status`, `Tags`.

## List filter (Filter)

```json
{"Key": "logsetId", "Values": ["<LogsetId>"]}
```

`Key` is the field name and `Values` the allowed values; multiple filters are ANDed.

## Index (RuleInfo)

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

- `FullText`: full-text index; `KeyValue.KeyValues[].Value.Type` is `text`,
  `long`, or `double`.
- `Rule` may also carry `Tag` and `DynamicIndex`; see `schemas/index.json`.

## Alarm (AlarmTarget / MonitorTime)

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

- `AlarmTarget.Number`: 1-based index of the query result used for comparison.
- `MonitorTime.Type`: `Period`, `Fixed`, or `Cron`.

For machine-readable contracts see `schemas/`; for the full action list see
`docs/api-reference.md`.
