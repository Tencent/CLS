---
title: Core concepts
question: What are logset, topic, machine group, index, partition?
outputs: ["Entity relationship and definitions"]
official: https://cloud.tencent.com/document/product/614/35675
verified: 2026-12-07
tags: [start, concepts]
status: ga
---

# Core concepts

## Relationships

```mermaid
erDiagram
    LOGSET ||--o{ TOPIC : contains
    TOPIC ||--o{ PARTITION : has
    TOPIC ||--|| INDEX : indexed_by
    INGEST_CONFIG ||--o{ TOPIC : writes_to
    MACHINE_GROUP ||--o{ INGEST_CONFIG : bound_to
    TOPIC ||--o{ DELIVERY_TASK : delivered_by
    TOPIC ||--o{ ALARM_POLICY : monitored_by
```

## Glossary

| Term | Definition | Required | Common confusion |
| --- | --- | --- | --- |
| Logset | Container of topics, one per region | Yes | Not "one app", just grouping |
| Topic | Smallest unit for one kind of log | Yes | Keep log format consistent |
| Partition | Physical shard, read/write concurrency limit | Auto | More partitions cost more |
| Index | Decides which fields are searchable | Recommended | Unindexed fields can't be searched |
| Machine group | Set of hosts bound by ingest config | For ingestion | One host can join many groups |
| Ingest config | "From where, what, to which topic" | For ingestion | One config can bind many groups |
| Delivery task | Periodically ships topic data out | For delivery | Async, has latency |
| Alarm policy | Condition + period + notify channel | For alerting | Condition syntax differs from search |

Rewritten for AI comprehension; see
[基本概念](https://cloud.tencent.com/document/product/614/35675).

