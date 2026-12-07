# MCP configuration

Searlo's MCP server is at `https://api.searlo.tech/api/v1/mcp` (Streamable HTTP, stateless, API key in the `X-API-Key` header). The same key works for the REST API. The snippets below are the ones documented at [searlo.tech/mcp](https://searlo.tech/mcp); replace `sk_your_api_key` with your key.

| Client | File in this folder | Put it in |
|---|---|---|
| Claude Desktop | [claude_desktop_config.json](claude_desktop_config.json) | `claude_desktop_config.json` |
| Cursor | [cursor-mcp.json](cursor-mcp.json) | `.cursor/mcp.json` |
| VS Code | [vscode-mcp.json](vscode-mcp.json) | `.vscode/mcp.json` (note the `servers` key and `"type": "http"`) |

Restart the client after editing. Do not commit a file that contains your real key. The config files here were only checked to be valid JSON and to match the documented snippets; the endpoint itself was verified with the script below, not inside each client.

## Check the endpoint with a script

`list_tools.py` sends a `tools/list` JSON-RPC request with your key and prints the tool names. It is free (no credits).

```bash
export SEARLO_API_KEY=sk_your_api_key
pip install -r requirements.txt     # requests==2.34.2
python list_tools.py
```

Sample output (trimmed; on 2026-12-07 the endpoint listed 17 tools, including account tools):

```
17 tools:
 - check_balance
 - ...
 - web_search
 - maps_search
 - ...
 - agent_search
```

The tool list can change; `GET https://api.searlo.tech/api/v1/mcp/info` (no key needed) returns the current list with credit costs.

## Cost

0 credits for `tools/list`. Calling the search tools from your client is billed per call; see the docs.
