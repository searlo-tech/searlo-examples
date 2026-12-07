# LangChain tool with langchain-searlo

Uses the [`langchain-searlo`](https://pypi.org/project/langchain-searlo/) package, whose `SearloSearchResults` is a standard LangChain tool (`BaseTool`) for live Searlo search. `search_tool.py` shows it two ways, and needs no LLM key:

1. called directly with `tool.invoke({"query": ...})`, which returns the results as JSON text;
2. called with a tool call (`id`, `name`, `args`), exactly as an agent runtime invokes tools. It returns a `ToolMessage`: `content` is the compact JSON the model reads, `artifact` is the full API response.

Because it is a normal LangChain tool, you can pass it in the `tools` list of any tool-calling agent. That wiring needs an LLM provider key and is not part of this example, so it was not run here. The package also supports `search_type="news"`, `"images"`, `"maps"` and `"shopping"` (see its docstrings).

## Prerequisites

- A Searlo API key in `SEARLO_API_KEY` (see the [root README](../README.md))
- Python 3.10+ and `langchain-searlo==0.1.0` (installs `langchain-core` 1.9.2)

## Run

```bash
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python search_tool.py
```

## Sample output

```
tool: searlo_search | Live web search results from Searlo as JSON: title, link and ...
- What is the Model Context Protocol (MCP)? https://modelcontextprotocol.io/docs/2026-07-28/getting-started/intro
- Introducing the Model Context Protocol - Anthropic https://www.anthropic.com/news/model-context-protocol
ToolMessage for the model: ToolMessage (924 chars)
artifact keys include 'organic': True
```

## Cost

2 credits per run (two web searches, 1 credit each).
