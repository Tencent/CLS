---
title: LogListener 安装与配置
question: LogListener 怎么安装、机器组怎么绑定、采集配置怎么写？
outputs: ["LogListener 采集配置 JSON"]
official: https://cloud.tencent.com/document/product/614/122939
verified: 2026-12-07
tags: [ingest, loglistener]
status: ga
---

# LogListener 安装与配置

LogListener 是 CLS 官方采集器，运行在主机/K8s 节点上，负责采集并上报日志。

## 安装（Linux）

以官网安装脚本为准（占位）：

```bash
# 从官网控制台获取最新安装命令，示例结构：
curl -fsSL https://mirrors.tencent.com/install/cls/loglistener.sh | sh
```

安装时关联机器组（`-i` 机器组标识等参数以版本为准）。

## 采集配置（JSON 结构）

```json
{
  "paths": ["/var/log/nginx/access.log"],
  "log_type": "multiline_log",
  "extract_rule": {
    "first_line_regex": "^\\d{4}-\\d{2}-\\d{2}",
    "keys": ["time", "level", "message"],
    "delimiter": " "
  }
}
```

## 5 个高频坑

| 坑 | 说明 |
| --- | --- |
| 路径通配 | 通配符需覆盖轮转文件 `*.log.*` |
| 编码 | 中文日志需确认 UTF-8 |
| 时区 | 时间字段非 UTC 时需指定时区 |
| inode 轮转 | `rename` 轮转场景需正确跟踪 |
| 容器内路径 | 容器日志要映射到宿主机路径 |

详见官网：[LogListener 安装指南](https://cloud.tencent.com/document/product/614/122939)。

