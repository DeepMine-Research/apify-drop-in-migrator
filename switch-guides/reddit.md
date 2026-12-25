# Automation Lab Reddit Scraper alternative: switch and save 91%

Change the Actor ID from `automation-lab/reddit-scraper` to `deepmine/reddit-scraper` and keep your input. 100,000 posts drop from $60 to **$5** on the Apify Business plan, and from $100 to **$7** on Starter. Prices are Apify Store list prices from December 24, 2026.

[Cost](#cost-per-100000-rows) | [Code](#change-one-line) | [n8n](#n8n) | [Make](#make) | [MCP](#mcp-for-claude-cursor-and-other-ai-tools) | [Output](#what-comes-back) | [Differences](#what-stays-and-what-changes)

## Cost per 100,000 rows

| Apify plan | `automation-lab/reddit-scraper` | `deepmine/reddit-scraper` | You save |
|---|---:|---:|---:|
| Starter | $100 | **$7** | $93 (93%) |
| Scale | $78 | **$6** | $72 (92%) |
| Business | $60 | **$5** | $55 (91%) |

At 1,000,000 posts a month on Business, that is $600 against **$50**. You pay per delivered row. There is no start fee, and Apify platform usage is not billed on top.

## Change one line

Your Apify account and token stay the same. The input below works on both Actors. The spend cap stops our run at $0.10.

**Python** (`pip install "apify-client>=2.5"`)

```python
import os
from decimal import Decimal

from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
# ACTOR = "automation-lab/reddit-scraper"  # before
ACTOR = "deepmine/reddit-scraper"

run_input = {
    "urls": [
        "https://www.reddit.com/r/technology/"
    ],
    "sort": "hot",
    "maxPostsPerSource": 50,
    "includeComments": False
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
// const ACTOR = 'automation-lab/reddit-scraper'; // before
const ACTOR = 'deepmine/reddit-scraper';

const input = {
  "urls": [
    "https://www.reddit.com/r/technology/"
  ],
  "sort": "hot",
  "maxPostsPerSource": 50,
  "includeComments": false
};
const run = await client.actor(ACTOR).call(input, { maxTotalChargeUsd: 0.1 });
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items);
```

**curl** (waits up to 5 minutes, then prints the rows)

```bash
curl -sS -X POST "https://api.apify.com/v2/acts/deepmine~reddit-scraper/run-sync-get-dataset-items?maxTotalChargeUsd=0.10" \
  -H "Authorization: Bearer $APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"urls": ["https://www.reddit.com/r/technology/"], "sort": "hot", "maxPostsPerSource": 50, "includeComments": false}'
```

For longer runs, start the Actor without waiting and read the dataset when it finishes. The permanent ID `avf0RUdxmNzcfNrQL` works anywhere the name does.

## n8n

Already using an HTTP Request node? Replace the Actor name in its URL. Starting fresh? Copy this node, click the n8n canvas and paste. Then pick a **Bearer Auth** credential that holds your Apify token.

```json
{
  "nodes": [
    {
      "parameters": {
        "method": "POST",
        "url": "https://api.apify.com/v2/acts/deepmine~reddit-scraper/run-sync-get-dataset-items?timeout=240&maxTotalChargeUsd=0.10",
        "authentication": "genericCredentialType",
        "genericAuthType": "httpBearerAuth",
        "sendBody": true,
        "specifyBody": "json",
        "jsonBody": "{\"urls\": [\"https://www.reddit.com/r/technology/\"], \"sort\": \"hot\", \"maxPostsPerSource\": 50, \"includeComments\": false}",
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
| URL | `https://api.apify.com/v2/acts/deepmine~reddit-scraper/run-sync-get-dataset-items?timeout=280&maxTotalChargeUsd=0.10` |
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
      "url": "https://mcp.apify.com/?tools=deepmine/reddit-scraper,deepmine/reddit-comments-scraper"
    }
  }
}
```

Or run the Preternix server on your own machine. Its `reddit_search` tool covers this job, and it caps each call at $1 by default:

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
  "dataType": "post",
  "id": "t3_1yq7mhn",
  "title": "PlayStation deletes nostalgic Christmas post about games under the tree after massive ...",
  "communityName": "r/technology",
  "upVotes": 15109,
  "upvoteRatio": 0.97,
  "commentsCount": 886,
  "flair": "Business",
  "createdAt": "2026-12-21T14:04:03Z",
  "domain": "tomshardware.com",
  "url": "https://www.reddit.com/r/technology/comments/1yq7mhn/playstation_deletes_nostalgic_christmas_post/"
}
```

