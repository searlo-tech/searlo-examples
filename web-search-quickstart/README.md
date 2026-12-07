# Web search quickstart

Calls the native web search endpoint (`GET /api/v1/search/web`) and prints position, title and link for each organic result. The same call in three languages.

## Prerequisites

- A Searlo API key in `SEARLO_API_KEY` (see the [root README](../README.md))
- curl and Python 3 (for the shell script's JSON parsing), Python 3 with `requests`, Node 18 or newer (uses built-in `fetch`, no install)

## Run

```bash
export SEARLO_API_KEY=sk_your_api_key

bash search.sh "open source vector database"      # curl (set PYTHON=python if your Python 3 is called python)

pip install -r requirements.txt                    # requests==2.34.2
python search.py "open source vector database"

node search.mjs "open source vector database"      # tested on Node 22
```

## Sample output

```
1	Comparison of 5 Open Source Vector Databases - Medium	https://medium.com/@michael.hannecke/comparison-of-5-open-source-vector-databases-89fcce12578f
2	Comparing the best open source vector databases (2026) - Redis	https://redis.io/blog/best-open-source-vector-databases-comparison/
3	We Tried and Tested 10 Best Vector Databases for RAG Pipelines	https://www.zenml.io/blog/vector-databases-for-rag
```

Results change over time; yours will differ.

## Cost

1 credit per request (a failed request is not charged). Each script makes one request.

Note: a result's `link` can occasionally be a `google.com/goto?url=...` wrapper with `resolved: false`; see the "Wrapped links" section of the [docs](https://searlo.tech/docs/full.md).
