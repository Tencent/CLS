---
title: Java Appender zero-change
question: How do I connect Java to CLS without code changes?
outputs: ["Log4j2 / Logback config"]
official: https://cloud.tencent.com/document/product/614/66244
verified: 2026-12-07
tags: [ingest, java, appender]
status: ga
---

# Java Appender zero-change

Appenders send logs asynchronously without touching business code.

## Logback (logback.xml)

```xml
<appender name="CLS" class="com.tencentcloudapi.cls.logback.ClsLogbackAppender">
    <secretId><SecretId></secretId>
    <secretKey><SecretKey></secretKey>
    <region><Region></region>
    <topicId><TopicId></topicId>
    <totalSizeInBytes>104857600</totalSizeInBytes>
</appender>
<root level="INFO">
    <appender-ref ref="CLS"/>
</root>
```

## Common errors

| Error | Cause |
| --- | --- |
| Auth failure | Wrong SecretId/Key |
| Topic not found | Wrong topicId/region |
| Send timeout | Network/batch params |

> Runnable version in `examples/java/logback_appender`. See
> [使用 Log4j Appender 上传日志](https://cloud.tencent.com/document/product/614/66244).

