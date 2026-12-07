---
title: Resource graph
question: How do I locate related resources when something breaks?
outputs: ["Resource troubleshooting path"]
official: https://cloud.tencent.com/document/product/614/138312
verified: 2026-12-07
tags: [observe, graph]
status: ga
---

# Resource graph

Graphs topics, ingest configs, machine groups, delivery tasks, alarm policies.

## Node/edge model

- Nodes: topic, ingest config, machine group, delivery task, alarm policy.
- Edges: writes, binds, delivers, monitors.

## Typical path

```text
Alarm fires → topic → ingest config → machine group → faulty host
```

See [资源图谱](https://cloud.tencent.com/document/product/614/138312).

