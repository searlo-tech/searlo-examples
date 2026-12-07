// Native web search with fetch (Node 18+). Prints position, title, link.
const q = process.argv.slice(2).join(" ") || "open source vector database";
const url = new URL("https://api.searlo.tech/api/v1/search/web");
url.search = new URLSearchParams({ q, limit: "5" });

const res = await fetch(url, { headers: { "x-api-key": process.env.SEARLO_API_KEY } });
const data = await res.json();
if (!res.ok) {
  console.error(`${res.status} ${data.errorCode}: ${data.message}`);
  process.exit(1);
}
for (const r of data.organic) console.log([r.position, r.title, r.link].join("\t"));
console.log("credits charged:", data.credits);
