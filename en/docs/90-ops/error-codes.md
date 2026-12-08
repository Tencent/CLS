---
title: Error code quick reference
question: What do common CLS API error codes mean and how do I fix them?
outputs: ["Error code → cause → fix"]
official: https://cloud.tencent.com/document/product/614/16873
verified: 2026-12-08
tags: [api, ops]
status: ga
---

# Error code quick reference

CLS API errors are returned in the response body:

```json
{
  "Response": {
    "Error": {
      "Code": "ResourceNotFound.TopicNotExist",
      "Message": "The specified log topic does not exist."
    },
    "RequestId": "xxxx-xxxx-xxxx"
  }
}
```

Read `Error.Code` first, look it up below, then read `Message`. When opening a
ticket, include the `RequestId`.

## Common error codes

These are Tencent Cloud API common codes and also apply to CLS:

| Code | Meaning | Common cause | Fix |
| --- | --- | --- | --- |
| `AuthFailure.SignatureFailure` | Bad signature | Wrong SecretId/Key, clock skew | Check credentials, sync time |
| `AuthFailure.SecretIdNotFound` | SecretId missing | Key deleted or mistyped | Regenerate the key |
| `AuthFailure.SignatureExpire` | Signature expired | Large clock offset | Sync system time |
| `InvalidParameter` | Invalid parameter | Wrong field name/type/value | Check SDK model or `schemas/` |
| `InvalidParameterValue` | Invalid value | Out of range or bad format | Check the action's input docs |
| `MissingParameter` | Missing required parameter | Required field omitted | Add the required field |
| `ResourceNotFound.TopicNotExist` | Topic missing | Wrong or deleted TopicId | Verify with `DescribeTopics` |
| `LimitExceeded` | Quota exceeded | Too many topics/partitions etc. | See `90-ops/quotas.md` |
| `RequestLimitExceeded` | Rate limited | Requests too fast | Back off and retry |
| `UnauthorizedOperation` | No permission | Insufficient CAM policy | See `90-ops/iam.md` |
| `FailedOperation` | Operation failed | Dependency/state error | Read `Message` for the sub-code |
| `InternalError` | Internal service error | Backend fault | Retry or open a ticket with `RequestId` |

> Action-specific error codes live in each action's official doc page; this table
> covers only the most common general codes and does not enumerate every sub-code.

## Debugging loop

1. Copy `Error.Code`, `Message`, and `RequestId`.
2. For auth errors check credentials and clock; for parameter errors diff against
   the SDK model or `schemas/`.
3. For quota/permission errors see `docs/90-ops/quotas.md` and `docs/90-ops/iam.md`.
4. If unresolved, open a ticket with the `RequestId`.

See the official docs: [Upload logs over API](https://cloud.tencent.com/document/product/614/16873).
