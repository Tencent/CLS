---
title: Java Appender 零改造接入
question: Java 项目怎么零改造接 CLS？
outputs: ["Log4j2 / Logback 配置"]
official: https://cloud.tencent.com/document/product/614/66244
verified: 2026-12-07
tags: [ingest, java, appender]
status: ga
---

# Java Appender 零改造接入

使用 Appender 后，应用无需改业务代码，日志自动异步上报。

## Logback（logback.xml）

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

## 常见报错

| 报错 | 原因 |
| --- | --- |
| 鉴权失败 | SecretId/Key 错 |
| 主题不存在 | topicId 错或地域不符 |
| 发送超时 | 网络/批量参数 |

> 完整可运行版见 `examples/java/logback_appender`。详见官网：
> [使用 Log4j Appender 上传日志](https://cloud.tencent.com/document/product/614/66244)。

