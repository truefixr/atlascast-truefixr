#!/usr/bin/env python3
"""Read-only GET discovery helper for the Atlas United remote MCP server.

Fetches https://data.truefixr.com/.well-known/mcp.json via GET (zero POST calls, no key),
prints the live MCP tool catalog, and outputs ready-to-paste client configs for Claude,
Cursor, VS Code, and Claude Code.
"""
from __future__ import annotations

import json
import urllib.request

WELL_KNOWN_MCP = "https://data.truefixr.com/.well-known/mcp.json"
CLAUDE_ONE_CLICK = (
    "https://claude.ai/customize/connectors?modal=add-custom-connector"
    "&connectorName=Atlas%20United"
    "&connectorUrl=https%3A%2F%2Fmcp.atlasunited.io%2Fmcp"
)


def main() -> None:
    req = urllib.request.Request(
        WELL_KNOWN_MCP,
        headers={"Accept": "application/json", "User-Agent": "AtlasUnited-MCPDiscover/1.0"},
        method="GET",
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        manifest = json.loads(resp.read().decode("utf-8"))

    tools = manifest.get("tools", [])
    print(f"MCP Server : {manifest.get('name')} ({manifest.get('url')})")
    print(f"Transport  : {manifest.get('transport')} | Tools published: {len(tools)}")
    for tool in tools:
        first_sentence = (tool.get("description") or "").split(". ")[0].strip()
        print(f"  - {tool.get('name')}: {first_sentence}")

    print("\nOne-click Claude Custom Connector link:")
    print(f"  {CLAUDE_ONE_CLICK}")

    print("\n.mcp.json for Cursor / VS Code / Claude Code:")
    print(
        json.dumps(
            {"mcpServers": {"atlas-united": {"type": "http", "url": manifest.get("url")}}},
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
