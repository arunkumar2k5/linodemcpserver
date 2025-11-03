# client.py
import asyncio
from mcp import ClientSession
from mcp.client.streamable_http import streamablehttp_client

async def main():
    url = "http://127.0.0.1:8000/mcp"
    async with streamablehttp_client(url) as (read, write, get_session_id):
        async with ClientSession(read, write) as session:
            await session.initialize()            # JSON-RPC „initialize“

            # List available tools
            tools = await session.list_tools()
            print("Verfügbare Tools:")
            for tool in tools.tools:
                print(f"  - {tool.name}: {tool.description}")
                if tool.inputSchema:
                    print(f"    Schema: {tool.inputSchema}")
            print()

            result = await session.call_tool("add", {"a": 21, "b": 21})
            print("Ergebnis vom Server:", result)

if __name__ == "__main__":
    asyncio.run(main())
