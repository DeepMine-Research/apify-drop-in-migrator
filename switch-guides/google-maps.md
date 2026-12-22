# Compass Google Maps Scraper alternative: switch and save 96%

Change the Actor ID from `compass/crawler-google-places` to `deepmine/google-maps-scraper` and keep your input. 100,000 places drop from $150 to **$5** on the Apify Business plan, and from $300 to **$7** on Starter. Prices are Apify Store list prices from December 21, 2026.

[Cost](#cost-per-100000-rows) | [Code](#change-one-line) | [n8n](#n8n) | [Make](#make) | [MCP](#mcp-for-claude-cursor-and-other-ai-tools) | [Output](#what-comes-back) | [Differences](#what-stays-and-what-changes)

## Cost per 100,000 rows

| Apify plan | `compass/crawler-google-places` | `deepmine/google-maps-scraper` | You save |
|---|---:|---:|---:|
| Starter | $300 | **$7** | $293 (97%) |
| Scale | $200 | **$6** | $194 (97%) |
| Business | $150 | **$5** | $145 (96%) |

At 1,000,000 places a month on Business, that is $1,500 against **$50**. You pay per delivered row. There is no start fee, and Apify platform usage is not billed on top.

## Change one line

Your Apify account and token stay the same. The input below works on both Actors. The spend cap stops our run at $0.10.

**Python** (`pip install "apify-client>=2.5"`)

```python
import os
from decimal import Decimal

from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
# ACTOR = "compass/crawler-google-places"  # before
ACTOR = "deepmine/google-maps-scraper"

run_input = {
    "searchStringsArray": [
        "dentist"
    ],
    "locationQuery": "Austin, TX",
    "maxCrawledPlacesPerSearch": 50,
    "language": "en",
    "skipClosedPlaces": True,
    "scrapeContacts": True
}
run = client.actor(ACTOR).call(run_input=run_input, max_total_charge_usd=Decimal("0.10"))
if not isinstance(run, dict):  # apify-client 3 returns an object
    run = {"defaultDatasetId": run.default_dataset_id}
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
```

**JavaScript** (`npm install apify-client`, save as `switch.mjs`)

```javascript
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });
// const ACTOR = 'compass/crawler-google-places'; // before
const ACTOR = 'deepmine/google-maps-scraper';

const input = {
  "searchStringsArray": [
    "dentist"
  ],
  "locationQuery": "Austin, TX",
  "maxCrawledPlacesPerSearch": 50,
  "language": "en",
  "skipClosedPlaces": true,
  "scrapeContacts": true
};
const run = await client.actor(ACTOR).call(input, { maxTotalChargeUsd: 0.1 });
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items);
```

**curl** (waits up to 5 minutes, then prints the rows)

```bash
curl -sS -X POST "https://api.apify.com/v2/acts/deepmine~google-maps-scraper/run-sync-get-dataset-items?maxTotalChargeUsd=0.10" \
  -H "Authorization: Bearer $APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"searchStringsArray": ["dentist"], "locationQuery": "Austin, TX", "maxCrawledPlacesPerSearch": 50, "language": "en", "skipClosedPlaces": true, "scrapeContacts": true}'
```

For longer runs, start the Actor without waiting and read the dataset when it finishes. The permanent ID `tCSAxbHnQ5BBxJOFK` works anywhere the name does.

## n8n

Already using an HTTP Request node? Replace the Actor name in its URL. Starting fresh? Copy this node, click the n8n canvas and paste. Then pick a **Bearer Auth** credential that holds your Apify token.

```json
{
  "nodes": [
    {
      "parameters": {
        "method": "POST",
        "url": "https://api.apify.com/v2/acts/deepmine~google-maps-scraper/run-sync-get-dataset-items?timeout=240&maxTotalChargeUsd=0.10",
        "authentication": "genericCredentialType",
        "genericAuthType": "httpBearerAuth",
        "sendBody": true,
        "specifyBody": "json",
        "jsonBody": "{\"searchStringsArray\": [\"dentist\"], \"locationQuery\": \"Austin, TX\", \"maxCrawledPlacesPerSearch\": 50, \"language\": \"en\", \"skipClosedPlaces\": true, \"scrapeContacts\": true}",
        "options": {
          "timeout": 300000
        }
      },
      "name": "Get places",
      "type": "n8n-nodes-base.httpRequest",
      "typeVersion": 4.2,
      "position": [
        0,
        0
      ]
    }
  ],
  "connections": {}
}
```

Each row arrives as its own n8n item. For full workflows with Google Sheets and Slack, see the [n8n templates](https://github.com/Preternix/apify-n8n-templates).

## Make

Use the **HTTP: Make a request** module:

| Field | Value |
|---|---|
| URL | `https://api.apify.com/v2/acts/deepmine~google-maps-scraper/run-sync-get-dataset-items?timeout=280&maxTotalChargeUsd=0.10` |
| Method | POST |
| Headers | `Authorization` with the value `Bearer YOUR_APIFY_TOKEN` |
| Body type and content type | Raw, JSON (application/json) |
| Request content | The JSON input from the curl example |
| Parse response | Yes |
| Timeout | 300 |

Add an **Iterator** on `Data` to handle one row at a time.

## MCP for Claude, Cursor and other AI tools

Apify hosts an MCP server that offers any Actor as a tool. Add this to your client's MCP settings and sign in to Apify when it asks:

```json
{
  "mcpServers": {
    "apify": {
      "type": "http",
      "url": "https://mcp.apify.com/?tools=deepmine/google-maps-scraper,deepmine/google-maps-reviews-scraper"
    }
  }
}
```

Or run the Preternix server on your own machine. Its `google_maps_search` tool covers this job, and it caps each call at $1 by default:

```json
{
  "mcpServers": {
    "preternix": {
      "command": "npx",
      "args": [
        "-y",
        "@preternix/apify-mcp@1.0.1"
      ],
      "env": {
        "APIFY_TOKEN": "YOUR_APIFY_TOKEN"
      }
    }
  }
}
```

## What comes back

A real row from our December 2026 tests. One place, trimmed to 11 of about 77 filled fields. The email is masked here only.

```json
{
  "title": "ATX Family Dental",
  "categoryName": "Dentist",
  "address": "1700 S 1st St, Austin, TX 78704",
  "phone": "(512) 717-3147",
  "website": "https://www.atxfamilydental.com/",
  "totalScore": 4.9,
  "reviewsCount": 944,
  "placeId": "ChIJb5gBC-u0RIYRHkntaUcdJGs",
  "primaryEmail": "i***@atxfamilydental.com",
  "emailMxValid": true,
  "instagramUrl": "https://www.instagram.com/atxfamilydental"
}
```

## What stays and what changes

**Your input stays.** Search terms, location, place limit, language, filters, `startUrls`, `placeIds`, review and photo settings all use the same names.

- **Contacts are included.** Compass adds $2.00 (Starter) or $1.05 (Business) per 1,000 places for company contacts. Here they are part of the place price and on by default. Reading websites takes time, and we have not timed that against Compass. Set `scrapeContacts` to `false` for a faster run.
- **Named employee leads are not offered.** If your input sets `maximumLeadsEnrichmentRecords`, you get the company's website contacts instead of named people.
- **No AI competitor analysis.** Leave out `enableCompetitorAnalysis`.
- **Not every business publishes an email.** Compare 50 places from your own market before you move a lead list.

## Speed

- 7 dentists in Houston, contacts off: 2.9 s against 16.5 s for 7 rows, 5.7x faster, on an earlier release of ours.
- Same 7 dentists, our run repeated a day later: 2.3 s against 16.5 s for 7 rows, 7.0x faster, on the release that is live today.

These are small single runs, so treat a gap under 2x as a tie.

Both sides ran on Apify between December 19 and 21, 2026.
Every test we publish, including the ones we lost, is on the [comparison page](https://preternix.com/benchmarks/#speed-tests).

## Other Google Maps jobs you can switch

USD per 1,000 rows, Starter / Business.

| Job | From | To | Input |
|---|---|---|---|
| Reviews | `compass/Google-Maps-Reviews-Scraper` $0.45 / $0.30 | [`deepmine/google-maps-reviews-scraper`](https://apify.com/deepmine/google-maps-reviews-scraper) **$0.035 / $0.025** | All 9 input fields keep their names |

## Coming from another Actor

USD per 1,000 rows, Starter / Business.

| From | Price | To | Price | Read as it is |
|---|---:|---|---:|---|
| `kaix/google-maps-places-scraper` | $0.08 / $0.06, plus platform usage | `deepmine/google-maps-scraper` | **$0.07 / $0.05** | `query` or `searchTerms`, `location`, `maxResults`, `minRating`, `websiteFilter`, `includeContacts` |
| `lukaskrivka/google-maps-with-contact-details` | $8.00 / $4.10 with details and contacts | `deepmine/google-maps-scraper` | **$0.07 / $0.05** | `searchStringsArray`, `locationQuery`, `startUrls`, `scrapeSocialMediaProfiles`, `verifyLeadsEnrichmentEmails` |

Kai's `searchTerms` replaces `query` and shares one `maxResults` limit across the run. Its listed price is close to ours, so switch for sorted reviews and contacts in one row rather than for price alone.

## Switch safely

1. Take a saved input and lower the limit to 50 rows.
2. Run both Actors with a spend cap. Compass refuses a spend cap below $0.50, so set at least that on its side of the test.
3. Compare the columns your code reads, the number of rows and the two bills.
4. Change the Actor ID in your schedule, n8n, Make or code. Keep the old ID in a comment so you can go back.

Moving more than 100,000 rows a month? Email enterprise@preternix.com and we will run the side-by-side test on your input.

---

[All switch guides](README.md) | [Live price table](price-table.md) | [Migrator](../README.md)
