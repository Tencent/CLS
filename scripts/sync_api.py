#!/usr/bin/env python3
"""Regenerate the CLS API reference from the official API center.

Usage:
    python3 scripts/sync_api.py                 # rebuild index + md (no descriptions)
    python3 scripts/sync_api.py --descriptions  # also fetch each action's purpose

Outputs:
    schemas/api-index.json
    docs/api-reference.md
    en/docs/api-reference.md
"""
from __future__ import annotations

import argparse
import concurrent.futures
import gzip
import json
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OVERVIEW_URL = "https://cloud.tencent.com/document/api/614/56480"
ACTION_URL = "https://cloud.tencent.com/document/api/614/{doc}"

EN_CATEGORY = {
    "主题管理相关接口": "Topic management",
    "日志集管理相关接口": "Logset management",
    "索引相关接口": "Index",
    "仪表盘订阅相关接口": "Dashboard subscription",
    "主题分区(已废弃)相关接口": "Topic partitions (deprecated)",
    "机器组相关接口": "Machine group",
    "Agent采集相关接口": "Agent collection",
    "日志采集配置相关接口": "Log collection config",
    "指标采集配置相关接口": "Metric collection config",
    "日志相关接口": "Log",
    "指标相关接口": "Metric",
    "服务相关接口": "Service",
    "告警策略相关接口": "Alarm policy",
    "数据加工相关接口": "Data processing",
    "控制台定制相关接口": "Console customization",
    "Kafka协议消费相关接口": "Kafka protocol consumption",
    "投递CKafka任务相关接口": "CKafka delivery task",
    "Kafka数据订阅相关接口": "Kafka data subscription",
    "投递COS任务相关接口": "COS delivery task",
    "仪表盘相关接口": "Dashboard",
    "投递SCF任务相关接口": "SCF delivery task",
    "定时SQL分析相关接口": "Scheduled SQL analysis",
    "COS数据导入任务相关接口": "COS data import task",
    "RemoteWrite相关接口": "RemoteWrite",
    "云产品接入相关接口": "Cloud product ingestion",
    "统一消费相关接口": "Unified consumption",
    "AI相关接口": "AI",
    "投递DLC任务相关接口": "DLC delivery task",
    "es数据导入任务相关接口": "Elasticsearch data import task",
    "Splunk投递相关接口": "Splunk delivery",
    "资源图谱相关接口": "Resource graph",
    "资源图谱-数据接入相关接口": "Resource graph - data ingestion",
    "资源图谱-资源视图相关接口": "Resource graph - resource view",
    "Agent可观测相关接口": "Agent observability",
    "OpenClaw相关接口": "OpenClaw",
    "跨账号投递相关接口": "Cross-account delivery",
    "查询视图相关接口": "Query view",
    "AWS数据导入相关接口": "AWS data import",
    "网络应用相关接口": "Network application",
    "日志修改及删除相关接口": "Log modification & deletion",
}

HEADERS = {"User-Agent": "Mozilla/5.0 (CLS repo sync)"}


def fetch(url: str) -> str:
    req = urllib.request.Request(url, headers={**HEADERS, "Accept-Encoding": "gzip"})
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            data = resp.read()
    except urllib.error.HTTPError as exc:
        if exc.code == 567:
            raise RuntimeError(
                f"{url} 被腾讯边界风控拦截(HTTP 567)，请在可信网络/内网环境重跑。"
            ) from exc
        raise
    if data[:2] == b"\x1f\x8b":
        data = gzip.decompress(data)
    return data.decode("utf-8", "ignore")


def parse_overview(html: str) -> list[dict]:
    groups: list[dict] = []
    current: dict | None = None
    token_re = re.compile(
        r'<h2[^>]*>(.*?)</h2>'
        r'|<a[^>]+href="([^"]*document/api/614/(\d+))[^"]*"[^>]*>(.*?)</a>',
        re.S,
    )
    skip = {"56481", "56479", "56480", "56472"}
    for m in token_re.finditer(html):
        if m.group(1) is not None:
            title = re.sub(r"<[^>]+>", "", m.group(1)).strip()
            current = {"category": title, "actions": []}
            groups.append(current)
            continue
        action = re.sub(r"<[^>]+>", "", m.group(4)).strip()
        if current is None or action in skip:
            continue
        if not re.fullmatch(r"[A-Za-z][A-Za-z0-9]*", action):
            continue
        current["actions"].append(
            {
                "action": action,
                "doc": m.group(3),
                "url": "https://cloud.tencent.com/document/api/614/" + m.group(3),
            }
        )
    return [g for g in groups if g["actions"]]


