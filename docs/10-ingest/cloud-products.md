---
title: 云产品日志接入
question: 云产品日志怎么一键接入 CLS？
outputs: ["可接入的云产品清单"]
official: https://cloud.tencent.com/document/product/614/33494
verified: 2026-12-07
tags: [ingest, cloud-products]
status: ga
---

# 云产品日志接入

部分云产品支持一键投递日志到 CLS，无需装采集器。

## 常见云产品（示例）

| 云产品 | 日志类型 | 开关位置 |
| --- | --- | --- |
| CDN | 访问日志 | CDN 控制台 |
| CLB | 访问/健康检查日志 | CLB 控制台 |
| COS | 操作审计 | COS 控制台 |
| WAF | 攻击/访问日志 | WAF 控制台 |

> 具体支持范围以官网「采集概述」内云产品列表为准：
> [采集概述](https://cloud.tencent.com/document/product/614/33494)。

## 注意

- 一键接入通常会在 CLS 自动创建主题，注意命名与索引配置。
- 云产品日志量大，建议按需关闭不必要的索引字段。

