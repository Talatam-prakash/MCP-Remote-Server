# MCP Remote Server

This project creates a FastMCP server, deploys it on Prefect Horizon, and connects it to Claude Desktop.

You have two ways to use it in Claude Desktop:

- Direct remote connection (best, usually needs Claude desktop support for remote MCP)
- Local proxy connection (useful when direct remote flow is not available in your plan/setup)

## 1) Create the FastMCP server

`main.py` defines the MCP server and tools:

- `add`
- `subtract`
- `multiply`
- `divide`

Install dependencies:

```bash
cd "/Users/talatamprakashnaidu/Documents/Data science/MCP remote server"
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Run locally (optional test):

```bash
python main.py
```

## 2) Deploy on Prefect Horizon

1. Push this repository to GitHub.
2. Open [https://horizon.prefect.io](https://horizon.prefect.io) and sign in with GitHub.
3. Create a new server and select this repo.
4. Set entrypoint to `main.py` (or `main.py:mcp`).
5. Deploy.

After deployment you will get a remote MCP URL similar to:

```text
https://your-server-name.fastmcp.app/mcp
```

Use Horizon Inspector to confirm tools are visible.

## 3) Connect Claude Desktop directly (remote URL)

If your Claude Desktop setup supports direct remote MCP connection, add the remote URL:

```json
{
  "mcpServers": {
    "expense-tracker-remote": {
      "url": "https://your-server-name.fastmcp.app/mcp"
    }
  }
}
```

If Horizon authentication is enabled, include the required auth configuration/token as provided in Horizon.

## 4) Connect Claude Desktop using a local proxy

If direct remote connection is unavailable in your plan/setup, run a local proxy server and connect Claude Desktop to that local process.

`proxy.py` proxies your deployed remote server and exposes it as local STDIO MCP.

Run proxy:

```bash
cd "/Users/talatamprakashnaidu/Documents/Data science/MCP remote server"
source .venv/bin/activate
fastmcp run proxy.py --no-banner
```

Then configure Claude Desktop to use the local proxy command:

```json
{
  "mcpServers": {
    "expense-tracker-proxy": {
      "command": "/Users/talatamprakashnaidu/Documents/Data science/MCP remote server/.venv/bin/fastmcp",
      "args": [
        "run",
        "/Users/talatamprakashnaidu/Documents/Data science/MCP remote server/proxy.py",
        "--no-banner"
      ]
    }
  }
}
```

Restart Claude Desktop after updating config.

## 5) Common issues

- No tools visible in proxy/Claude:
  - Confirm proxy points to the correct deployed URL ending with `/mcp`.
  - If Horizon auth is enabled, ensure proxy includes required auth.
  - Confirm your local environment has `fastmcp` installed in `.venv`.
- Works in Horizon Inspector but not in Claude:
  - Usually an auth/config mismatch between browser session and proxy/client config.

## 6) Deployment workflow summary

1. Build tools in `main.py`
2. Deploy with Horizon
3. Get remote server link
4. Connect in Claude Desktop:
   - Direct remote URL when available
   - Otherwise local proxy -> Claude Desktop command
