"""Call the Searlo MCP endpoint's tools/list over Streamable HTTP and print the tool names."""
import json
import os
import sys

import requests

res = requests.post(
    "https://api.searlo.tech/api/v1/mcp",
    json={"jsonrpc": "2.0", "id": 1, "method": "tools/list", "params": {}},
    headers={
        "X-API-Key": os.environ["SEARLO_API_KEY"],
        "Accept": "application/json, text/event-stream",
    },
    timeout=30,
)
if not res.ok:
    sys.exit(f"HTTP {res.status_code}: {res.text[:200]}")

body = res.text
if res.headers.get("content-type", "").startswith("text/event-stream"):
    # Streamable HTTP may answer as a server-sent event: take the "data:" line
    body = next(l[5:] for l in body.splitlines() if l.startswith("data:"))
tools = json.loads(body)["result"]["tools"]

print(f"{len(tools)} tools:")
for t in tools:
    print(" -", t["name"])
