"""Native web search with requests. Prints position, title, link."""
import os
import sys

import requests

res = requests.get(
    "https://api.searlo.tech/api/v1/search/web",
    params={"q": " ".join(sys.argv[1:]) or "open source vector database", "limit": 5},
    headers={"x-api-key": os.environ["SEARLO_API_KEY"]},
    timeout=30,
)
data = res.json()
if not res.ok:
    sys.exit(f"{res.status_code} {data.get('errorCode')}: {data.get('message')}")
for r in data["organic"]:
    print(r["position"], r["title"], r["link"], sep="\t")
print("credits charged:", data["credits"])
