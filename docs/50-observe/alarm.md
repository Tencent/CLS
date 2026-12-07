---
title: 监控告警
question: 日志出问题怎么通知我？
outputs: ["告警策略模板"]
official: https://cloud.tencent.com/document/product/614/44223
verified: 2026-12-07
tags: [observe, alarm]
status: ga
---

# 监控告警

告警策略 = 监控对象 + 触发条件 + 触发周期 + 通知渠道。

## 5 个模板

| 场景 | 条件示例 |
| --- | --- |
| 错误数突增 | 5 分钟错误数 > 阈值 |
| 无数据 | 5 分钟无日志写入 |
| P99 超阈 | P99 延迟 > 3s |
| 关键词命中 | 命中 `panic`/`timeout` |
| 投递失败 | 投递任务连续失败 |

## 通知渠道

企业微信、邮件、短信、电话、微信、钉钉、飞书、自定义回调（Webhook）。

## 抑制与静默

- 设置通知频率，避免告警风暴。
- 维护窗口静默。

详见官网：[监控告警](https://cloud.tencent.com/document/product/614/44223)。

