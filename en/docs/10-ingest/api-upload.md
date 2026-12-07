---
title: Upload logs via API
question: How do I upload logs over HTTP without an SDK?
outputs: ["Copyable curl and signing notes"]
official: https://cloud.tencent.com/document/product/614/16873
verified: 2026-12-07
tags: [ingest, api]
status: ga
---

# Upload logs via API

Languages without an SDK can call the API directly. Signing is TC3-HMAC-SHA256.

## Signing essentials

1. POST, Content-Type `application/json`.
2. Service `cls`, Action `UploadLog`, version `2020-10-16`.
3. Sign with `<SecretId>/<SecretKey>`, timestamp in valid window.

## curl example (placeholder)

```bash
curl -X POST https://cls.tencentcloudapi.com \
  -H "X-TC-Action: UploadLog" \
  -H "X-TC-Version: 2020-10-16" \
  -H "Content-Type: application/json" \
  -d '{"TopicId":"<TopicId>","LogGroupList":[...]}'
```

## Common error codes

| Code | Meaning |
| --- | --- |
| `AuthFailure` | Bad signature/key |
| `InvalidParameter` | Invalid parameter |
| `ResourceNotFound.TopicNotExist` | Topic missing |
| `LimitExceeded` | Quota exceeded |

See [使用 API 上传日志](https://cloud.tencent.com/document/product/614/16873).

