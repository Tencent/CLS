---
title: Natural language to query
question: How do I translate user intent into CLS queries?
outputs: ["Intent-to-query mapping"]
official: null
verified: 2026-12-07
tags: [ai, nl2query]
status: ga
---

# Natural language to query

This is the highest-value page for AI: mapping "how users phrase it" to "which
query to generate", plus the fields the query requires.

## Mapping (40 entries, excerpt)

| User says | Generated query | Required fields |
| --- | --- | --- |
| How many 500 errors recently? | `status:>=500 \| SELECT count(*)` | status |
| Which endpoint errors most? | `status:>=500 \| SELECT uri, count(*) c GROUP BY uri ORDER BY c DESC LIMIT 10` | status, uri |
| What is P99 latency? | `* \| SELECT approx_percentile(latency,0.99)` | latency |
| Top 10 slow endpoints | `* \| SELECT uri, avg(latency) l GROUP BY uri ORDER BY l DESC LIMIT 10` | uri, latency |
| Top 20 source IPs | `* \| SELECT ip, count(*) c GROUP BY ip ORDER BY c DESC LIMIT 20` | ip |
| Errors per minute | `status:>=500 \| SELECT histogram(__TIMESTAMP__,interval 1 minute) t,count(*) c GROUP BY t` | status |
| Most login failures by IP | `"login failed" \| SELECT ip,count(*) c GROUP BY ip ORDER BY c DESC LIMIT 50` | ip, full-text |
| Today vs yesterday | Two-window `count(*)` comparison | — |
| A user's activity | `user_id:<uid>` | user_id |
| Timed-out requests | `latency:>3000` | latency |

## Generation rules

1. Exact match → key-value (`key:value`); body keyword → full-text.
2. Count/distribution → `GROUP BY` + `ORDER BY ... DESC LIMIT`.
3. Rate/percentile → `count_if` / `approx_percentile`.
4. Missing required field → tell the user "index field X first".

