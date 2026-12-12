#  version 1
# Purpose:  understand steps in mcp with remote server.
# deepwiki.com is a collection of apis.  
import asyncio
# import json

from mcp import ClientSession
from mcp.client.streamable_http import streamable_http_client

## To USE: cd ~/code/mcp_project/deepwiki-mcp
## .venv/bin/python deepwiki-mcp.py

URL = "https://mcp.deepwiki.com/mcp"
REPO = "modelcontextprotocol/python-sdk"
#QUESTION = "What transports does this SDK support?"
QUESTION = "Tell me something about Creating FastMCP server (one sentence is enough)."


async def main():
    async with streamable_http_client(URL) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()

            result = await session.list_tools()

            #for tool in result.tools:
                #print(f"\nTool: {tool.name}")
                #print(tool.description)
                #print(json.dumps(tool.input_schema, indent=2))

            # now ask question
            result = await session.call_tool(
                "ask_wiki_question",
                {"repoName": REPO, "question": QUESTION},
            )

            print(f"\n{REPO} -- {QUESTION}\n")
            for block in result.content:
                print(block.text)



# interactive, use this:
#await main()

# run from terminal, use this
if __name__ == "__main__":
    asyncio.run(main())
