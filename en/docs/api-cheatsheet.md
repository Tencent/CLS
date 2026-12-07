---
title: API cheat sheet
question: What are the high-frequency APIs and how do I sign?
outputs: ["Key APIs and call notes"]
official: https://cloud.tencent.com/document/product/614/16873
verified: 2026-12-07
tags: [api]
status: ga
---

# API cheat sheet

A quick reference, not a mirror of the full API docs.

## High-frequency APIs

| Action | Use | Key params | Common errors |
| --- | --- | --- | --- |
| `UploadLog` | Write logs | TopicId, LogGroupList | AuthFailure, LimitExceeded |
| `SearchLog` | Search | TopicId, Query, From, To | InvalidParameter |
| `CreateTopic` | Create topic | LogsetId, TopicName | LimitExceeded |
| `ModifyIndex` | Edit index | TopicId, Rule | InvalidParameter |
| `CreateAlarm` | Create alarm | Name, AlarmTargets, Condition | InvalidParameter |

## Signing

TC3-HMAC-SHA256, POST, service `cls`, version `2020-10-16`.

## Full API

The full 40 categories and 231 actions are in `docs/api-reference.md` (machine-
readable index in `schemas/api-index.json`). Parameters and data structures are
in the official API center (`/document/api/614`).

