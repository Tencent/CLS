---
title: Logstash upload
question: How do I ship logs to CLS with Logstash?
outputs: ["Logstash output config"]
official: https://cloud.tencent.com/document/product/614/111986
verified: 2026-12-07
tags: [ingest, logstash]
status: ga
---

# Logstash upload

Add an output plugin at the end of the pipeline.

## Config (field names per the official plugin)

```conf
output {
  cls {
    # region / topic / secret fields: see the official plugin params
  }
}
```

## Performance

- Raise `workers` and batch size for throughput.
- For heavy traffic, stage through Kafka to avoid backpressure.

See [Logstash 日志上传](https://cloud.tencent.com/document/product/614/111986).

