---
title: 数据导入
question: 有一堆历史日志文件，怎么导入 CLS？
outputs: ["历史数据导入方式"]
official: https://cloud.tencent.com/document/product/614/66675
verified: 2026-12-07
tags: [ingest, import]
status: ga
---

# 数据导入

历史文件可通过对象存储或本地文件导入。

## 方式

| 方式 | 场景 | 说明 |
| --- | --- | --- |
| COS 导入 | 大文件、已归档 | 从 COS 桶读取 |
| 本地文件导入 | 少量、一次性 | 控制台上传/工具 |

## 要求

- 文件格式需符合导入规范（按行/压缩包）。
- 一次性 vs 周期：历史归档用一次性，增量用周期导入。

详见官网：[数据导入](https://cloud.tencent.com/document/product/614/66675)。

