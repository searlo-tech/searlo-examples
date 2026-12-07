# Searlo web search as a Vercel AI SDK tool

`searloTool.mjs` defines `searloSearch`, a tool for the [Vercel AI SDK](https://www.npmjs.com/package/ai) built with `tool()` and a [zod](https://www.npmjs.com/package/zod) input schema. Its `execute()` calls Searlo's native web search (`GET /api/v1/search/web`) and returns `position`, `title`, `link` and `snippet` for each result.

`run.mjs` calls `execute()` directly, the way the SDK does after a model requests the tool. It needs no LLM key. Errors are thrown with a readable message: missing key, `401` (invalid key), `402` (insufficient credits) and `429` (rate limited, with `Retry-After`). With a deliberately invalid key the run prints `Searlo 401 (invalid or missing key): Invalid or expired API key`.

## With a model (optional, not run here)

Needs a provider key. Pass the tool to `generateText` and allow more than one step so the model can read the results:

```js
import { generateText, isStepCount } from "ai";
import { searloSearch } from "./searloTool.mjs";

const { text } = await generateText({
  model: "anthropic/claude-sonnet-4.5", // any model your provider setup supports
  tools: { searloSearch },
  stopWhen: isStepCount(5),
  prompt: "What changed in the latest Node.js release? Cite links.",
});
```

This wiring was not executed for this example; only `execute()` was run.

## Prerequisites

- A Searlo API key in `SEARLO_API_KEY` (see the [root README](../README.md))
- Node.js 20+ (run with 22); pinned: `ai` 7.1.1, `zod` 4.6.7

## Run

```bash
npm install
node run.mjs
```

## Sample output

```
- 1. Tool Calling | AI SDK https://ai-sdk.dev/docs/ai-sdk-core/tools-and-tool-calling
- 2. Tool Use | Vercel Academy https://vercel.com/academy/ai-sdk/tool-use
- 3. tool | AI SDK https://ai-sdk.dev/docs/reference/ai-sdk-core/tool
3 results
```

## Cost

1 credit per run (one web search).
