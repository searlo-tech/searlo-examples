// Google's own Node client (googleapis), pointed at Searlo's Custom Search JSON API endpoint.
// Only two things differ from a Google setup: rootUrl and the key.
import assert from "node:assert/strict";
import { google } from "googleapis";

const customsearch = google.customsearch({
  version: "v1",
  rootUrl: "https://api.searlo.tech/", // was https://www.googleapis.com/
  auth: process.env.SEARLO_API_KEY,     // was your Google API key
});
const cx = "unused"; // accepted, no effect: Searlo searches the whole web (use siteSearch to restrict)

const links = async (params) => {
  const { data } = await customsearch.cse.list({ cx, ...params });
  return (data.items ?? []).map((i) => i.link);
};

// 1. Paging: start=1 and start=4 with num=3 are consecutive, non-overlapping pages.
const p1 = await links({ q: "python asyncio tutorial", num: 3, start: 1 });
const p2 = await links({ q: "python asyncio tutorial", num: 3, start: 4 });
assert.equal(p1.length, 3);
assert.equal(p2.length, 3);
assert.equal(p1.filter((u) => p2.includes(u)).length, 0, "pages overlap");
console.log("paging ok: page 1 and page 2 share no links");

// 2. siteSearch restricts results to one site.
const site = await links({ q: "asyncio", num: 5, siteSearch: "docs.python.org" });
assert.ok(site.length > 0 && site.every((u) => u.includes("docs.python.org")));
console.log(`siteSearch ok: ${site.length} results, all on docs.python.org`);

// 3. An unsupported parameter returns 400 in Google's error format.
try {
  await customsearch.cse.list({ cx, q: "asyncio", linkSite: "example.com" });
  throw new Error("expected a 400 for linkSite");
} catch (e) {
  const err = e.response?.data?.error;
  assert.ok(err, e.message);
  assert.equal(err.code, 400);
  assert.equal(err.status, "INVALID_ARGUMENT");
  console.log(`linkSite -> ${err.code} ${err.status}: ${err.errors[0].reason}`);
}
