---
title: 数据加工
question: 入库前想脱敏、提取字段、分发，怎么做？
outputs: ["数据加工任务模板"]
official: https://cloud.tencent.com/document/product/614/63923
verified: 2026-12-07
tags: [process]
status: ga
---

# 数据加工

数据加工在「采集 → 存储」之间插入一段 SQL，把源主题数据清洗后写入目标主题。

## 任务模型

```mermaid
flowchart LR
    A[源主题] --> B[加工 SQL] --> C[目标主题]
```

## 5 个实用模板

| 场景 | 加工逻辑 |
| --- | --- |
| 脱敏 | 对手机号/身份证字段做掩码或丢弃 |
| 字段提取 | 从 JSON 抽取字段打平 |
| 丢弃调试日志 | `WHERE level != 'DEBUG'` |
| 补字段 | 根据条件补充地域/环境标签 |
| 拆多主题 | 按 `WHERE` 分流到不同目标主题 |

## 调试

加工失败先看任务日志，常见原因：字段不存在、类型不匹配、目标主题无权限。

详见官网：[数据处理](https://cloud.tencent.com/document/product/614/63923)。

