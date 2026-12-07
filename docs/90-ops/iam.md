---
title: 权限管理
question: 权限怎么给？子账号和 API 密钥怎么用？
outputs: ["CAM 策略模板"]
official: https://cloud.tencent.com/document/product/614/35564
verified: 2026-12-07
tags: [ops, iam]
status: ga
---

# 权限管理

## CAM 策略模板（示例）

```json
{
  "version": "2.0",
  "statement": [{
    "effect": "allow",
    "action": ["cls:SearchLog", "cls:DescribeTopics"],
    "resource": ["*"]
  }]
}
```

## 最佳实践

- 只读 / 只写 / 管理员三种角色分开。
- 程序用子账号 + 最小权限 API 密钥。
- 临时场景用临时密钥。

详见官网：[权限管理](https://cloud.tencent.com/document/product/614/35564)。

