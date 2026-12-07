import { tool } from "ai";
import { z } from "zod";

// A web-search tool for the Vercel AI SDK, backed by the Searlo search data API.
export const searloSearch = tool({
  description: "Search the web and return ranked results (title, link, snippet).",
  inputSchema: z.object({
    query: z.string().min(1).max(500).describe("The search query"),
    limit: z.number().int().min(1).max(10).default(5).describe("Results to return"),
  }),
  execute: async ({ query, limit }) => {
    const key = process.env.SEARLO_API_KEY;
    if (!key) throw new Error("Set SEARLO_API_KEY first (see ../README.md)");
    const url = new URL("https://api.searlo.tech/api/v1/search/web");
    url.search = new URLSearchParams({ q: query, limit: String(limit) });
    const res = await fetch(url, { headers: { "x-api-key": key, "user-agent": "searlo-examples/vercel-ai-sdk-tool" } });
    if (!res.ok) {
      const body = await res.json().catch(() => ({}));
      const hint = { 401: "invalid or missing key", 402: "insufficient credits", 429: `rate limited, retry after ${res.headers.get("retry-after")}s` }[res.status] ?? "request failed";
      throw new Error(`Searlo ${res.status} (${hint}): ${body.message ?? ""}`.trim());
    }
    const data = await res.json();
    return (data.organic ?? []).map(({ position, title, link, snippet }) => ({ position, title, link, snippet }));
  },
});
