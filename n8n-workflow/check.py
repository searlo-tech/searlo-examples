"""Validate the workflow JSON and replay the HTTP call it describes with requests.

This does NOT run n8n. It checks that the file parses, that the key is not inline,
then sends the same request (URL, query, header auth) and applies the same mapping.
"""
import json
import os
import sys

import requests

wf = json.load(open("searlo-web-search.workflow.json", encoding="utf-8"))
http = next(n for n in wf["nodes"] if n["type"] == "n8n-nodes-base.httpRequest")
p = http["parameters"]
assert p["authentication"] == "genericCredentialType" and p["genericAuthType"] == "httpHeaderAuth"
assert "sk_" not in json.dumps(wf), "key must not be inline"
names = {n["name"] for n in wf["nodes"]}
assert all(src in names and t["node"] in names for src, c in wf["connections"].items() for br in c["main"] for t in br)
print("workflow JSON ok:", [n["name"] for n in wf["nodes"]])

key = os.environ.get("SEARLO_API_KEY") or sys.exit("Set SEARLO_API_KEY first (see ../README.md)")
params = {q["name"]: q["value"] for q in p["queryParameters"]["parameters"]}
res = requests.get(p["url"], params=params, headers={"x-api-key": key}, timeout=30)  # what the Header Auth credential adds
if res.status_code == 429:
    sys.exit(f"429 rate limited, retry after {res.headers.get('Retry-After')}s")
if not res.ok:
    sys.exit(f"{res.status_code} {res.json().get('errorCode')}: {res.json().get('message')}"
             + (" (insufficient credits)" if res.status_code == 402 else ""))
items = [{k: r.get(k) for k in ("position", "title", "link", "snippet")} for r in res.json().get("organic", [])]
for it in items:
    print(f"- {it['position']}. {it['title']} {it['link']}")
print(len(items), "items; credits charged:", res.json().get("credits"))
