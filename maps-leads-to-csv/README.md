# Maps leads to CSV

Calls `POST /api/v1/maps/leads` for one query ("coffee shops in Austin, TX", 5 places) and writes `leads.csv` with these columns: name, address, phone, website, rating, emails. Searlo returns the places from a map search and, for places with a website, the e-mail addresses that website itself publishes (`contacts.emails`).

## Responsible use

The business contact data this returns is yours to handle: you are responsible for using it lawfully, including data-protection rules such as the GDPR and anti-spam rules such as CAN-SPAM, PECR and similar laws where you or the recipients are. Searlo returns only what businesses publish on their own websites and map listings. Having an address does not mean you may send it marketing mail.

## Prerequisites

- A Searlo API key in `SEARLO_API_KEY` (see the [root README](../README.md))
- Python 3 and `requests==2.34.2`

## Run

```bash
pip install -r requirements.txt
python maps_leads.py                          # default query
python maps_leads.py "dentists in Denver, CO" # your own query
```

## Sample output

```
5 places, 4 with a website, 3 with an email -> leads.csv
credits charged: 9
```

`leads.csv` (e-mail column left out here):

```
name,address,phone,website,rating
Epoch Coffee,"Epoch Coffee, 221 W N Loop Blvd, Austin, TX 78751",+15124543762,http://www.epochcoffee.com/,4.5
Mozart's Coffee Roasters,"Mozart's Coffee Roasters, 3825 Lake Austin Blvd, Austin, TX 78703",+15124772900,https://mozartscoffee.com/,4.5
```

Results change over time; yours will differ. `phone` is the map listing's phone and can be empty. The script ignores `contacts.phones` and social links, which the response also has.

## Cost

Each page of 20 places costs the maps price, plus 2 credits per website that is read. The run above cost **9 credits** for 5 places (consistent with the formula in the [docs](https://searlo.tech/docs/full.md#local-search); the exact split depends on the sites). A place with no website, or a website that cannot be read, costs nothing extra. The balance must cover the most a call could cost before it starts, otherwise the call returns `402`. Use `"contacts": false` in the request body for the places only.
