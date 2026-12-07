---
title: Self-hosted K8s ingestion
question: How do I collect logs from self-hosted Kubernetes?
outputs: ["CRD or console ingest config"]
official: https://cloud.tencent.com/document/product/614/61244
verified: 2026-12-07
tags: [ingest, k8s]
status: ga
---

# Self-hosted K8s ingestion

Two paths: console config (small scale) and CRD (GitOps, recommended for
production).

## Minimal CRD

```yaml
apiVersion: cls.cloud.tencent.com/v1
kind: LogConfig
metadata:
  name: app-log
spec:
  topicId: "<TopicId>"
  inputDetail:
    type: container_stdout
    containerStdout:
      namespace: default
      workloads:
        - name: my-app
          containers: ["*"]
  extractRule:
    logType: json_log
    keys: ["level", "message"]
```

## Path mapping

| Container path | Host path |
| --- | --- |
| stdout | Collected by runtime |
| `/var/log/app.log` | volume-mapped path |

## Resource

DaemonSet runs one LogListener per node; set requests/limits in production.

See [使用 CRD 配置自建 K8S 集群日志采集](https://cloud.tencent.com/document/product/614/61244).

