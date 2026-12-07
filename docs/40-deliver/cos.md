---
title: 投递到 COS
question: 怎么把日志归档到对象存储？
outputs: ["COS 投递配置"]
official: https://cloud.tencent.com/document/product/614/14034
verified: 2026-12-07
tags: [deliver, cos]
status: ga
---

# 投递到 COS

用于归档、合规留存与离线分析。

## 配置字段

- 目标桶与目录前缀。
- 分区规则（按时间目录）。
- 文件格式：CSV / Parquet。

## 选择

- 需要进一步分析 → Parquet（列式，压缩好）。
- 简单存档/人看 → CSV。

详见官网：[投递到 COS](https://cloud.tencent.com/document/product/614/14034)。

