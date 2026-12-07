"""Search each keyword in keywords.txt and write position, keyword, title, link, snippet to results.csv.

Retries 429 and 503 (honouring Retry-After, else exponential backoff). 401 and 402 stop the run.
"""
import csv
import os
import sys
import time

import requests

URL = "https://api.searlo.tech/api/v1/search/web"
MAX_TRIES = 4


def search(keyword, key, session=requests, sleep=time.sleep):
    for attempt in range(MAX_TRIES):
        res = session.get(URL, params={"q": keyword, "limit": 5}, headers={"x-api-key": key}, timeout=30)
        if res.status_code in (429, 503) and attempt < MAX_TRIES - 1:
            wait = float(res.headers.get("Retry-After") or 2 ** attempt)
            print(f"  {res.status_code} for {keyword!r}, waiting {wait:g}s")
            sleep(min(wait, 30))
            continue
        if res.status_code == 401:
            sys.exit("401: invalid or missing API key")
        if res.status_code == 402:
            sys.exit("402: insufficient credits, top up and rerun")
        res.raise_for_status()
        return res.json().get("organic", [])
    raise RuntimeError("unreachable")


def main():
    key = os.environ.get("SEARLO_API_KEY") or sys.exit("Set SEARLO_API_KEY first (see ../README.md)")
    keywords = [k.strip() for k in open("keywords.txt", encoding="utf-8") if k.strip()]
    rows = 0
    with open("results.csv", "w", newline="", encoding="utf-8") as f:
        out = csv.writer(f)
        out.writerow(["position", "keyword", "title", "link", "snippet"])
        for kw in keywords:
            try:
                results = search(kw, key)
            except requests.RequestException as exc:
                print(f"  giving up on {kw!r}: {exc}")
                continue
            for r in results:
                out.writerow([r.get("position"), kw, r.get("title"), r.get("link"), r.get("snippet")])
            rows += len(results)
            print(f"{kw}: {len(results)} results")
    print(f"{rows} rows -> results.csv; credits used: {len(keywords)} (1 per search)")


if __name__ == "__main__":
    main()
