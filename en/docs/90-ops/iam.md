---
title: Access control
question: How do I grant permissions and use sub-accounts/API keys?
outputs: ["CAM policy templates"]
official: https://cloud.tencent.com/document/product/614/35564
verified: 2026-12-07
tags: [ops, iam]
status: ga
---

# Access control

## CAM policy (example)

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

## Best practices

- Separate read-only / write-only / admin roles.
- Programs use sub-account + least-privilege keys.
- Use temporary credentials for short-lived needs.

See [权限管理](https://cloud.tencent.com/document/product/614/35564).

