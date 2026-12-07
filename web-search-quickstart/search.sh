#!/usr/bin/env bash
# Native web search with curl. Prints position, title, link.
set -euo pipefail
: "${SEARLO_API_KEY:?set SEARLO_API_KEY}"

curl -sS --fail-with-body -G "https://api.searlo.tech/api/v1/search/web" \
  --data-urlencode "q=${1:-open source vector database}" \
  --data-urlencode "limit=5" \
  -H "x-api-key: $SEARLO_API_KEY" \
| "${PYTHON:-python3}" -c 'import json,sys
for r in json.load(sys.stdin)["organic"]:
    print(r["position"], r["title"], r["link"], sep="\t")'
