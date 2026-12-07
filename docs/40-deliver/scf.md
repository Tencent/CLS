---
title: 投递到 SCF
question: 怎么用日志触发函数做实时处理？
outputs: ["SCF 触发器与事件结构"]
official: https://cloud.tencent.com/document/product/614/14034
verified: 2026-12-07
tags: [deliver, scf]
status: ga
---

# 投递到 SCF

日志触发云函数，适合实时告警联动、轻量清洗。

## 事件结构（示例）

```json
{
  "cls": {
    "topicId": "<TopicId>",
    "logs": [{"time": 1700000000, "content": "..."}]
  }
}
```

## 幂等

SCF 可能重试，处理逻辑需幂等（去重键可用日志唯一 ID/哈希）。

详见官网：[投递到 SCF](https://cloud.tencent.com/document/product/614/14034)。

