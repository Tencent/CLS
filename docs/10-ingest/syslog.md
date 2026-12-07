---
title: 采集 Syslog
question: 网络设备 / 系统日志怎么通过 Syslog 接入？
outputs: ["Syslog 接入配置"]
official: https://cloud.tencent.com/document/product/614/81454
verified: 2026-12-07
tags: [ingest, syslog]
status: ga
---

# 采集 Syslog

网络设备与系统日志常走 Syslog。CLS 可接收 RFC3164 / RFC5424 两种格式。

## 选择

| 维度 | 建议 |
| --- | --- |
| 格式 | 新设备优先 RFC5424（结构化更好） |
| 传输 | 可靠性优先 TCP；高吞吐可 UDP |
| 端口 | 设备端配置指向 CLS 提供的接收地址 |

## 注意

- UDP 不保证顺序与到达，关键日志用 TCP。
- 时间字段以设备为准时，需校准设备 NTP。

详见官网：[采集 Syslog](https://cloud.tencent.com/document/product/614/81454)。

