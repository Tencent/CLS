---
title: 5-minute quickstart
question: How do I see one log right now?
outputs: ["One searchable log"]
official: https://cloud.tencent.com/document/product/614/64538
verified: 2026-12-07
tags: [start, quickstart]
status: ga
---

# 5-minute quickstart

Goal: from zero to "one log shows up in search".

## Console walkthrough

1. Sign in and open CLS in the console.
2. Choose a region `<Region>`, click "Log Topic" → "Create".
3. Name the topic, keep the default logset, confirm.
4. Open the topic → "Index Config", enable full-text index (optionally add key-value indexes for `status`, `ip`).
5. Copy the topic ID `<TopicId>`.
6. Write one test log via SDK/API (see `docs/10-ingest/sdk-upload.md`).
7. Back in the topic, open "Search Analysis", time range "last 15 minutes".
8. Enter `*`, search, see one log.

## Done when

- [ ] `*` returns >= 1 record.
- [ ] A key-value filter like `status:200` filters correctly.

## Troubleshooting

See `docs/90-ops/troubleshooting.md`, "search returns nothing".

See the official doc: [快速体验 CLS](https://cloud.tencent.com/document/product/614/64538).

