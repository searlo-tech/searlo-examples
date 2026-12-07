"""Web search -> read the top pages -> chunk -> pick the best chunks by keyword score.

No LLM needed. The last step shows where a model call would go.
"""
import os
import re
import sys
import time

import requests

API = "https://api.searlo.tech/api/v1"
QUESTION = " ".join(sys.argv[1:]) or "how does retrieval augmented generation work"
PAGES, CHUNK_CHARS, TOP_CHUNKS = 3, 700, 3
STOP = set("a an and are as at be by does do for from how in is it of on or the to what when which why with".split())

key = os.environ.get("SEARLO_API_KEY") or sys.exit("Set SEARLO_API_KEY first (see ../README.md)")
HEADERS = {"x-api-key": key}


def call(method, path, **kw):
    res = requests.request(method, f"{API}{path}", headers=HEADERS, timeout=90, **kw)
    if res.status_code == 429:
        time.sleep(min(int(res.headers.get("Retry-After", 2)), 10))
        res = requests.request(method, f"{API}{path}", headers=HEADERS, timeout=90, **kw)
    if not res.ok:
        body = res.json() if res.headers.get("content-type", "").startswith("application/json") else {}
        why = {401: "invalid API key", 402: "insufficient credits", 429: "rate limited"}.get(res.status_code, "request failed")
        raise RuntimeError(f"{path}: {res.status_code} {why} {body.get('errorCode', '')} {body.get('message', '')}".strip())
    return res.json()


def chunks(markdown):
    """Split on blank lines, then pack paragraphs into chunks of about CHUNK_CHARS."""
    markdown = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", markdown)  # keep link text, drop URLs
    out, cur = [], ""
    for para in re.split(r"\n\s*\n", markdown):
        para = para.strip()
        lines = para.splitlines()
        if len(para) < 40 or sum(l.lstrip().startswith(("-", "*", "#")) for l in lines) > len(lines) / 2:
            continue  # skip short bits, menus and heading/list-only blocks
        if cur and len(cur) + len(para) > CHUNK_CHARS:
            out.append(cur)
            cur = ""
        cur = f"{cur}\n\n{para}".strip()
    return out + ([cur] if cur else [])


def score(text, terms):
    words = re.findall(r"[a-z0-9]+", text.lower())
    return sum(words.count(t) for t in terms) / (len(words) ** 0.5 or 1)


try:
    organic = call("GET", "/search/web", params={"q": QUESTION, "limit": PAGES})["organic"][:PAGES]
    terms = [w for w in re.findall(r"[a-z0-9]+", QUESTION.lower()) if w not in STOP]
    scored, credits = [], 1
    for r in organic:
        try:
            page = call("POST", "/scrape", json={"url": r["link"], "formats": ["markdown"]})
        except RuntimeError as exc:
            if "401" in str(exc) or "402" in str(exc):
                raise
            print("skipped", r["link"], "-", exc)
            continue
        credits += page.get("credits") or 0
        scored += [(score(c, terms), r["link"], c) for c in chunks(page.get("markdown", ""))]
except RuntimeError as exc:
    sys.exit(str(exc))

best = sorted(scored, reverse=True)[:TOP_CHUNKS]
print(f"question: {QUESTION}\n{len(organic)} pages read, {len(scored)} chunks scored, credits charged: {credits}\n")
for s, link, text in best:
    print(f"[{s:.2f}] {link}\n  {' '.join(text.split())[:240]}...\n")

context = "\n\n".join(f"Source: {link}\n{text}" for _, link, text in best)
# Where an LLM call goes (needs a provider key, not run here):
#   prompt = f"Answer using only this context and cite sources.\n\n{context}\n\nQuestion: {QUESTION}"
#   answer = your_llm_client.generate(prompt)
