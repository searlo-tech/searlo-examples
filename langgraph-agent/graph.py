"""A LangGraph graph whose tool node calls Searlo (langchain-searlo). No LLM key needed.

The "model" step is a stand-in that emits a hand-made AIMessage with a tool call.
In a real agent a chat model produces that message (see the comment at the end).
"""
import os
import sys

from langchain_core.messages import AIMessage
from langchain_searlo import SearloSearchResults
from langgraph.graph import END, START, MessagesState, StateGraph
from langgraph.prebuilt import ToolNode

if not os.environ.get("SEARLO_API_KEY"):
    sys.exit("Set SEARLO_API_KEY first (see ../README.md)")

search = SearloSearchResults(k=3)  # web search, 3 results; reads SEARLO_API_KEY


def fake_model(state: MessagesState):
    """Stand-in for a chat model: always asks for one web search."""
    call = {"name": search.name, "args": {"query": "what is langgraph"}, "id": "call_1"}
    return {"messages": [AIMessage(content="", tool_calls=[call])]}


graph = StateGraph(MessagesState)
graph.add_node("model", fake_model)
graph.add_node("tools", ToolNode([search], handle_tool_errors=True))
graph.add_edge(START, "model")
graph.add_edge("model", "tools")
graph.add_edge("tools", END)
app = graph.compile()

try:
    out = app.invoke({"messages": [("user", "search for langgraph")]})
except Exception as exc:  # network errors surface here
    sys.exit(f"graph failed: {exc}")

tool_msg = out["messages"][-1]
print("last message:", type(tool_msg).__name__, "| status:", tool_msg.status)
if tool_msg.status == "error":
    # ToolNode turns tool exceptions (401, 402, 429, ...) into an error ToolMessage
    sys.exit(f"Searlo tool error: {tool_msg.content[:300]}")
for r in (tool_msg.artifact or {}).get("organic", [])[:3]:
    print(f"- {r['position']}. {r['title']} {r['link']}")
print("credits charged:", (tool_msg.artifact or {}).get("credits"))

# With a chat model (needs a provider key, not run here):
#   from langgraph.prebuilt import create_react_agent
#   agent = create_react_agent("anthropic:claude-sonnet-4-5", [search])
#   agent.invoke({"messages": [("user", "What is LangGraph?")]})
