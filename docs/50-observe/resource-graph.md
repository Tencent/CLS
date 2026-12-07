---
title: 资源图谱
question: 出问题怎么定位关联资源？
outputs: ["资源排障路径"]
official: https://cloud.tencent.com/document/product/614/138312
verified: 2026-12-07
tags: [observe, graph]
status: ga
---

# 资源图谱

资源图谱把主题、采集配置、机器组、投递任务等资源画成图，帮助快速定位关联。

## 节点/边模型

- 节点：日志主题、采集配置、机器组、投递任务、告警策略。
- 边：写入、绑定、投递、监控关系。

## 典型排障路径

```text
告警触发 → 定位主题 → 看采集配置 → 查机器组 → 定位异常主机
```

详见官网：[资源图谱](https://cloud.tencent.com/document/product/614/138312)。

