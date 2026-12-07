---
title: 使用 API 上传日志
question: 不用 SDK，怎么直接 HTTP 上传日志？
outputs: ["可复制的 curl 示例与签名要点"]
official: https://cloud.tencent.com/document/product/614/16873
verified: 2026-12-07
tags: [ingest, api]
status: ga
---

# 使用 API 上传日志

无 SDK 语言可直连 API。核心是 TC3-HMAC-SHA256 签名。

## 签名要点

1. 请求方法 POST，Content-Type `application/json`。
2. 服务名 `cls`，Action `UploadLog`，版本 `2020-10-16`。
3. 用 `<SecretId>/<SecretKey>` 计算签名，时间戳需在有效窗口内。

## curl 示例（占位）

```bash
curl -X POST https://cls.tencentcloudapi.com \
  -H "Authorization: <SIGNED_HEADER>" \
  -H "X-TC-Action: UploadLog" \
  -H "X-TC-Version: 2020-10-16" \
  -H "X-TC-Timestamp: <TS>" \
  -H "Content-Type: application/json" \
  -d '{"TopicId":"<TopicId>","LogGroupList":[...]}'
```

## 常见错误码

| 错误码 | 含义 |
| --- | --- |
| `AuthFailure` | 签名/密钥错误 |
| `InvalidParameter` | 参数不合法 |
| `ResourceNotFound.TopicNotExist` | 主题不存在 |
| `LimitExceeded` | 超过配额 |

详见官网：[使用 API 上传日志](https://cloud.tencent.com/document/product/614/16873)。

