"""List tools from the DeepWiki MCP server (mcp SDK >= 2.x, 'Client' API).

Works three ways:

    python deepwiki-mcp2.py          # terminal
    %run deepwiki-mcp2.py            # VS Code Interactive / notebook cell
    await main()                     # notebook, explicit control
"""

import asyncio
import sys
from collections.abc import Coroutine
from typing import Any

from mcp import Client
from mcp.shared.exceptions import MCPError

URL = "https://mcp.deepwiki.com/mcp"


async def main() -> None:
    async with Client(URL, read_timeout_seconds=30) as client:
        result = await client.list_tools()
        for tool in result.tools:
            print(tool.name)


def _run(coro: Coroutine[Any, Any, None]) -> None:
    """Run coro, tolerating an already-running loop (Jupyter / Interactive Window).

    asyncio.run() refuses to start when a loop is live, which is the case in a
    kernel. nest_asyncio2 patches asyncio.run into a reentrant version, the same
    trick ipykernel uses for its Tk event loop.
    """
    try:
        asyncio.get_running_loop()
    except RuntimeError:
        asyncio.run(coro)  # plain script
        return

    import nest_asyncio2

    nest_asyncio2.apply()
    asyncio.run(coro)  # patched: reentrant run on the existing loop


if __name__ == "__main__":
    try:
        _run(main())
    except (MCPError, OSError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        raise SystemExit(1) from exc
