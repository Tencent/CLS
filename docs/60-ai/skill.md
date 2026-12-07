---
title: 通过 Skill 使用 CLS
question: CLS 有没有 AI Skill？怎么装？
outputs: ["Skill 安装与触发词"]
official: https://cloud.tencent.com/document/product/614/134711
verified: 2026-12-07
tags: [ai, skill]
status: ga
---

# 通过 Skill 使用 CLS

CLS 官方 AI 助手技能，支持自然语言检索、根因分析、资源管理与告警运维，无需
登录控制台即可在 WorkBuddy 等工具内完成全链路操作。

## 能做什么

- 自然语言检索日志、统计聚合。
- 根因分析、异常定位。
- 主题/索引/告警等资源管理（写操作需确认）。

## 不能做什么

- 不替代权限控制，写操作仍受 CAM 约束。
- 大范围扫描需先确认主题与时间范围，避免成本失控。

## 与 MCP 的取舍

| 维度 | MCP Server | Skill |
| --- | --- | --- |
| 形态 | 工具集 | 打包的完整工作流 |
| 适用 | 自定义 Agent | 现成助手环境 |
| 写操作 | 视工具而定 | 通常带确认步骤 |

详见官网：[通过 Skill 使用 CLS](https://cloud.tencent.com/document/product/614/134711)。

