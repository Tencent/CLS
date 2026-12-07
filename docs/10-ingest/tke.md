---
title: TKE 一键采集
question: TKE 上怎么一键开启日志采集？
outputs: ["TKE 采集开启步骤"]
official: https://cloud.tencent.com/document/product/614/101449
verified: 2026-12-07
tags: [ingest, tke]
status: ga
---

# TKE 一键采集

TKE（托管 K8s）可在控制台直接开启日志采集，无需手动装 LogListener。

## 步骤

1. 进入 TKE 集群 → 日志采集（或 CLS 侧入口）。
2. 开启日志采集，选择日志主题（可自动创建）。
3. 选择采集源：stdout 或容器内文件路径。
4. 配置提取规则（JSON / 分隔符 / 正则）。
5. 保存后，到 CLS 检索分析验证。

## 与自建 K8s 的差异

| 维度 | TKE | 自建 K8s |
| --- | --- | --- |
| 安装 | 控制台一键 | 手动部署 |
| 配置 | 控制台为主 | CRD GitOps |
| 主题创建 | 可自动 | 手动或 IaC |

详见官网：[采集 TKE K8s 集群日志](https://cloud.tencent.com/document/product/614/101449)。

