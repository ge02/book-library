from mcp.server import MCPServer

mcp = MCPServer("BookServer")

@mcp.tool()
def hello(name: str) -> str:
    """Placeholder tool that returns a greeting message. Only tests the setup. Remove after testing."""
    return f"Hello, {name}!"

if __name__ == "__main__":
    mcp.run(transport="streamable-http", host="127.0.0.1", port=7000)
