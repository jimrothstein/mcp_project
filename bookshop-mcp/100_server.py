# REF:   https://py.sdk.modelcontextprotocol.io/servers/tools/

# To run: uv run mcp dev 100_server.py
from mcp.server import MCPServer

mcp = MCPServer("Bookshop")


# a decorator (ie wrapping the inner function)
# python creates schema for search_books and its args
@mcp.tool()
def search_books(query: str, limit: int) -> str:
    """Search the catalog by title or author."""
    return f"Found 3 books matching {query!r} (showing up to {limit})."
