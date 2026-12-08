---
title: 错误码速查
question: API 返回错误码怎么办？常见错误码什么意思？
outputs: ["错误码→原因→处置"]
official: https://cloud.tencent.com/document/product/614/16873
verified: 2026-12-08
tags: [api, ops]
status: ga
---

# 错误码速查

CLS 开放 API 的错误统一在响应里返回：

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

定位顺序：先看 `Error.Code` 查下表，再看 `Message`，提工单时带上
`RequestId`。

## 通用错误码

下表是腾讯云 API 的通用错误码，CLS 同样适用：

| 错误码 | 含义 | 常见原因 | 处置 |
| --- | --- | --- | --- |
| `AuthFailure.SignatureFailure` | 签名错误 | SecretId/Key 配错、时钟偏移 | 核对密钥、校时 |
| `AuthFailure.SecretIdNotFound` | SecretId 不存在 | 密钥被删/输错 | 重新生成密钥 |
| `AuthFailure.SignatureExpire` | 签名过期 | 本地时间与服务器差太大 | 同步系统时间 |
| `InvalidParameter` | 参数不合法 | 字段名/类型/取值错 | 对 SDK 模型或 `schemas/` 契约 |
| `InvalidParameterValue` | 参数值不合法 | 取值越界、格式错 | 查官网该接口入参说明 |
| `MissingParameter` | 缺少必填参数 | 少了必填字段 | 补全必填字段 |
| `ResourceNotFound.TopicNotExist` | 主题不存在 | TopicId 错误或已删除 | 用 `DescribeTopics` 核对 ID |
| `LimitExceeded` | 超过配额 | 主题数/分区数等超限 | 查 `90-ops/quotas.md` |
| `RequestLimitExceeded` | 请求频率超限 | 请求太快 | 降频、加重试退避 |
| `UnauthorizedOperation` | 无权限 | CAM 授权不足 | 查 `90-ops/iam.md` 补策略 |
| `FailedOperation` | 操作失败 | 依赖资源/状态异常 | 看 `Message` 具体子码 |
| `InternalError` | 服务内部错误 | 后端异常 | 带 `RequestId` 重试/提工单 |

> 具体到某个 Action 的专用错误码，以官网该 Action 文档的「错误码」一节为准；
> 上表只覆盖最常见的通用码，子码未逐一列举，避免把未核实内容当事实。

## 处置套路

1. 复制 `Error.Code` + `Message` + `RequestId` 三件套。
2. 鉴权类先查密钥和系统时间；参数类先对着 SDK 模型或 `schemas/` 契约核对。
3. 配额/权限类分别看 `docs/90-ops/quotas.md`、`docs/90-ops/iam.md`。
4. 仍无法定位的，带 `RequestId` 走工单。

详见官网：[使用 API 上传日志](https://cloud.tencent.com/document/product/614/16873) 的
常见错误码一节，以及对应 Action 文档。
