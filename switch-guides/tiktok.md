# Clockworks TikTok Scraper alternative: switch and save 91%

Change the Actor ID from `clockworks/tiktok-scraper` to `deepmine/tiktok-scraper` and keep your input. 100,000 videos drop from $170 to **$15** on the Apify Business plan, and from $300 to **$17** on Starter. Prices are Apify Store list prices from December 24, 2026.

[Cost](#cost-per-100000-rows) | [Code](#change-one-line) | [n8n](#n8n) | [Make](#make) | [MCP](#mcp-for-claude-cursor-and-other-ai-tools) | [Output](#what-comes-back) | [Differences](#what-stays-and-what-changes)

## Cost per 100,000 rows

| Apify plan | `clockworks/tiktok-scraper` | `deepmine/tiktok-scraper` | You save |
|---|---:|---:|---:|
| Starter | $300 | **$17** | $283 (94%) |
| Scale | $230 | **$16** | $214 (93%) |
| Business | $170 | **$15** | $155 (91%) |

At 1,000,000 videos a month on Business, that is $1,700 against **$150**. You pay per delivered row. There is no start fee, and Apify platform usage is not billed on top.

## Change one line

Your Apify account and token stay the same. The input below works on both Actors. The spend cap stops our run at $0.10.

**Python** (`pip install "apify-client>=2.5"`)

```python
import os
from decimal import Decimal

from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
# ACTOR = "clockworks/tiktok-scraper"  # before
ACTOR = "deepmine/tiktok-scraper"

run_input = {
    "hashtags": [
        "booktok"
    ],
    "resultsPerPage": 50,
    "oldestPostDateUnified": "30 days"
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
// const ACTOR = 'clockworks/tiktok-scraper'; // before
const ACTOR = 'deepmine/tiktok-scraper';

const input = {
  "hashtags": [
    "booktok"
  ],
  "resultsPerPage": 50,
  "oldestPostDateUnified": "30 days"
};
const run = await client.actor(ACTOR).call(input, { maxTotalChargeUsd: 0.1 });
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items);
```

**curl** (waits up to 5 minutes, then prints the rows)

```bash
curl -sS -X POST "https://api.apify.com/v2/acts/deepmine~tiktok-scraper/run-sync-get-dataset-items?maxTotalChargeUsd=0.10" \
  -H "Authorization: Bearer $APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"hashtags": ["booktok"], "resultsPerPage": 50, "oldestPostDateUnified": "30 days"}'
```

For longer runs, start the Actor without waiting and read the dataset when it finishes. The permanent ID `vWLDh80tLmggRWba3` works anywhere the name does.

## n8n

Already using an HTTP Request node? Replace the Actor name in its URL. Starting fresh? Copy this node, click the n8n canvas and paste. Then pick a **Bearer Auth** credential that holds your Apify token.

```json
{
  "nodes": [
    {
      "parameters": {
        "method": "POST",
        "url": "https://api.apify.com/v2/acts/deepmine~tiktok-scraper/run-sync-get-dataset-items?timeout=240&maxTotalChargeUsd=0.10",
        "authentication": "genericCredentialType",
        "genericAuthType": "httpBearerAuth",
        "sendBody": true,
        "specifyBody": "json",
        "jsonBody": "{\"hashtags\": [\"booktok\"], \"resultsPerPage\": 50, \"oldestPostDateUnified\": \"30 days\"}",
        "options": {
          "timeout": 300000
        }
      },
      "name": "Get videos",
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
| URL | `https://api.apify.com/v2/acts/deepmine~tiktok-scraper/run-sync-get-dataset-items?timeout=280&maxTotalChargeUsd=0.10` |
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
      "url": "https://mcp.apify.com/?tools=deepmine/tiktok-scraper,deepmine/tiktok-search-api,deepmine/tiktok-comments-scraper"
    }
  }
}
```

Or run the Preternix server on your own machine. Its `tiktok_scrape` tool covers this job, and it caps each call at $1 by default:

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

A real row from our December 2026 tests. One video in our own column names, trimmed to 12 fields. With a Clockworks input like the one above, the rows also use Clockworks column names such as `playCount`, `diggCount` and `authorMeta`. Set `outputFormat` to `native` for the names shown here.

```json
{
  "url": "https://www.tiktok.com/@espn/video/7721083158543830286",
  "caption": "#cfp #cfplayoff #football #touchdown",
  "creator": "espn",
  "creatorVerified": true,
  "plays": 19200,
  "likes": 379,
  "comments": 8,
  "shares": 4,
  "saves": 10,
  "followers": 62491223,
  "durationSeconds": 20,
  "postedAt": "2026-12-19T18:26:27Z"
}
```

## What stays and what changes

**Your input stays.** `hashtags`, `profiles`, `searchQueries`, `postURLs`, `resultsPerPage`, date and like filters are read as they are.

- **Filters are free.** Clockworks adds $1.00 (Starter) or $0.60 (Business) per 1,000 videos for each date filter, popularity filter or search sort.
- **Captions, not speech-to-text.** `includeSubtitles` returns the captions TikTok already has at no extra charge. Videos without captions get no transcript.
- **`hashtags` is a plain list of tags.** Clockworks returns an object per tag, so check code that reads them.
- **AI descriptions and summaries are not offered.**

## Speed

- 2 videos each from 4 profiles: 2.8 s against 17.3 s for 8 rows, 6.2x faster, on an earlier release of ours.

These are small single runs, so treat a gap under 2x as a tie.

Both sides ran on Apify between December 19 and 21, 2026.
Every test we publish, including the ones we lost, is on the [comparison page](https://preternix.com/benchmarks/#speed-tests).

## Other TikTok jobs you can switch

USD per 1,000 rows, Starter / Business.

| Job | From | To | Input |
|---|---|---|---|
| Keyword search | `clockworks/tiktok-scraper` $3.00 / $1.70 | [`deepmine/tiktok-search-api`](https://apify.com/deepmine/tiktok-search-api) **$0.15 / $0.12** | `searchQueries` is read as it is; our own name is `keywords` |
| Comments | `clockworks/tiktok-comments-scraper` $1.00 / $0.50 | [`deepmine/tiktok-comments-scraper`](https://apify.com/deepmine/tiktok-comments-scraper) **$0.15 / $0.10** | `postURLs` and `commentsPerPost` are read as they are |

## Coming from another Actor

USD per 1,000 rows, Starter / Business.

| From | Price | To | Price | Read as it is |
|---|---:|---|---:|---|
| `apidojo/tiktok-scraper` | $0.297 / $0.291 | `deepmine/tiktok-scraper` | **$0.17 / $0.15** | `keywords`, `startUrls`, `sortType`, `dateRange`, `location`, `maxItems` |
| `apidojo/tiktok-scraper` | $0.297 / $0.291 | `deepmine/tiktok-search-api` | **$0.15 / $0.12** | Keyword search jobs: `keywords`, `hashtags`, `startUrls`, `sortType`, `dateRange`, `resultsPerPage`, `maxItems` |
| `apidojo/tiktok-profile-scraper` | $0.297 / $0.291 | `deepmine/tiktok-scraper` | **$0.17 / $0.15** | `usernames`, `maxPostsPerProfile`, `profileSorting`, `until`, `since`, `excludePinnedPosts` |

On API Dojo jobs, `maxItems` caps the whole run, so add `resultsPerPage` when every source must deliver. Custom JavaScript (`customMapFunction`) does not run here.

## Switch safely

1. Take a saved input and lower the limit to 50 rows.
2. Run both Actors with a spend cap. Clockworks refuses a spend cap below $0.50, so set at least that on its side of the test.
3. Compare the columns your code reads, the number of rows and the two bills.
4. Change the Actor ID in your schedule, n8n, Make or code. Keep the old ID in a comment so you can go back.

Moving more than 100,000 rows a month? Email enterprise@preternix.com and we will run the side-by-side test on your input.

---

[All switch guides](README.md) | [Live price table](price-table.md) | [Migrator](../README.md)
