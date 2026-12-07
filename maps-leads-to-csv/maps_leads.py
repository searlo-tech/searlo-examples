"""Search local businesses with POST /maps/leads and write them to a CSV.

Columns: name, address, phone, website, rating, emails (found on the website).
"""
import csv
import os
import sys

import requests

query = " ".join(sys.argv[1:]) or "coffee shops in Austin, TX"
res = requests.post(
    "https://api.searlo.tech/api/v1/maps/leads",
    json={"q": query, "limit": 5, "maxPages": 2},
    headers={"x-api-key": os.environ["SEARLO_API_KEY"]},
    timeout=120,
)
data = res.json()
if not res.ok:
    sys.exit(f"{res.status_code} {data.get('errorCode')}: {data.get('message')}")

with open("leads.csv", "w", newline="", encoding="utf-8") as f:
    out = csv.writer(f)
    out.writerow(["name", "address", "phone", "website", "rating", "emails"])
    for lead in data["leads"]:
        contacts = lead.get("contacts") or {}
        out.writerow([
            lead.get("title"), lead.get("address"), lead.get("phone"),
            lead.get("website"), lead.get("rating"),
            "; ".join(contacts.get("emails", [])),
        ])

print(f"{len(data['leads'])} places, {data.get('withWebsite')} with a website, "
      f"{data.get('withEmail')} with an email -> leads.csv")
print("credits charged:", data.get("credits"))
