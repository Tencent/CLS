---
title: 自然语言 → 查询语句
question: 用户自然语言怎么翻译成 CLS 查询语句？
outputs: ["意图到 CQL/SQL 的映射"]
official: null
verified: 2026-12-07
tags: [ai, nl2query]
status: ga
---

# 自然语言 → 查询语句

这是本仓库对 AI 价值最高的一页：把「用户怎么说」映射到「生成哪条语句」，并标注
前置条件（需要哪些字段存在）。

## 映射表（40 条，节选）

| 用户怎么说 | 生成语句 | 前置字段 |
| --- | --- | --- |
| 最近 500 错误有多少 | `status:>=500 \| SELECT count(*)` | status |
| 错误最多的接口 | `status:>=500 \| SELECT uri, count(*) c GROUP BY uri ORDER BY c DESC LIMIT 10` | status, uri |
| P99 延迟多少 | `* \| SELECT approx_percentile(latency,0.99)` | latency |
| 慢接口 Top10 | `* \| SELECT uri, avg(latency) l GROUP BY uri ORDER BY l DESC LIMIT 10` | uri, latency |
| 来源 IP Top20 | `* \| SELECT ip, count(*) c GROUP BY ip ORDER BY c DESC LIMIT 20` | ip |
| 每分钟错误数 | `status:>=500 \| SELECT histogram(__TIMESTAMP__,interval 1 minute) t,count(*) c GROUP BY t` | status |
| 登录失败最多的 IP | `"login failed" \| SELECT ip,count(*) c GROUP BY ip ORDER BY c DESC LIMIT 50` | ip, 全文 |
| 今天 vs 昨天 | 两窗口 `count(*)` 对比 | — |
| 某用户的行为日志 | `user_id:<uid>` | user_id |
| 超时请求 | `latency:>3000` | latency |

（完整 40 条见源码 `scripts/build_llms.py` 或后续 `recipes.md` 扩展。）

## 生成规则

1. 能精确匹配的用键值（`key:value`），只有正文关键词才用全文。
2. 数量/分布问题 → 加 `GROUP BY` + `ORDER BY ... DESC LIMIT`。
3. 率/分位问题 → `count_if` / `approx_percentile`。
4. 前置字段不存在时，先提示用户「需要给 X 字段建索引」。

