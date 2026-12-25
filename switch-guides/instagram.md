# Apify Instagram Scraper alternative: switch and save 94%

Change the Actor ID from `apify/instagram-scraper` to `deepmine/instagram-scraper` and keep your input. 100,000 posts drop from $150 to **$8** on the Apify Business plan, and from $230 to **$8** on Starter. Prices are Apify Store list prices from December 24, 2026.

[Cost](#cost-per-100000-rows) | [Code](#change-one-line) | [n8n](#n8n) | [Make](#make) | [MCP](#mcp-for-claude-cursor-and-other-ai-tools) | [Output](#what-comes-back) | [Differences](#what-stays-and-what-changes)

## Cost per 100,000 rows

| Apify plan | `apify/instagram-scraper` | `deepmine/instagram-scraper` | You save |
|---|---:|---:|---:|
| Starter | $230 | **$8** | $222 (96%) |
| Scale | $190 | **$8** | $182 (95%) |
| Business | $150 | **$8** | $142 (94%) |

At 1,000,000 posts a month on Business, that is $1,500 against **$80**. You pay per delivered row. There is no start fee, and Apify platform usage is not billed on top.

## Change one line

Your Apify account and token stay the same. The input below works on both Actors. The spend cap stops our run at $0.10.

**Python** (`pip install "apify-client>=2.5"`)

```python
import os
from decimal import Decimal

from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
# ACTOR = "apify/instagram-scraper"  # before
ACTOR = "deepmine/instagram-scraper"

run_input = {
    "directUrls": [
        "https://www.instagram.com/nasa/",
        "https://www.instagram.com/natgeo/"
    ],
    "resultsType": "posts",
    "resultsLimit": 25,
    "onlyPostsNewerThan": "30 days"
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
// const ACTOR = 'apify/instagram-scraper'; // before
const ACTOR = 'deepmine/instagram-scraper';

const input = {
  "directUrls": [
    "https://www.instagram.com/nasa/",
    "https://www.instagram.com/natgeo/"
  ],
  "resultsType": "posts",
  "resultsLimit": 25,
  "onlyPostsNewerThan": "30 days"
};
const run = await client.actor(ACTOR).call(input, { maxTotalChargeUsd: 0.1 });
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items);
```

**curl** (waits up to 5 minutes, then prints the rows)

```bash
curl -sS -X POST "https://api.apify.com/v2/acts/deepmine~instagram-scraper/run-sync-get-dataset-items?maxTotalChargeUsd=0.10" \
  -H "Authorization: Bearer $APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"directUrls": ["https://www.instagram.com/nasa/", "https://www.instagram.com/natgeo/"], "resultsType": "posts", "resultsLimit": 25, "onlyPostsNewerThan": "30 days"}'
```

For longer runs, start the Actor without waiting and read the dataset when it finishes. The permanent ID `wUmOKV5HV0IaQ4r4d` works anywhere the name does.

## n8n

Already using an HTTP Request node? Replace the Actor name in its URL. Starting fresh? Copy this node, click the n8n canvas and paste. Then pick a **Bearer Auth** credential that holds your Apify token.

```json
{
  "nodes": [
    {
      "parameters": {
        "method": "POST",
        "url": "https://api.apify.com/v2/acts/deepmine~instagram-scraper/run-sync-get-dataset-items?timeout=240&maxTotalChargeUsd=0.10",
        "authentication": "genericCredentialType",
        "genericAuthType": "httpBearerAuth",
        "sendBody": true,
        "specifyBody": "json",
        "jsonBody": "{\"directUrls\": [\"https://www.instagram.com/nasa/\", \"https://www.instagram.com/natgeo/\"], \"resultsType\": \"posts\", \"resultsLimit\": 25, \"onlyPostsNewerThan\": \"30 days\"}",
        "options": {
          "timeout": 300000
        }
      },
      "name": "Get posts",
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
| URL | `https://api.apify.com/v2/acts/deepmine~instagram-scraper/run-sync-get-dataset-items?timeout=280&maxTotalChargeUsd=0.10` |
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
      "url": "https://mcp.apify.com/?tools=deepmine/instagram-scraper,deepmine/instagram-profile-scraper,deepmine/instagram-reels-scraper"
    }
  }
}
```

Or run the Preternix server on your own machine. Its `instagram_scrape` tool covers this job, and it caps each call at $1 by default:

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

A real row from our December 2026 tests. One post, trimmed to 11 fields.

```json
{
  "type": "Video",
  "shortCode": "Dg_Sdvrzsvo",
  "url": "https://www.instagram.com/p/Dg_Sdvrzsvo/",
  "caption": "Think you know what an alpha is? Think again.\n\n#WolvesUpClose with @BertieGregory is now ...",
  "likesCount": 66482,
  "commentsCount": 576,
  "videoPlayCount": 1388155,
  "timestamp": "2026-12-16T11:00:20.000Z",
  "ownerUsername": "natgeo",
  "ownerFullName": "National Geographic",
  "ownerIsVerified": true
}
```

## What stays and what changes

**Your input stays.** `directUrls`, `resultsType` (posts, reels, details, comments), `resultsLimit`, `onlyPostsNewerThan`, `search` and `searchType` use the same names.

- **No login and no cookies.** Private accounts are not available.
- **Custom code hooks are refused.** An input with `extendOutputFunction` stops before anything is charged. Reshape rows in your own code instead.
- **Share counts are usually empty.** Instagram shows them mostly to signed-in visitors.

## Speed

We have not timed these two Actors against each other. Compare them on your own input.

Every test we publish, including the ones we lost, is on the [comparison page](https://preternix.com/benchmarks/#speed-tests).

## Other Instagram jobs you can switch

USD per 1,000 rows, Starter / Business.

| Job | From | To | Input |
|---|---|---|---|
| Reels by profile | `apify/instagram-reel-scraper` $2.30 / $1.00 | [`deepmine/instagram-reels-scraper`](https://apify.com/deepmine/instagram-reels-scraper) **$0.08 / $0.08** | `username` and `resultsLimit` are read as they are |
| Profiles | `apify/instagram-profile-scraper` $2.30 / $1.60 | [`deepmine/instagram-profile-scraper`](https://apify.com/deepmine/instagram-profile-scraper) **$0.49 / $0.45** | `usernames` keeps its name |
| Comments | `apify/instagram-comment-scraper` $2.30 / $1.90 | [`deepmine/instagram-comments-scraper`](https://apify.com/deepmine/instagram-comments-scraper) **$0.09 / $0.07** | `directUrls` and `resultsLimit` keep their names |
| Hashtag posts | `apify/instagram-hashtag-scraper` $2.30 / $1.90 | [`deepmine/instagram-hashtag-scraper`](https://apify.com/deepmine/instagram-hashtag-scraper) **$0.10 / $0.10** | `hashtags` and `resultsLimit` keep their names |

## Coming from another Actor

USD per 1,000 rows, Starter / Business.

| From | Price | To | Price | Read as it is |
|---|---:|---|---:|---|
| `apify/instagram-reel-scraper` | $2.30 / $1.00 | `deepmine/instagram-reels-search` | **$0.65 / $0.49** | `username`, `resultsLimit`, `onlyPostsNewerThan`, `skipPinnedPosts`, `includeTranscript` |
| `apidojo/instagram-scraper` | $0.49 / $0.47 | `deepmine/instagram-reels-search` | **$0.65 / $0.49** | `startUrls`, `keywords`, `resultsLimit`, `until`, `maxItems` |

API Dojo lists a lower price per reel than Instagram Reels Search. Switch from it for keyword search with free transcripts, not for price. Instagram Reels Search returns reels only: a request for comments, profile details or stories ends at $0 with a message. For reels from profiles you already know, Instagram Reels Scraper above costs less.

## Switch safely

1. Take a saved input and lower the limit to 50 rows.
2. Run both Actors with a spend cap. Ours needs $0.10 at most for 50 rows.
3. Compare the columns your code reads, the number of rows and the two bills.
4. Change the Actor ID in your schedule, n8n, Make or code. Keep the old ID in a comment so you can go back.

Moving more than 100,000 rows a month? Email enterprise@preternix.com and we will run the side-by-side test on your input.

---

[All switch guides](README.md) | [Live price table](price-table.md) | [Migrator](../README.md)
