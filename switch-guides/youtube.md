# Streamers YouTube Scraper alternative: switch and save 91%

Change the Actor ID from `streamers/youtube-scraper` to `deepmine/youtube-scraper` and keep your input. 100,000 videos drop from $240 to **$19** on the Apify Business plan, and from $300 to **$25** on Starter. Prices are Apify Store list prices from December 21, 2026.

[Cost](#cost-per-100000-rows) | [Code](#change-one-line) | [n8n](#n8n) | [Make](#make) | [MCP](#mcp-for-claude-cursor-and-other-ai-tools) | [Output](#what-comes-back) | [Differences](#what-stays-and-what-changes)

## Cost per 100,000 rows

| Apify plan | `streamers/youtube-scraper` | `deepmine/youtube-scraper` | You save |
|---|---:|---:|---:|
| Starter | $300 | **$25** | $275 (91%) |
| Scale | $260 | **$22** | $238 (91%) |
| Business | $240 | **$19** | $221 (92%) |

At 1,000,000 videos a month on Business, that is $2,400 against **$190**. You pay per delivered row. There is no start fee, and Apify platform usage is not billed on top.

## Change one line

Your Apify account and token stay the same. The input below works on both Actors. The spend cap stops our run at $0.10.

**Python** (`pip install "apify-client>=2.5"`)

```python
import os
from decimal import Decimal

from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
# ACTOR = "streamers/youtube-scraper"  # before
ACTOR = "deepmine/youtube-scraper"

run_input = {
    "searchQueries": [
        "sourdough starter tutorial"
    ],
    "maxResults": 50,
    "maxResultsShorts": 0,
    "maxResultStreams": 0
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
// const ACTOR = 'streamers/youtube-scraper'; // before
const ACTOR = 'deepmine/youtube-scraper';

const input = {
  "searchQueries": [
    "sourdough starter tutorial"
  ],
  "maxResults": 50,
  "maxResultsShorts": 0,
  "maxResultStreams": 0
};
const run = await client.actor(ACTOR).call(input, { maxTotalChargeUsd: 0.1 });
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items);
```

**curl** (waits up to 5 minutes, then prints the rows)

```bash
curl -sS -X POST "https://api.apify.com/v2/acts/deepmine~youtube-scraper/run-sync-get-dataset-items?maxTotalChargeUsd=0.10" \
  -H "Authorization: Bearer $APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"searchQueries": ["sourdough starter tutorial"], "maxResults": 50, "maxResultsShorts": 0, "maxResultStreams": 0}'
```

For longer runs, start the Actor without waiting and read the dataset when it finishes. The permanent ID `5VwXmeTWZgeo0fxXf` works anywhere the name does.

## n8n

Already using an HTTP Request node? Replace the Actor name in its URL. Starting fresh? Copy this node, click the n8n canvas and paste. Then pick a **Bearer Auth** credential that holds your Apify token.

```json
{
  "nodes": [
    {
      "parameters": {
        "method": "POST",
        "url": "https://api.apify.com/v2/acts/deepmine~youtube-scraper/run-sync-get-dataset-items?timeout=240&maxTotalChargeUsd=0.10",
        "authentication": "genericCredentialType",
        "genericAuthType": "httpBearerAuth",
        "sendBody": true,
        "specifyBody": "json",
        "jsonBody": "{\"searchQueries\": [\"sourdough starter tutorial\"], \"maxResults\": 50, \"maxResultsShorts\": 0, \"maxResultStreams\": 0}",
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
| URL | `https://api.apify.com/v2/acts/deepmine~youtube-scraper/run-sync-get-dataset-items?timeout=280&maxTotalChargeUsd=0.10` |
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
      "url": "https://mcp.apify.com/?tools=deepmine/youtube-scraper,deepmine/youtube-comments-scraper,deepmine/youtube-channel-scraper"
    }
  }
}
```

Or run the Preternix server on your own machine. Its `youtube_scrape` tool covers this job, and it caps each call at $1 by default:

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

A real row from our December 2026 tests. One video, trimmed to 10 fields.

```json
{
  "title": "Easy Sourdough Starter Guide: Just Flour & Water!",
  "url": "https://www.youtube.com/watch?v=-9Osn7JsP1Y",
  "viewCount": 3461314,
  "likes": 71535,
  "commentsCount": 4710,
  "date": "2024-03-01T16:30:09Z",
  "duration": "00:08:02",
  "channelName": "Natashas Kitchen",
  "numberOfSubscribers": 4170000,
  "searchQuery": "sourdough starter tutorial"
}
```

## What stays and what changes

**Your input stays.** `searchQueries`, `startUrls`, `maxResults`, `maxResultsShorts`, `maxResultStreams`, sorting, date and length filters use the same names.

- **The channel date filter is free.** Streamers adds $1.00 (Starter) or $0.60 (Business) per 1,000 videos for it.
- **Subtitles are included when YouTube has them.** Keep `transcriptionAndSubtitle` at `ALWAYS_SUBTITLES`, or use our own `subtitlesMode`. Speech-to-text for videos without captions is not offered.
- **AI descriptions and summaries are not offered.** Those columns stay empty.

## Speed

- 6 "sourdough starter tutorial" videos: 8.4 s against 20.8 s for 6 rows, 2.4x faster, on the release that is live today.

These are small single runs, so treat a gap under 2x as a tie.

Both sides ran on Apify between December 19 and 21, 2026.
Every test we publish, including the ones we lost, is on the [comparison page](https://preternix.com/benchmarks/#speed-tests).

## Other YouTube jobs you can switch

USD per 1,000 rows, Starter / Business.

| Job | From | To | Input |
|---|---|---|---|
| Comments | `streamers/youtube-comments-scraper` $1.50 / $0.90 | [`deepmine/youtube-comments-scraper`](https://apify.com/deepmine/youtube-comments-scraper) **$0.10 / $0.06** | `startUrls`, `maxComments` and `sortCommentsBy` keep their names |
| Channel videos | `streamers/youtube-channel-scraper` $1.00 / $0.50 | [`deepmine/youtube-channel-scraper`](https://apify.com/deepmine/youtube-channel-scraper) **$0.25 / $0.19** | All 6 input fields keep their names |

## Coming from another Actor

USD per 1,000 rows, Starter / Business.

| From | Price | To | Price | Read as it is |
|---|---:|---|---:|---|
| `apidojo/youtube-scraper` | $0.495 / $0.485 | `deepmine/youtube-scraper` | **$0.25 / $0.19** | `youtubeHandles`, `keywords`, `maxItems`, `includeShorts`, `uploadDate`, `duration`, `sort`, `features`, `gl`, `hl` |

API Dojo accepts `startUrls` as plain strings. Here each link needs the form `{"url": "..."}`. The free [migrator](../README.md) wraps them for you:

```bash
node migrate.mjs apidojo/youtube-scraper '{"startUrls":["https://www.youtube.com/@TED"],"keywords":["pixel art"],"maxItems":40}'
```

## Switch safely

1. Take a saved input and lower the limit to 50 rows.
2. Run both Actors with a spend cap. Ours needs $0.10 at most for 50 rows.
3. Compare the columns your code reads, the number of rows and the two bills.
4. Change the Actor ID in your schedule, n8n, Make or code. Keep the old ID in a comment so you can go back.

Moving more than 100,000 rows a month? Email enterprise@preternix.com and we will run the side-by-side test on your input.

---

[All switch guides](README.md) | [Live price table](price-table.md) | [Migrator](../README.md)
