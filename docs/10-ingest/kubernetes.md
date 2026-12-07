---
title: 自建 K8s 日志采集
question: 自建 Kubernetes 集群怎么采日志？
outputs: ["CRD 或控制台采集配置"]
official: https://cloud.tencent.com/document/product/614/61244
verified: 2026-12-07
tags: [ingest, k8s]
status: ga
---

# 自建 K8s 日志采集

两条路：

1. 控制台配置（图形化，适合小规模）。
2. CRD 配置（GitOps，推荐生产使用）。

## CRD 最小 YAML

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

## 路径映射

| 容器内路径 | 宿主机路径 |
| --- | --- |
| stdout | 由运行时收集 |
| `/var/log/app.log` | `/var/log/containers/...` 或 volume 映射 |

## 资源占用

DaemonSet 方式每节点一个 LogListener，默认资源见 Helm values，生产建议设
requests/limits。

详见官网：[使用 CRD 配置自建 K8S 集群日志采集](https://cloud.tencent.com/document/product/614/61244)。

