"""An OpenAI Agents SDK function tool that searches the web with Searlo. No LLM key needed to run.

The script prints the JSON schema the model sees, then invokes the tool exactly the way
the Runner does (JSON arguments in, text out). Giving the tool to an Agent is shown at
the end (needs an OpenAI key; not run here).
"""
import asyncio
import json
import os
import sys

import requests
from agents import function_tool
from agents.tool_context import ToolContext

API_KEY = os.environ.get("SEARLO_API_KEY")
if not API_KEY:
    sys.exit("Set SEARLO_API_KEY first (see ../README.md)")


@function_tool
def searlo_web_search(query: str, limit: int = 5) -> str:
    """Search the web with Searlo and return the top results as numbered lines.

    Args:
        query: what to search for, as a person would type it.
        limit: how many results to return (1-10).
    """
    res = requests.get(
        "https://api.searlo.tech/api/v1/search/web",
        params={"q": query, "limit": max(1, min(int(limit), 10))},
        headers={"x-api-key": API_KEY},
        timeout=30,
    )
    data = res.json()
    if not res.ok:
        # The model reads this text, so say what went wrong instead of raising.
        return f"Search failed ({res.status_code} {data.get('errorCode')}): {data.get('message')}"
    lines = [
        f"{r['position']}. {r['title']} - {r['link']}\n   {r.get('snippet', '')}"
        for r in data.get("organic", [])
    ]
    return "\n".join(lines) or "No results."


async def main() -> None:
    print("tool name:", searlo_web_search.name)
    print("parameters:", json.dumps(searlo_web_search.params_json_schema))
    args = json.dumps({"query": "what is the openai agents sdk", "limit": 3})
    ctx = ToolContext(context=None, tool_name=searlo_web_search.name, tool_call_id="call_1", tool_arguments=args)
    out = await searlo_web_search.on_invoke_tool(ctx, args)
    print(out)
    if str(out).startswith("Search failed"):
        sys.exit(1)


if __name__ == "__main__":
    asyncio.run(main())

# With a model (needs OPENAI_API_KEY, not run here):
#   from agents import Agent, Runner
#   agent = Agent(name="Researcher", instructions="Search before you answer.", tools=[searlo_web_search])
#   result = Runner.run_sync(agent, "What is the OpenAI Agents SDK?")
#   print(result.final_output)
