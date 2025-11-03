# client_remote.py
import asyncio
from mcp import ClientSession
from mcp.client.streamable_http import streamablehttp_client

async def main():
    # Replace with your Linode public IP
    LINODE_IP = "172.235.18.72"
    url = f"http://{LINODE_IP}:8000/mcp"
    
    print(f"Connecting to MCP server at: {url}")
    print("---")
    
    async with streamablehttp_client(url) as (read, write, get_session_id):
        async with ClientSession(read, write) as session:
            await session.initialize()
            
            # List available tools
            tools = await session.list_tools()
            print("Available Tools:")
            for tool in tools.tools:
                print(f"  - {tool.name}: {tool.description}")
                if tool.inputSchema:
                    print(f"    Schema: {tool.inputSchema}")
            print()
            
            # Call the add tool
            result = await session.call_tool("add", {"a": 21, "b": 21})
            print("Result from server:", result)

if __name__ == "__main__":
    asyncio.run(main())
