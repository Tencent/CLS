---
title: Alarms
question: How do I get notified when something breaks?
outputs: ["Alarm policy templates"]
official: https://cloud.tencent.com/document/product/614/44223
verified: 2026-12-07
tags: [observe, alarm]
status: ga
---

# Alarms

Policy = target + condition + period + notify channel.

## Five templates

| Scenario | Condition example |
| --- | --- |
| Error spike | 5-min errors > threshold |
| No data | No logs for 5 min |
| P99 over limit | P99 > 3s |
| Keyword hit | `panic`/`timeout` hit |
| Delivery failure | Task keeps failing |

## Notification channels

WeCom Work, email, SMS, phone, WeChat, DingTalk, Feishu, custom callback (Webhook).

## Suppression & mute

- Set notify frequency to avoid storms.
- Mute maintenance windows.

See [监控告警](https://cloud.tencent.com/document/product/614/44223).

