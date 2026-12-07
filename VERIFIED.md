# Verified runs

Every example was run against the live API on 2026-12-07 before it was committed. No key and no full responses are recorded here.

| Example | Command | UTC time | Exit code | Result |
|---|---|---|---|---|
| web-search-quickstart | `PYTHON=python bash search.sh` | 02:36:57Z | 0 | 5 results printed |
| web-search-quickstart | `python search.py` | 02:36:58Z | 0 | 5 results printed, credits charged 1 |
| web-search-quickstart | `node search.mjs` | 02:36:59Z | 0 | 5 results printed, credits charged 1 |
