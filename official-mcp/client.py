# To run: uv run client.py
# client.py
# connects to server.py over stdio, lists tools, calls "add"

import asyncio
import sys
from pathlib import Path

from mcp import Client, StdioServerParameters

SERVER = Path(__file__).with_name("server.py")


async def main() -> None:
    params = StdioServerParameters(command=sys.executable, args=[str(SERVER)])
    async with Client(params) as client:
        for tool in (await client.list_tools()).tools:
            print(f"tool: {tool.name} - {tool.description}")

        result = await client.call_tool("add", {"a": 1, "b": 2})
        print(f"add(1, 2) -> {result.structured_content}")


if __name__ == "__main__":
    asyncio.run(main())