## What stays and what changes

**Your input stays.** `urls`, `searchQueries`, `sort`, `timeFilter`, `maxPostsPerSource`, `includeComments`, `maxCommentsPerPost` and the keyword filters are read as they are.

- **No start fee.** Automation Lab charges $0.003 per run, which adds up on frequent small runs.
- **Exports to other tools are not built in.** Leave out the `mcpDestination` fields and send rows on with n8n, Make or your own code.
- **Coming from `trudax/reddit-scraper-lite`?** Its `startUrls`, `searches`, `maxItems` and `skipComments` fields are read too. That Actor lists $1.53 (Starter) or $1.00 (Business) per 1,000 rows and bills Apify platform usage on top.

## Speed

- 10 hot posts in r/technology: 1.5 s against 4.6 s for 10 rows, 3.0x faster, on the release that is live today.

These are small single runs, so treat a gap under 2x as a tie.

Both sides ran on Apify between December 19 and 21, 2026.
Every test we publish, including the ones we lost, is on the [comparison page](https://preternix.com/benchmarks/#speed-tests).

## Other Reddit jobs you can switch

USD per 1,000 rows, Starter / Business.

| Job | From | To | Input |
|---|---|---|---|
| Comments | `automation-lab/reddit-scraper` $0.65 / $0.39 | [`deepmine/reddit-comments-scraper`](https://apify.com/deepmine/reddit-comments-scraper) **$0.15 / $0.12** | Paste post links into `startUrls` |

## Coming from another Actor

USD per 1,000 rows, Starter / Business.

| From | Price | To | Price | Read as it is |
|---|---:|---|---:|---|
| `trudax/reddit-scraper-lite` | $1.53 / $1.00, plus platform usage | `deepmine/reddit-scraper` | **$0.07 / $0.05** | 27 of 28 input names. Leave out `sessionToken`: no Reddit login is needed |
| `harshmaur/reddit-scraper` | $1.80 / $1.50, plus a $0.02 start fee | `deepmine/reddit-scraper` | **$0.07 / $0.05** | `searchTerms`, `subredditUrls`, `maxPostsCount`, `crawlCommentsPerPost`, `postedAfter` and the other source, limit and date names |
| `fatihtahta/reddit-scraper-search-fast` | $1.39 / $1.19 | `deepmine/reddit-scraper` | **$0.07 / $0.05** | All input names |
| `apify/reddit-scraper` | $3.50 / $2.50 per post | `deepmine/reddit-scraper` | **$0.07 / $0.05** | All input names |
| `trudax/reddit-scraper` | $0.10 / $0.10, plus platform usage | `deepmine/reddit-scraper` | **$0.07 / $0.05** | The same names as Reddit Scraper Lite. This Actor is marked deprecated on Apify Store |

For a subreddit feed, `deepmine/subreddit-scraper` takes `subreddits`, `sort`, `time` and `maxItemsPerSource` at the same price. Step-by-step guides with field maps are in [reddit-workflows](https://github.com/DeepMine-Research/reddit-workflows/tree/main/migrations).

## Switch safely

1. Take a saved input and lower the limit to 50 rows.
2. Run both Actors with a spend cap. Ours needs $0.10 at most for 50 rows.
3. Compare the columns your code reads, the number of rows and the two bills.
4. Change the Actor ID in your schedule, n8n, Make or code. Keep the old ID in a comment so you can go back.

Moving more than 100,000 rows a month? Email enterprise@preternix.com and we will run the side-by-side test on your input.

---

[All switch guides](README.md) | [Live price table](price-table.md) | [Migrator](../README.md)
