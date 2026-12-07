# n8n workflow: Searlo web search

`searlo-web-search.workflow.json` is an importable [n8n](https://n8n.io) workflow with three nodes:

1. **Manual Trigger**
2. **Searlo web search**, an HTTP Request node: `GET https://api.searlo.tech/api/v1/search/web` with query parameters `q` and `limit`. Authentication is **Generic Credential Type > Header Auth**, so the key lives in an n8n credential, not in the workflow file.
3. **Results to items**, a Code node that maps `organic[]` into one n8n item per result with `position`, `title`, `link` and `snippet`.

**This workflow was not executed inside n8n** (n8n was not available where the example was prepared). What was checked instead: the JSON parses, it contains no inline key, its connections point at existing nodes, and the exact request it describes (URL, query parameters, `x-api-key` header) was sent once with curl and once from `check.py`, which also applies the same mapping to the response. Import it, point the credential at your key, and report anything that differs.

## Prerequisites

- A Searlo API key (see the [root README](../README.md))
- For the import: an n8n instance (any recent version with HTTP Request node v4.2 and Code node v2)
- For the check: Python 3.10+ and `requests==2.34.2`

## Use in n8n

1. In n8n, create a credential of type **Header Auth**: name `x-api-key`, value your Searlo key. Call it `Searlo API key`.
2. Workflows > Import from File > `searlo-web-search.workflow.json`.
3. Open the **Searlo web search** node, select your credential (the file carries a placeholder id), change `q` if you like, then Execute workflow.

## Check without n8n

```bash
export SEARLO_API_KEY=sk_your_api_key
curl -s -G "https://api.searlo.tech/api/v1/search/web" \
  --data-urlencode "q=n8n workflow automation" -d limit=5 \
  -H "x-api-key: $SEARLO_API_KEY"

pip install -r requirements.txt
python check.py
```

`check.py` exits non-zero with a message on a missing key, `401`, `402` (insufficient credits) or `429` (it prints `Retry-After`).

## Sample output (`check.py`)

```
workflow JSON ok: ['Manual Trigger', 'Searlo web search', 'Results to items']
- 1. n8n: AI Workflow Automation Platform https://n8n.io/
- 2. Discover 14133 Automation Workflows from the n8n's Community https://n8n.io/workflows/
- 3. Workflows App Automation Features from n8n.io https://n8n.io/features/
5 items; credits charged: 1
```

## Cost

1 credit per execution of the workflow (one web search). Running both check commands costs 2.
