"""A LlamaIndex FunctionTool that searches the web with Searlo. No LLM key needed to run.

The script builds the tool, prints the schema a model would see, and calls the tool
the way an agent does. Wiring it into a FunctionAgent is shown at the end (needs a
chat-model key; not run here).
"""
import json
import os
import sys

import requests
from llama_index.core.tools import FunctionTool

API_KEY = os.environ.get("SEARLO_API_KEY")
if not API_KEY:
    sys.exit("Set SEARLO_API_KEY first (see ../README.md)")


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
        # The agent reads this text, so say what went wrong instead of raising.
        return f"Search failed ({res.status_code} {data.get('errorCode')}): {data.get('message')}"
    lines = [
        f"{r['position']}. {r['title']} - {r['link']}\n   {r.get('snippet', '')}"
        for r in data.get("organic", [])
    ]
    return "\n".join(lines) or "No results."


search_tool = FunctionTool.from_defaults(fn=searlo_web_search)

if __name__ == "__main__":
    print("tool name:", search_tool.metadata.name)
    print("parameters:", json.dumps(search_tool.metadata.get_parameters_dict()))
    out = search_tool.call(query="what is llamaindex", limit=3)
    print(out.content)
    if out.content.startswith("Search failed"):
        sys.exit(1)

# With a chat model (needs a provider key and its LlamaIndex LLM package, not run here):
#   from llama_index.core.agent.workflow import FunctionAgent
#   from llama_index.llms.openai import OpenAI          # pip install llama-index-llms-openai
#   agent = FunctionAgent(tools=[search_tool], llm=OpenAI(model="gpt-4.1-mini"))
#   response = await agent.run("What is LlamaIndex?")   # inside an async function
