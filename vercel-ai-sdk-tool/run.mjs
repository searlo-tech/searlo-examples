// Calls the tool's execute() directly, as the SDK does after a model asks for it. No LLM needed.
import { searloSearch } from "./searloTool.mjs";

try {
  const results = await searloSearch.execute(
    { query: "vercel ai sdk tool calling", limit: 3 },
    { toolCallId: "call_1", messages: [] },
  );
  for (const r of results) console.log(`- ${r.position}. ${r.title} ${r.link}`);
  console.log(`${results.length} results`);
} catch (err) {
  console.error(err.message);
  process.exit(1);
}

// With a model (needs a provider key, not run here):
//   import { generateText, isStepCount } from "ai";
//   const { text } = await generateText({
//     model: "anthropic/claude-sonnet-4.5",   // or any provider model
//     tools: { searloSearch },
//     stopWhen: isStepCount(5),
//     prompt: "What changed in the latest Node.js release? Cite links.",
//   });