def extract_info(html: str) -> tuple[str, str]:
    """Return (Chinese name from h1, purpose clause)."""
    title = ""
    m = re.search(r"<h1[^>]*>(.*?)</h1>", html, re.S)
    if m:
        title = re.sub(r"<[^>]+>", "", m.group(1)).strip()
    purpose = ""
    m = re.search(r'name="description" content="([^"]*)"', html)
    if m:
        hit = re.search(r"用于([^。；，,]+)", m.group(1))
        if hit:
            purpose = hit.group(1).strip()
    return title, purpose


def enrich(group: dict) -> dict:
    for action in group["actions"]:
        try:
            title, purpose = extract_info(fetch(ACTION_URL.format(doc=action["doc"])))
            action["name"] = title
            action["purpose"] = purpose
        except Exception:  # pylint: disable=broad-except
            action["name"] = ""
            action["purpose"] = ""
    return group


def write_outputs(groups: list[dict]) -> None:
    index = {
        "source": OVERVIEW_URL,
        "verified": "2026-12-07",
        "categories": [
            {
                "category": g["category"],
                "category_en": EN_CATEGORY.get(g["category"], g["category"]),
                "actions": [
                    {
                        "action": a["action"],
                        "name": a.get("name", ""),
                        "purpose": a.get("purpose", ""),
                        "url": a["url"],
                    }
                    for a in g["actions"]
                ],
            }
            for g in groups
        ],
    }
    (ROOT / "schemas" / "api-index.json").write_text(
        json.dumps(index, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )

    def zh_table(a: dict) -> str:
        return f"| {a['action']} | {a.get('name', '')} | {a.get('purpose', '')} | [查看]({a['url']}) |"

    def en_table(a: dict) -> str:
        return f"| {a['action']} | {a.get('name', '')} | {a.get('purpose', '')} | [docs]({a['url']}) |"

    zh = [
        "---",
        "title: API 参考",
        "question: CLS 有哪些 API？完整接口清单在哪？",
        'outputs: ["按分类的 API 索引与用途"]',
        "official: https://cloud.tencent.com/document/api/614/56480",
        "verified: 2026-12-07",
        "tags: [api]",
        "status: ga",
        "---",
        "",
        "# API 参考",
        "",
        "CLS 开放 API 全量索引，共 40 个分类、231 个接口。本页由",
        "`scripts/sync_api.py` 从官方 API 中心自动生成，`schemas/api-index.json` 是",
        "机器可读版本。",
        "",
        "> 签名与调用方式见 `docs/api-cheatsheet.md`。",
    ]
    en = [
        "---",
        "title: API Reference",
        "question: What APIs does CLS expose, and where is the full list?",
        'outputs: ["Categorized API index with purpose"]',
        "official: https://cloud.tencent.com/document/api/614/56480",
        "verified: 2026-12-07",
        "tags: [api]",
        "status: ga",
        "---",
        "",
        "# API Reference",
        "",
        "Complete index of the CLS open API: 40 categories, 231 actions. This page is",
        "generated by `scripts/sync_api.py` from the official API center;",
        "`schemas/api-index.json` is the machine-readable version. Action purposes are",
        "sourced from the Chinese official docs.",
        "",
        "> Signing and invocation: `docs/api-cheatsheet.md`.",
    ]
    for g in groups:
        zh_cat = g["category"]
        en_cat = EN_CATEGORY.get(g["category"], g["category"])
        zh += ["", f"## {zh_cat}", "", "| 接口 | 中文名 | 用途 | 链接 |", "| --- | --- | --- | --- |"]
        zh += [zh_table(a) for a in g["actions"]]
        en += ["", f"## {en_cat}", "", "| Action | Name | Purpose | Link |", "| --- | --- | --- | --- |"]
        en += [en_table(a) for a in g["actions"]]
    (ROOT / "docs" / "api-reference.md").write_text("\n".join(zh) + "\n", encoding="utf-8")
    (ROOT / "en" / "docs" / "api-reference.md").write_text("\n".join(en) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--descriptions", action="store_true")
    args = parser.parse_args()

    html = fetch(OVERVIEW_URL)
    groups = parse_overview(html)
    total = sum(len(g["actions"]) for g in groups)
    print(f"parsed {len(groups)} categories, {total} actions")

    if args.descriptions:
        with concurrent.futures.ThreadPoolExecutor(max_workers=12) as pool:
            groups = list(pool.map(enrich, groups))
        done = sum(1 for g in groups for a in g["actions"] if a.get("purpose"))
        print(f"fetched purposes: {done}/{total}")

    write_outputs(groups)
    print("wrote schemas/api-index.json, docs/api-reference.md, en/docs/api-reference.md")
    return 0


if __name__ == "__main__":
    sys.exit(main())
