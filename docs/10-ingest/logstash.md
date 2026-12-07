---
title: Logstash 日志上传
question: 已有 Logstash，怎么把日志送到 CLS？
outputs: ["Logstash output 配置"]
official: https://cloud.tencent.com/document/product/614/111986
verified: 2026-12-07
tags: [ingest, logstash]
status: ga
---

# Logstash 日志上传

在 Logstash pipeline 末尾加 output 插件。

## 配置（占位）

```conf
output {
  cls {
    secret_id => "<SecretId>"
    secret_key => "<SecretKey>"
    region => "<Region>"
    topic_id => "<TopicId>"
  }
}
```

## 性能参数

- 调大 `workers` 与批量大小提升吞吐。
- 大流量场景建议中间接 Kafka 再送 CLS，避免背压。

详见官网：[Logstash 日志上传](https://cloud.tencent.com/document/product/614/111986)。

