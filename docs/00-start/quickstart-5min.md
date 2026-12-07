---
title: 5 分钟快速体验
question: 我现在就想看到一条日志，怎么做？
outputs: ["一条可检索的日志"]
official: https://cloud.tencent.com/document/product/614/64538
verified: 2026-12-07
tags: [start, quickstart]
status: ga
---

# 5 分钟快速体验

目标：从 0 到「控制台里检索到 1 条日志」。

## 控制台 8 步

1. 登录控制台，进入日志服务（Console 地址见产品入口）。
2. 选择地域 `<Region>`，点击「日志主题」→「创建日志主题」。
3. 输入主题名称，日志集可默认，点击确定。
4. 进入主题，点击「索引配置」，开启全文索引（可选：为 `status`、`ip` 建键值索引）。
5. 复制主题 ID `<TopicId>`。
6. 用 SDK/API 写入一条测试日志（见 `docs/10-ingest/sdk-upload.md` 最小示例）。
7. 回到主题，点击「检索分析」，时间范围选「最近 15 分钟」。
8. 输入 `*` 点击检索，看到 1 条日志即完成。

## 结束条件

- [ ] 检索框输入 `*` 返回 ≥ 1 条。
- [ ] 换一个键值条件（如 `status:200`）能正确过滤。

## 失败兜底

查不到时按 `docs/90-ops/troubleshooting.md` 的「检索不到日志」章节排查。

> 需要截图？控制台界面以当前版本为准，见
> [快速体验](https://cloud.tencent.com/document/product/614/64538)。

