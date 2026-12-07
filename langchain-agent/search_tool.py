"""langchain-searlo as a LangChain tool, with no LLM key needed.

1. Call the tool directly.
2. Call it the way an agent runtime does: with a tool call (id, name, args),
   which returns a ToolMessage whose content is what the model sees and whose
   artifact is the full API response.
"""
import json

from langchain_searlo import SearloSearchResults

tool = SearloSearchResults(k=3)  # web search, 3 results; reads SEARLO_API_KEY
print("tool:", tool.name, "|", tool.description[:60], "...")

# 1. Direct call
results = json.loads(tool.invoke({"query": "what is the model context protocol"}))
for r in results:
    print("-", r["title"], r["link"])

# 2. Tool-call style, as an agent runtime would invoke it
msg = tool.invoke({
    "args": {"query": "langchain tool calling"},
    "id": "call_1",
    "name": tool.name,
    "type": "tool_call",
})
print("ToolMessage for the model:", type(msg).__name__, f"({len(msg.content)} chars)")
print("artifact keys include 'organic':", "organic" in msg.artifact)
