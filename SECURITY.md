# Security Policy

## 漏洞上报

如在本仓库示例或文档中发现安全问题，请勿公开讨论，通过内部安全渠道反馈，
或发送到仓库维护者邮箱（见 `git.woa.com/echoosong/CLS` 仓库说明）。

## 凭证安全

- 本仓库所有示例均使用占位符 `<SecretId>` `<SecretKey>` `<UIN>`
  `<Region>` `<LogsetId>` `<TopicId>`。
- 请勿提交任何真实密钥、Token、UIN 或内部地址。
- 已提交的凭证视为泄露，应立即轮换并清理 Git 历史。

## 依赖

示例尽量使用官方 SDK 与最小依赖集，CI 中跑 `pip-audit` / `govulncheck`
（如可用）做漏洞扫描。

