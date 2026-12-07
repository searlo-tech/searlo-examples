"""Google's own Python client, pointed at Searlo's Custom Search JSON API endpoint.

Only two things differ from a Google setup: api_endpoint and the key.
"""
import json
import os
import sys

from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

service = build(
    "customsearch",
    "v1",
    developerKey=os.environ["SEARLO_API_KEY"],             # was your Google API key
    client_options={"api_endpoint": "https://api.searlo.tech"},  # was googleapis.com
)
cse = service.cse()
CX = "unused"  # accepted, no effect: Searlo searches the whole web (use siteSearch to restrict)


def links(**kw):
    res = cse.list(cx=CX, **kw).execute()
    return [item["link"] for item in res.get("items", [])]


# 1. Paging: start=1 and start=4 with num=3 are consecutive, non-overlapping pages.
p1 = links(q="python asyncio tutorial", num=3, start=1)
p2 = links(q="python asyncio tutorial", num=3, start=4)
assert len(p1) == 3 and len(p2) == 3, (p1, p2)
assert not set(p1) & set(p2), "pages overlap"
print("paging ok: page 1 and page 2 share no links")

# 2. siteSearch restricts results to one site.
site = links(q="asyncio", num=5, siteSearch="docs.python.org")
assert site and all("docs.python.org" in u for u in site), site
print(f"siteSearch ok: {len(site)} results, all on docs.python.org")

# 3. An unsupported parameter returns 400 in Google's error format.
try:
    cse.list(cx=CX, q="asyncio", linkSite="example.com").execute()
    sys.exit("expected a 400 for linkSite")
except HttpError as e:
    err = json.loads(e.content)["error"]
    assert e.resp.status == 400 and err["status"] == "INVALID_ARGUMENT", err
    print(f"linkSite -> {err['code']} {err['status']}: {err['errors'][0]['reason']}")
