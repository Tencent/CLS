---
title: FluentBit upload
question: How do I ship logs to CLS with FluentBit?
outputs: ["FluentBit output config"]
official: https://cloud.tencent.com/document/product/614/95270
verified: 2026-12-07
tags: [ingest, fluentbit]
status: ga
---

# FluentBit upload

With an existing FluentBit pipeline, add one output plugin.

## Config (field names per the official plugin)

```ini
[OUTPUT]
    Name     cls          # official plugin name per docs
    Match    *
    # region / topic / secret fields: see the official output plugin params
```

## FluentBit vs LogListener

| Dimension | FluentBit | LogListener |
| --- | --- | --- |
| Ecosystem | CNCF generic | CLS-specific |
| Config | Generic syntax | CLS ingest config |
| Choose | Existing unified layer | Pure CLS |

## Buffering & retry

- Enable disk buffering to avoid loss during outage.
- Set a reasonable `Retry_Limit`.

See [FluentBit 日志上传](https://cloud.tencent.com/document/product/614/95270).

