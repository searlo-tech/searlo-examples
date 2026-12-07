# LangGraph graph with a Searlo tool node

A small [LangGraph](https://pypi.org/project/langgraph/) graph (`START -> model -> tools -> END`) whose `tools` node is a `ToolNode` holding the [`langchain-searlo`](https://pypi.org/project/langchain-searlo/) search tool. It needs no LLM key: the `model` node is a stand-in that returns a hand-made `AIMessage` with one tool call, which is exactly what a chat model would emit. `ToolNode` runs the call against the live Searlo API and returns a `ToolMessage` (`content` is what a model would read, `artifact` is the full API response).

Errors: a missing key exits with a message; a failed call (401, 402 insufficient credits, 429, ...) comes back as a `ToolMessage` with `status == "error"` (the `handle_tool_errors=True` setting) and the script exits non-zero with the message. With a deliberately invalid key the run prints `Searlo API error 401: Invalid or missing Searlo API key.`

## Plug in a chat model (optional, not run here)

Needs a provider key and its integration package. Replace the stand-in with a prebuilt agent:

```python
from langgraph.prebuilt import create_react_agent
agent = create_react_agent("anthropic:claude-sonnet-4-5", [search])  # or any tool-calling chat model
agent.invoke({"messages": [("user", "What is LangGraph?")]})
```

This wiring was not executed for this example.

## Prerequisites

- A Searlo API key in `SEARLO_API_KEY` (see the [root README](../README.md))
- Python 3.10+; pinned: `langchain-searlo==0.1.0`, `langgraph==1.2.25` (pulls `langchain-core` 1.9.2)

## Run

```bash
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python graph.py
```

## Sample output

```
last message: ToolMessage | status: success
- 1. LangGraph: Agent Orchestration Framework for Reliable AI Agents https://www.langchain.com/langgraph
- 2. What is LangGraph? - IBM https://www.ibm.com/think/topics/langgraph
- 3. What is LangGraph - GeeksforGeeks https://www.geeksforgeeks.org/machine-learning/what-is-langgraph/
credits charged: 1
```

## Cost

1 credit per run (one web search).
