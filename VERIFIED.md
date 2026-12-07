# Verified runs

Every example was run against the live API on 2026-12-07 before it was committed. No key and no full responses are recorded here.

| Example | Command | UTC time | Exit code | Result |
|---|---|---|---|---|
| web-search-quickstart | `PYTHON=python bash search.sh` | 02:36:57Z | 0 | 5 results printed |
| web-search-quickstart | `python search.py` | 02:36:58Z | 0 | 5 results printed, credits charged 1 |
| web-search-quickstart | `node search.mjs` | 02:36:59Z | 0 | 5 results printed, credits charged 1 |
| custom-search-migration/python | `.venv/Scripts/python check.py` (google-api-python-client 2.203.0) | 02:37:58Z | 0 | paging, siteSearch and linkSite 400 checks passed |
| custom-search-migration/node | `node check.mjs` (googleapis 170.1.0) | 02:38:14Z | 0 | paging, siteSearch and linkSite 400 checks passed |
| langchain-agent | `.venv/Scripts/python search_tool.py` (langchain-searlo 0.1.0, no LLM key) | 02:39:11Z | 0 | tool invoked directly and via tool call; 3 results, ToolMessage with artifact |
| maps-leads-to-csv | `python maps_leads.py` | 02:39:38Z | 0 | 5 places, 4 with website, 3 with email, leads.csv written; 9 credits |
| mcp-config | `python list_tools.py` (MCP tools/list) | 02:40:38Z | 0 | endpoint listed 17 tools; balance unchanged (0 credits) |
| langgraph-agent | `.venv/Scripts/python graph.py` (langchain-searlo 0.1.0, langgraph 1.2.25, no LLM key) | 03:34:19Z | 0 | ToolNode ran a hand-made tool call; 3 results, credits charged 1 |
| vercel-ai-sdk-tool | `node run.mjs` (ai 7.1.1, zod 4.6.7, no LLM key) | 03:35:18Z | 0 | tool execute() returned 3 results; 1 credit |
| n8n-workflow | `curl -G .../search/web --data-urlencode "q=n8n workflow automation" -d limit=5` | 03:35:56Z | 0 | HTTP 200; the request the workflow describes works; not executed inside n8n |
| n8n-workflow | `python check.py` (requests 2.34.2) | 03:35:47Z | 0 | workflow JSON parses, no inline key, same request returned 5 items; 1 credit |
| python-rag | `python rag.py` (requests 2.34.2, no LLM) | 03:37:11Z | 0 | 3 pages read, 19 chunks ranked, top 3 printed; 4 credits |
| batch-search-to-csv | `python test_retry.py` | 03:37:30Z | 0 | offline retry check (Retry-After, backoff) passed; 0 credits |
| batch-search-to-csv | `python batch_search.py` (requests 2.34.2) | 03:37:41Z | 0 | 3 keywords, 15 rows written to results.csv; 3 credits; no 429/503 occurred |
| openai-agents-tool | `.venv/Scripts/python tool.py` (openai-agents 0.26.2, no OpenAI key) | 05:09:15Z | 0 | strict schema printed; on_invoke_tool returned 3 results |
| llamaindex-tool | `.venv/Scripts/python tool.py` (llama-index-core 0.14.26, no LLM key; SQLAlchemy 2.1.10 reinstalled as pure Python, see its README) | 05:11:10Z | 0 | schema printed; FunctionTool.call returned 3 results |

Notes:
- Credits used by the langgraph-agent, vercel-ai-sdk-tool, n8n-workflow, python-rag and batch-search-to-csv runs, including development reruns: 21, measured from GET /credits/balance before and after.
- n8n-workflow was not executed inside n8n; only the JSON and the request it describes were checked.
- The LLM wiring shown in langgraph-agent, vercel-ai-sdk-tool and python-rag is optional code that was not run (no LLM key).
- Credits used across all runs on 2026-12-07 (including reruns during development): 38, measured from the account balance.
- The MCP endpoint lists 17 tools; the Markdown API docs (full.md) say 16. The README for mcp-config states the observed 17.
- The langchain-agent example does not wire into an LLM agent: no LLM key was available, so that part was not run and is not included.
- Config files in mcp-config were checked as valid JSON against the documented snippets, not loaded into each client.
- openai-agents-tool and llamaindex-tool: 2 credits together (balance 411,678 before, 411,677 available + 1 reserved after). The first llamaindex-tool attempts stopped at import (Windows Application Control blocked SQLAlchemy's compiled module) and made no API call. Their agent/LLM wiring was not run.
