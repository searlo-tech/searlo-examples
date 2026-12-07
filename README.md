# Searlo examples

[Searlo](https://searlo.tech) is a search data API for developers and AI agents: web, image, news, maps and scholarly search, page reading and more, behind one API key with pay-as-you-go credits. Searlo is an independent service. It is not a Google product and is not affiliated with Google.

Every example in this repository was run against the live API before it was committed (see [VERIFIED.md](VERIFIED.md)).

| Example | What it shows | Credits per run |
|---|---|---|
| [web-search-quickstart](web-search-quickstart) | The native web search endpoint from curl, Python and Node | 1 |
| [custom-search-migration](custom-search-migration) | Google's own client libraries (Python, Node) pointed at Searlo's Custom Search JSON API endpoint, with paging, `siteSearch` and error checks | 3 per script |
| [langchain-agent](langchain-agent) | `langchain-searlo` as a LangChain tool, called directly and as an agent runtime calls it (no LLM key) | 2 |
| [langgraph-agent](langgraph-agent) | A LangGraph graph whose `ToolNode` calls Searlo through `langchain-searlo`, driven by a hand-made tool call (no LLM key) | 1 |
| [vercel-ai-sdk-tool](vercel-ai-sdk-tool) | A Searlo web-search `tool()` (zod schema) for the Vercel AI SDK, run through its `execute()` (no LLM key) | 1 |
| [llamaindex-tool](llamaindex-tool) | A LlamaIndex `FunctionTool` from one Python function calling Searlo web search, called the way an agent calls it (no LLM key) | 1 |
| [openai-agents-tool](openai-agents-tool) | An OpenAI Agents SDK `@function_tool` calling Searlo web search, invoked through `on_invoke_tool` as the Runner does (no OpenAI key) | 1 |
| [n8n-workflow](n8n-workflow) | An importable n8n workflow: HTTP Request node (Header Auth credential) calling web search, results mapped to items. Not executed inside n8n; the request it describes was verified | 1 per execution |
| [python-rag](python-rag) | Search, read the top 3 pages with `/scrape`, chunk and rank passages by keyword score (no LLM; shows where one goes) | 4 |
| [batch-search-to-csv](batch-search-to-csv) | A keyword list searched one by one, with `Retry-After`-aware retries on 429/503, written to CSV | 3 |
| [maps-leads-to-csv](maps-leads-to-csv) | Local businesses and the contacts their own sites publish, written to CSV | 9 |
| [mcp-config](mcp-config) | MCP client configs (Claude Desktop, Cursor, VS Code) and a `tools/list` check | 0 |

## Get an API key

Sign up at [searlo.tech](https://searlo.tech/?utm_source=github&utm_medium=referral&utm_campaign=2026-12-examples&utm_content=Y-002) (3,000 free credits, no card), then create a key in the dashboard under API Keys. Examples read it from the environment:

```bash
export SEARLO_API_KEY=sk_your_api_key
```

Never commit a key. `.env` is git-ignored here.

## Links

- API reference: https://searlo.tech/docs (Markdown: https://searlo.tech/docs/full.md)
- Machine-readable summary: https://searlo.tech/llms.txt
- MCP server: https://searlo.tech/mcp

Licensed under the MIT License.
