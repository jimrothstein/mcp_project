
# no user here, hardcoded request.
# the agent (LLM) breaks request into pieces and figures out what tools need to call.
import asyncio, json
from openai import AsyncOpenAI            # works with any compatible endpoint
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

llm = AsyncOpenAI(base_url="http://localhost:11434/v1", api_key="x")  # e.g. Ollama
MODEL = "llama3.1"

async def main(task):
    params = StdioServerParameters(command="uvx", args=["mcp-server-fetch"])
    async with stdio_client(params) as (r, w), ClientSession(r, w) as mcp:
        await mcp.initialize()
        tools = [{"type": "function", "function": {
                    "name": t.name, "description": t.description,
                    "parameters": t.inputSchema}}
                 for t in (await mcp.list_tools()).tools]
        msgs = [{"role": "user", "content": task}]
        for step in range(8):                      # hard cap on steps
            resp = await llm.chat.completions.create(
                model=MODEL, messages=msgs, tools=tools)
            msg = resp.choices[0].message
            msgs.append(msg)
            if not msg.tool_calls:                 # model decided it's done
                return msg.content
            for call in msg.tool_calls:            # model decided to act
                out = await mcp.call_tool(call.function.name,
                                          json.loads(call.function.arguments))
                msgs.append({"role": "tool", "tool_call_id": call.id,
                             "content": str(out.content)})

print(asyncio.run(main("Fetch example.com and summarize it in one line.")))