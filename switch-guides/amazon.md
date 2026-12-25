# Junglee Amazon Crawler alternative: switch and save 93%

Change the Actor ID from `junglee/Amazon-crawler` to `deepmine/amazon-scraper` and keep your input. 100,000 products drop from $300 to **$19** on the Apify Business plan, and from $400 to **$25** on Starter. Prices are Apify Store list prices from December 24, 2026.

[Cost](#cost-per-100000-rows) | [Code](#change-one-line) | [n8n](#n8n) | [Make](#make) | [MCP](#mcp-for-claude-cursor-and-other-ai-tools) | [Output](#what-comes-back) | [Differences](#what-stays-and-what-changes)

## Cost per 100,000 rows

| Apify plan | `junglee/Amazon-crawler` | `deepmine/amazon-scraper` | You save |
|---|---:|---:|---:|
| Starter | $400 | **$25** | $375 (93%) |
| Scale | $350 | **$22** | $328 (93%) |
| Business | $300 | **$19** | $281 (93%) |

At 1,000,000 products a month on Business, that is $3,000 against **$190**. You pay per delivered row. There is no start fee, and Apify platform usage is not billed on top.

## Change one line

Your Apify account and token stay the same. The input below works on both Actors. The spend cap stops our run at $0.10.

**Python** (`pip install "apify-client>=2.5"`)

```python
import os
from decimal import Decimal

from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
# ACTOR = "junglee/Amazon-crawler"  # before
ACTOR = "deepmine/amazon-scraper"

run_input = {
    "categoryOrProductUrls": [
        {
            "url": "https://www.amazon.com/s?k=wireless+earbuds"
        }
    ],
    "maxItemsPerStartUrl": 50,
    "scrapeProductDetails": True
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
// const ACTOR = 'junglee/Amazon-crawler'; // before
const ACTOR = 'deepmine/amazon-scraper';

const input = {
  "categoryOrProductUrls": [
    {
      "url": "https://www.amazon.com/s?k=wireless+earbuds"
    }
  ],
  "maxItemsPerStartUrl": 50,
  "scrapeProductDetails": true
};
const run = await client.actor(ACTOR).call(input, { maxTotalChargeUsd: 0.1 });
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items);
```

**curl** (waits up to 5 minutes, then prints the rows)

```bash
curl -sS -X POST "https://api.apify.com/v2/acts/deepmine~amazon-scraper/run-sync-get-dataset-items?maxTotalChargeUsd=0.10" \
  -H "Authorization: Bearer $APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"categoryOrProductUrls": [{"url": "https://www.amazon.com/s?k=wireless+earbuds"}], "maxItemsPerStartUrl": 50, "scrapeProductDetails": true}'
```

For longer runs, start the Actor without waiting and read the dataset when it finishes. The permanent ID `GsN8igy4o34xIpKM8` works anywhere the name does.

## n8n

Already using an HTTP Request node? Replace the Actor name in its URL. Starting fresh? Copy this node, click the n8n canvas and paste. Then pick a **Bearer Auth** credential that holds your Apify token.

```json
{
  "nodes": [
    {
      "parameters": {
        "method": "POST",
        "url": "https://api.apify.com/v2/acts/deepmine~amazon-scraper/run-sync-get-dataset-items?timeout=240&maxTotalChargeUsd=0.10",
        "authentication": "genericCredentialType",
        "genericAuthType": "httpBearerAuth",
        "sendBody": true,
        "specifyBody": "json",
        "jsonBody": "{\"categoryOrProductUrls\": [{\"url\": \"https://www.amazon.com/s?k=wireless+earbuds\"}], \"maxItemsPerStartUrl\": 50, \"scrapeProductDetails\": true}",
        "options": {
          "timeout": 300000
        }
      },
      "name": "Get products",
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
| URL | `https://api.apify.com/v2/acts/deepmine~amazon-scraper/run-sync-get-dataset-items?timeout=280&maxTotalChargeUsd=0.10` |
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
      "url": "https://mcp.apify.com/?tools=deepmine/amazon-scraper,deepmine/amazon-best-sellers-scraper"
    }
  }
}
```

Or run the Preternix server on your own machine. Its `amazon_products` tool covers this job, and it caps each call at $1 by default:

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

A real row from our December 2026 tests. One product in our own column names, trimmed to 14 fields. `outputFormat` decides the columns: `auto` can switch to Junglee's format for a Junglee input, and `native` or `junglee` sets it for good.

```json
{
  "title": "Wireless Earbuds, Bluetooth 5.4 Headphones HiFi Stereo/Clear Calls 50H Playtime Ear Buds ...",
  "asin": "B0HQ6189YS",
  "brand": "WHYKJTEK",
  "price": "$19.97",
  "priceValue": 19.97,
  "currency": "USD",
  "listPrice": "$199.99",
  "stars": 4.7,
  "reviewsCount": 112,
  "inStock": true,
  "bestsellerRank": 120,
  "bestsellerCategory": "Electronics",
  "soldBy": "rongshangchengkeji",
  "url": "https://www.amazon.com/dp/B0HQ6189YS"
}
```

## What stays and what changes

**Your input stays.** All 14 input fields of the Junglee Actor have the same names here.

- **A delivery ZIP costs nothing extra.** Junglee charges $50 (Starter) or $35 (Business) per 1,000 products for a delivery location. Here, set `zipCode`.
- **Seller offers and seller details are included** when you turn them on. Junglee charges for each offer and seller.
- **Full review lists are not included.** Rows carry the rating, review count and the highlights Amazon shows on the product page.
- **Expect longer runs.** In our only test against the Junglee Actor, on an earlier release, ours took about twice as long.

## Speed

- 5 "wireless earbuds" products with details: 39.4 s against 18.6 s for 5 rows, 2.1x slower, on an earlier release of ours.

These are small single runs, so treat a gap under 2x as a tie.

Both sides ran on Apify between December 19 and 21, 2026.
Every test we publish, including the ones we lost, is on the [comparison page](https://preternix.com/benchmarks/#speed-tests).

## Other Amazon jobs you can switch

USD per 1,000 rows, Starter / Business.

| Job | From | To | Input |
|---|---|---|---|
| Best sellers | `junglee/amazon-bestsellers` $5.00 / $3.20 | [`deepmine/amazon-best-sellers-scraper`](https://apify.com/deepmine/amazon-best-sellers-scraper) **$0.24 / $0.18** | All 6 input fields keep their names |

## Switch safely

1. Take a saved input and lower the limit to 50 rows.
2. Run both Actors with a spend cap. Ours needs $0.10 at most for 50 rows.
3. Compare the columns your code reads, the number of rows and the two bills.
4. Change the Actor ID in your schedule, n8n, Make or code. Keep the old ID in a comment so you can go back.

Moving more than 100,000 rows a month? Email enterprise@preternix.com and we will run the side-by-side test on your input.

---

[All switch guides](README.md) | [Live price table](price-table.md) | [Migrator](../README.md)
