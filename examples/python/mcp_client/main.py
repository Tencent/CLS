#!/usr/bin/env python3
"""Show the MCP server config and a sample initialize/list_topics handshake."""
from __future__ import annotations

import json
import sys


def config() -> dict:
    return {
        "mcpServers": {
            "cls": {
                "command": "npx",
                "args": ["-y", "@tencent-cloud/cls-mcp-server"],
                "env": {
                    "TENCENTCLOUD_SECRET_ID": "<SecretId>",
                    "TENCENTCLOUD_SECRET_KEY": "<SecretKey>",
                    "TENCENTCLOUD_REGION": "<Region>",
                },
            }
        }
    }


def main() -> int:
    print(json.dumps(config(), ensure_ascii=False, indent=2))
    if "--dry-run" in sys.argv:
        print("[dry-run] config only; start the server and call list_topics with an MCP client.")
        return 0
    print("Wire this config into your MCP client, then call list_topics.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

