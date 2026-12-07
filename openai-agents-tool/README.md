# OpenAI Agents SDK tool: web search with Searlo

A [`@function_tool`](https://pypi.org/project/openai-agents/) for the OpenAI Agents SDK that calls Searlo's web search. The script prints the JSON schema the model sees, then invokes the tool exactly the way the `Runner` does (`on_invoke_tool` with JSON arguments) and prints the text the model would read. It needs no OpenAI key.

On an error (401 bad key, 402 out of credits, 429, ...) the tool returns a "Search failed (...)" line instead of raising, so the model can read what went wrong; the script then exits non-zero.

## Give it to an agent (optional, not run here)

Needs `OPENAI_API_KEY`:

```python
from agents import Agent, Runner

agent = Agent(name="Researcher", instructions="Search before you answer.", tools=[searlo_web_search])
result = Runner.run_sync(agent, "What is the OpenAI Agents SDK?")
print(result.final_output)
```

This wiring was not executed for this example.

## Prerequisites

- A Searlo API key in `SEARLO_API_KEY` (see the [root README](../README.md))
- Python 3.10+; pinned: `openai-agents==0.26.2`, `requests==2.34.2`

## Run

```bash
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python tool.py
```

## Sample output

```
tool name: searlo_web_search
parameters: {"properties": {"query": {"description": "what to search for, as a person would type it.", "title": "Query", "type": "string"}, "limit": {"default": 5, "description": "how many results to return (1-10).", "title": "Limit", "type": "integer"}}, "required": ["query", "limit"], "title": "searlo_web_search_args", "type": "object", "additionalProperties": false}
1. OpenAI Agents SDK - GitHub Pages - https://openai.github.io/openai-agents-python/
   The OpenAI Agents SDK enables you to build agentic AI apps in a lightweight, easy-to-use package with very few abstractions. ...
2. Agents SDK | OpenAI API - https://developers.openai.com/api/docs/guides/agents/sdk
   ...
3. The next evolution of the Agents SDK - OpenAI - https://openai.com/index/the-next-evolution-of-the-agents-sdk/
   ...
```

The SDK generates a strict schema by default (every property required, no extra properties), so a model always sends `limit` too. One run costs 1 credit.
