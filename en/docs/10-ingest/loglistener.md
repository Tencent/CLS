---
title: LogListener install & config
question: How do I install LogListener, bind machine groups, write ingest config?
outputs: ["LogListener ingest config JSON"]
official: https://cloud.tencent.com/document/product/614/122939
verified: 2026-12-07
tags: [ingest, loglistener]
status: ga
---

# LogListener install & config

LogListener is the official CLS collector running on hosts/K8s nodes.

## Install (Linux)

Use the one-command installer shown in the console's "Install LogListener" page.
The snippet below is structural only (not a real URL):

```bash
curl -fsSL https://<install-script-url> | sh
```

## Ingest config (JSON shape)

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

## Five common pitfalls

| Pitfall | Note |
| --- | --- |
| Path glob | Cover rotated files `*.log.*` |
| Encoding | Chinese logs need UTF-8 |
| Timezone | Non-UTC timestamps need a zone |
| inode rotation | Track `rename` rotation correctly |
| Container paths | Map to host paths |

See [LogListener 安装指南](https://cloud.tencent.com/document/product/614/122939).

