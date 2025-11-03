from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Demo-Server", stateless_http=True, host="0.0.0.0", port=8000)

@mcp.tool(description="To add two numbers and return the result")
def add(a: int, b: int) -> int:
    return a + b

if __name__ == "__main__":
    # Simple run - works with MCP SDK 1.20.0+
    # By default, FastMCP binds to 0.0.0.0 (accessible externally)
    mcp.run(transport="streamable-http")

