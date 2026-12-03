import asyncio
from mcp import Client

async def main():
    async with Client("https://mcp.deepwiki.com/mcp") as client:
        tools = await client.list_tools()
        print([t.name for t in tools.tools])

asyncio.run(main())
