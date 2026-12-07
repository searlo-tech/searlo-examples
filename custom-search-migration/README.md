# Custom Search migration: Google's client libraries, Searlo's endpoint

Google's Custom Search JSON API is closed to new customers, and existing customers lose it on 1 January 2027 (per [Searlo's migration notes](https://searlo.tech/google-custom-search-api-migration)). Searlo's `https://api.searlo.tech/customsearch/v1` accepts the same request parameters and answers in the same JSON shape, so Google's own client libraries keep working after a host and key change. These two examples use the unmodified Google libraries.

Each script runs three checks:

1. **Paging.** `start=1` and `start=4` with `num=3` return two pages of 3 with no overlapping links.
2. **`siteSearch`** restricts results to one site (`docs.python.org`).
3. **Unsupported parameter.** `linkSite` returns `400 INVALID_ARGUMENT` in Google's error envelope, which the library raises as its usual error.

`cx` is accepted but has no effect: Searlo searches the whole web, so use `siteSearch` (or `site:` in `q`) to restrict results. See "What differs from Google" in the [docs](https://searlo.tech/docs/full.md).

## Prerequisites

- A Searlo API key in `SEARLO_API_KEY` (see the [root README](../README.md))
- Python example: Python 3.9+ and `google-api-python-client==2.203.0`
- Node example: Node 18+ and `googleapis@170.1.0` (ES module)

## Run

Python:

```bash
cd python
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python check.py
```

Node:

```bash
cd node
npm install
node check.mjs
```

The only changes from a Google setup:

| | Python | Node |
|---|---|---|
| Host | `client_options={"api_endpoint": "https://api.searlo.tech"}` | `rootUrl: "https://api.searlo.tech/"` |
| Key | `developerKey=SEARLO_API_KEY` | `auth: SEARLO_API_KEY` |

## Sample output (both scripts print the same)

```
paging ok: page 1 and page 2 share no links
siteSearch ok: 5 results, all on docs.python.org
linkSite -> 400 INVALID_ARGUMENT: unsupportedParameter
```

## Cost

3 credits per script run (one per successful search call; a call that returns an error is not charged), so 3 for Python and 3 for Node.
