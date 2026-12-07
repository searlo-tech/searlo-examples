# Batch keyword search to CSV, with retries

`batch_search.py` reads `keywords.txt` (one keyword per line, 3 included), runs a web search for each (`GET /api/v1/search/web`, 5 results) and writes `results.csv` with the columns `position, keyword, title, link, snippet`.

Retries: a `429` or `503` is retried up to 4 attempts in total. The wait is the `Retry-After` header when present, otherwise exponential backoff (1 s, 2 s, 4 s), capped at 30 s. `401` (invalid key) and `402` (insufficient credits) stop the run at once with a message; a missing key exits before any request. A keyword that still fails after the retries is skipped and the run continues.

`test_retry.py` checks the retry logic offline with a fake session (no network, no credits). The live run below exercised the success path only: no `429` or `503` occurred, so the retry path was verified by the offline test, not against the live API.

## Prerequisites

- A Searlo API key in `SEARLO_API_KEY` (see the [root README](../README.md))
- Python 3.10+; pinned: `requests==2.34.2`

## Run

```bash
pip install -r requirements.txt
python test_retry.py     # offline, 0 credits
python batch_search.py   # live, 3 credits
```

`*.csv` is git-ignored here.

## Sample output

```
best open source vector database: 5 results
how to rotate api keys safely: 5 results
node.js test runner: 5 results
15 rows -> results.csv; credits used: 3 (1 per search)
```

`results.csv` begins:

```
position,keyword,title,link,snippet
1,best open source vector database,Comparison of 5 Open Source Vector Databases - Medium,https://medium.com/...
```

## Cost

1 credit per keyword: 3 credits for the included list.
