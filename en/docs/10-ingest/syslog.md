---
title: Collect Syslog
question: How do I ingest network-device/system logs via Syslog?
outputs: ["Syslog ingest config"]
official: https://cloud.tencent.com/document/product/614/81454
verified: 2026-12-07
tags: [ingest, syslog]
status: ga
---

# Collect Syslog

Network devices and system logs often use Syslog. CLS accepts RFC3164 / RFC5424.

## Choices

| Dimension | Recommendation |
| --- | --- |
| Format | Prefer RFC5424 (better structure) |
| Transport | TCP for reliability, UDP for throughput |
| Port | Point devices to CLS receiver |

## Notes

- UDP does not guarantee order/delivery; use TCP for critical logs.
- Calibrate device NTP for correct timestamps.

See [采集 Syslog](https://cloud.tencent.com/document/product/614/81454).

