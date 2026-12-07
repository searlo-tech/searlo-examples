# LlamaIndex tool: web search with Searlo

A LlamaIndex [`FunctionTool`](https://pypi.org/project/llama-index-core/) built from one Python function that calls Searlo's web search. The script prints the schema a model sees, then calls the tool the way an agent does and prints the results. It needs no LLM key.

On an error (401 bad key, 402 out of credits, 429, ...) the tool returns a "Search failed (...)" line instead of raising, so an agent can read what went wrong; the script then exits non-zero.

## Plug in a chat model (optional, not run here)

Needs a provider key and its LlamaIndex LLM package (for example `pip install llama-index-llms-openai`):

```python
from llama_index.core.agent.workflow import FunctionAgent
from llama_index.llms.openai import OpenAI

agent = FunctionAgent(tools=[search_tool], llm=OpenAI(model="gpt-4.1-mini"))
response = await agent.run("What is LlamaIndex?")  # inside an async function
```

This wiring was not executed for this example.

## Prerequisites

- A Searlo API key in `SEARLO_API_KEY` (see the [root README](../README.md))
- Python 3.10+; pinned: `llama-index-core==0.14.26`, `requests==2.34.2`

## Run

```bash
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python tool.py
```

Windows with Smart App Control: if the import fails with "An Application Control policy has blocked this file" (SQLAlchemy's compiled modules, pulled in by `llama-index-core`), reinstall SQLAlchemy as pure Python:

```bash
set DISABLE_SQLALCHEMY_CEXT=1
pip install --force-reinstall --no-deps --no-binary sqlalchemy sqlalchemy==2.1.10
```

## Sample output

```
tool name: searlo_web_search
parameters: {"properties": {"query": {"title": "Query", "type": "string"}, "limit": {"default": 5, "title": "Limit", "type": "integer"}}, "required": ["query"], "type": "object"}
1. LlamaIndex – Turn documents into AI-ready context - https://www.llamaindex.ai/
   LlamaIndex is an applied AI lab pioneering the frontier in price-performance for document parsing and extraction. ...
2. What is LlamaIndex ? | IBM - https://www.ibm.com/think/topics/llamaindex
   LlamaIndex provides mechanisms for supplying that external information at inference time ...
3. Can someone please explain what is LlamaIndex, its purposes, and ... - https://www.reddit.com/r/LocalLLaMA/comments/17pn7vg/...
```

One run costs 1 credit.
