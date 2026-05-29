import os

from fastmcp.server import create_proxy

# Environment variables:
# - REMOTE_MCP_URL: deployed Horizon/FastMCP server URL ending with /mcp
# - REMOTE_MCP_AUTH_TOKEN: optional Bearer token if remote auth is enabled
REMOTE_MCP_URL = os.getenv(
    "REMOTE_MCP_URL",
    "https://corresponding-indigo-gorilla.fastmcp.app/mcp",
)
REMOTE_MCP_AUTH_TOKEN = os.getenv("REMOTE_MCP_AUTH_TOKEN")

config: dict = {
    "mcpServers": {
        "upstream": {
            "url": REMOTE_MCP_URL,
        }
    }
}

if REMOTE_MCP_AUTH_TOKEN:
    config["mcpServers"]["upstream"]["headers"] = {
        "Authorization": f"Bearer {REMOTE_MCP_AUTH_TOKEN}"
    }

# Keep variable name `mcp` so `fastmcp run proxy.py` can auto-discover it.
mcp = create_proxy(config, name="Prakash Expense Tracker Server")

if __name__ == "__main__":
    mcp.run()
    