# Apify Facebook Ads Scraper alternative: switch and save 97%

Change the Actor ID from `apify/facebook-ads-scraper` to `deepmine/meta-ad-library` and keep your input. 100,000 ads drop from $340 to **$10** on the Apify Business plan, and from $500 to **$13** on Starter. Prices are Apify Store list prices from December 24, 2026.

[Cost](#cost-per-100000-rows) | [Code](#change-one-line) | [n8n](#n8n) | [Make](#make) | [MCP](#mcp-for-claude-cursor-and-other-ai-tools) | [Output](#what-comes-back) | [Differences](#what-stays-and-what-changes)

## Cost per 100,000 rows

| Apify plan | `apify/facebook-ads-scraper` | `deepmine/meta-ad-library` | You save |
|---|---:|---:|---:|
| Starter | $500 | **$13** | $487 (97%) |
| Scale | $420 | **$11** | $409 (97%) |
| Business | $340 | **$10** | $330 (97%) |

At 1,000,000 ads a month on Business, that is $3,400 against **$100**. You pay per delivered row. There is no start fee, and Apify platform usage is not billed on top.

## Change one line

Your Apify account and token stay the same. The input below works on both Actors. The spend cap stops our run at $0.10.

**Python** (`pip install "apify-client>=2.5"`)

```python
import os
from decimal import Decimal

from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
# ACTOR = "apify/facebook-ads-scraper"  # before
ACTOR = "deepmine/meta-ad-library"

run_input = {
    "startUrls": [
        {
            "url": "https://www.facebook.com/ads/library/?active_status=active&ad_type=all&country=US&media_type=all&q=protein%20powder&search_type=keyword_unordered"
        }
    ],
    "resultsLimit": 50,
    "isDetailsPerAd": False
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
// const ACTOR = 'apify/facebook-ads-scraper'; // before
const ACTOR = 'deepmine/meta-ad-library';

const input = {
  "startUrls": [
    {
      "url": "https://www.facebook.com/ads/library/?active_status=active&ad_type=all&country=US&media_type=all&q=protein%20powder&search_type=keyword_unordered"
    }
  ],
  "resultsLimit": 50,
  "isDetailsPerAd": false
};
const run = await client.actor(ACTOR).call(input, { maxTotalChargeUsd: 0.1 });
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items);
```

**curl** (waits up to 5 minutes, then prints the rows)

```bash
curl -sS -X POST "https://api.apify.com/v2/acts/deepmine~meta-ad-library/run-sync-get-dataset-items?maxTotalChargeUsd=0.10" \
  -H "Authorization: Bearer $APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"startUrls": [{"url": "https://www.facebook.com/ads/library/?active_status=active&ad_type=all&country=US&media_type=all&q=protein%20powder&search_type=keyword_unordered"}], "resultsLimit": 50, "isDetailsPerAd": false}'
```

For longer runs, start the Actor without waiting and read the dataset when it finishes. The permanent ID `wzZZyjZ3cBiGxpCix` works anywhere the name does.

## n8n

Already using an HTTP Request node? Replace the Actor name in its URL. Starting fresh? Copy this node, click the n8n canvas and paste. Then pick a **Bearer Auth** credential that holds your Apify token.

```json
{
  "nodes": [
    {
      "parameters": {
        "method": "POST",
        "url": "https://api.apify.com/v2/acts/deepmine~meta-ad-library/run-sync-get-dataset-items?timeout=240&maxTotalChargeUsd=0.10",
        "authentication": "genericCredentialType",
        "genericAuthType": "httpBearerAuth",
        "sendBody": true,
        "specifyBody": "json",
        "jsonBody": "{\"startUrls\": [{\"url\": \"https://www.facebook.com/ads/library/?active_status=active&ad_type=all&country=US&media_type=all&q=protein%20powder&search_type=keyword_unordered\"}], \"resultsLimit\": 50, \"isDetailsPerAd\": false}",
        "options": {
          "timeout": 300000
        }
      },
      "name": "Get ads",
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
| URL | `https://api.apify.com/v2/acts/deepmine~meta-ad-library/run-sync-get-dataset-items?timeout=280&maxTotalChargeUsd=0.10` |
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
      "url": "https://mcp.apify.com/?tools=deepmine/meta-ad-library,deepmine/facebook-posts-scraper,deepmine/facebook-comments-scraper"
    }
  }
}
```

Or run the Preternix server on your own machine. Its `meta_ads_search` tool covers this job, and it caps each call at $1 by default:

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

A real row from our December 2026 tests. One ad, trimmed to 12 fields.

```json
{
  "pageName": "Instacart",
  "headline": "Order Just Ingredients on Instacart",
  "ctaText": "Shop now",
  "format": "Dynamic creative",
  "platforms": [
    "Facebook",
    "Instagram",
    "WhatsApp",
    "Threads"
  ],
  "startedAt": "2026-10-13",
  "daysActive": 67,
  "isActive": true,
  "landingUrl": "https://www.instacart.com/store/brands/just-ingredients/built-on-trust",
  "landingDomain": "instacart.com",
  "adLibraryUrl": "https://www.facebook.com/ads/library/?id=3017969841876287",
  "adArchiveId": "3017969841876287"
}
```

## What stays and what changes

**Your input stays.** `startUrls`, `resultsLimit`, `isDetailsPerAd`, `activeStatus`, `sorting`, `onlyAdsNewerThan` and `onlyAdsOlderThan` are read as they are.

- **Ad details cost nothing extra.** Set `isDetailsPerAd` to `true` for EU reach, targeting and payer data where Meta shows it.
- **Only new ads on a schedule.** Turn on `onlyNewAds` and later runs return and charge only ads you have not received yet.
- **Product prices from the advertiser's store are not read.** `enrichWithEcommerceData` returns the store platform and currency instead.

## Speed

- 4 "protein powder" ads: 3.3 s against 45.7 s for 4 rows, 13.7x faster, on an earlier release of ours.
- 4 "protein powder" ads, both repeated: 4.2 s against 39.5 s for 4 rows, 9.4x faster, on an earlier release of ours.
- Same 4 ads, our run repeated a day later, run 1: 4.5 s against 39.5 s for 4 rows, 8.8x faster, on an earlier release of ours.
- Same 4 ads, our run repeated, run 2: 2.8 s against 39.5 s for 4 rows, 13.8x faster, on an earlier release of ours.
- Same 4 ads, our run repeated, run 3: 5.5 s against 39.5 s for 4 rows, 7.2x faster, on an earlier release of ours.

These are small single runs, so treat a gap under 2x as a tie.

Both sides ran on Apify between December 19 and 21, 2026.
Every test we publish, including the ones we lost, is on the [comparison page](https://preternix.com/benchmarks/#speed-tests).

## Other Facebook jobs you can switch

USD per 1,000 rows, Starter / Business.

| Job | From | To | Input |
|---|---|---|---|
| Comments | `apify/facebook-comments-scraper` $2.00 / $1.40 | [`deepmine/facebook-comments-scraper`](https://apify.com/deepmine/facebook-comments-scraper) **$0.15 / $0.12** | `startUrls` and `resultsLimit` keep their names |
| Posts | `apify/facebook-posts-scraper` $4.00 / $2.00 | [`deepmine/facebook-posts-scraper`](https://apify.com/deepmine/facebook-posts-scraper) **$0.45 / $0.34** | All 5 input fields keep their names |
| Pages | `apify/facebook-pages-scraper` $8.20 / $5.40 | [`deepmine/facebook-pages-scraper`](https://apify.com/deepmine/facebook-pages-scraper) **$0.89 / $0.65** | `startUrls` keeps its name |

## Coming from another Actor

USD per 1,000 rows, Starter / Business.

| From | Price | To | Price | Read as it is |
|---|---:|---|---:|---|
| `curious_coder/facebook-ads-library-scraper` | $0.75 / $0.75 | `deepmine/meta-ad-library` | **$0.13 / $0.10** | `urls`, `count`, `limitPerSource`, `scrapeAdDetails`, `scrapePageAds.activeStatus`, `scrapePageAds.countryCode`, `scrapePageAds.period`, `scrapePageAds.sortBy` |
| `apify/facebook-posts-scraper` | $4.00 / $2.00 | `deepmine/facebook-scraper` | **$0.99 / $0.69** | All 5 form fields: `startUrls`, `resultsLimit`, `captionText`, `onlyPostsNewerThan`, `onlyPostsOlderThan` |

For posts, start with `deepmine/facebook-posts-scraper`: it takes the same input fields at a lower price per post. Comments are a separate charge on both, $0.15 (Starter) or $0.12 (Business) per 1,000, and only when you turn them on. Date filters are free; Apify's Posts Scraper adds $1.00 / $0.60 per 1,000 posts for them.

Set `apifyCompatible` to `true` to get `topComments` and `collaborators` shaped like the rows of `apify/facebook-posts-scraper`. The free [migrator](../README.md) sets it for you.

## Switch safely

1. Take a saved input and lower the limit to 50 rows.
2. Run both Actors with a spend cap. Ours needs $0.10 at most for 50 rows.
3. Compare the columns your code reads, the number of rows and the two bills.
4. Change the Actor ID in your schedule, n8n, Make or code. Keep the old ID in a comment so you can go back.

Moving more than 100,000 rows a month? Email enterprise@preternix.com and we will run the side-by-side test on your input.

---

[All switch guides](README.md) | [Live price table](price-table.md) | [Migrator](../README.md)
