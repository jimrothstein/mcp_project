"""List tools from the DeepWiki MCP server (mcp SDK >= 2.x, 'Client' API).

Interactive (IPython / VS Code Interactive):
    await main()

Terminal:
    python deepwiki-mcp2.py
"""

import asyncio
import sys

from mcp import Client
from mcp.shared.exceptions import MCPError

URL = "https://mcp.deepwiki.com/mcp"


async def main() -> None:
    async with Client(URL, read_timeout_seconds=30) as client:
        result = await client.list_tools()
        for tool in result.tools:
            print(tool.name)


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except (MCPError, OSError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        raise SystemExit(1) from exc
