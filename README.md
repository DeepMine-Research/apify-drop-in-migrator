# apify-drop-in-migrator

## Switch from Compass, Clockworks, Streamers or HarvestAPI in 10 seconds

```diff
- run = client.actor("compass/crawler-google-places").call(run_input=run_input)
+ run = client.actor("deepmine/google-maps-scraper").call(run_input=run_input)
```

$0 start fee, no login, one line changed. The last column says what happens to a saved input.

<!-- price-sync: ignore -->
| Job | You use today | Change to | Starter | Business | Cheaper | Your input |
| --- | --- | --- | ---: | ---: | ---: | --- |
| Google Maps places | `compass/crawler-google-places` | [`deepmine/google-maps-scraper`](https://apify.com/deepmine/google-maps-scraper) | $3.00 to **$0.07** | $1.50 to **$0.05** | **30x** | `searchStringsArray`, `locationQuery`, `startUrls` and `placeIds` keep their names |
| TikTok videos by profile, hashtag, search or link | `clockworks/tiktok-scraper` | [`deepmine/tiktok-scraper`](https://apify.com/deepmine/tiktok-scraper) | $3.00 to **$0.17** | $1.70 to **$0.15** | **11x** | `hashtags`, `profiles`, `searchQueries` and `postURLs` are read as they are |
| YouTube videos by search or link | `streamers/youtube-scraper` | [`deepmine/youtube-scraper`](https://apify.com/deepmine/youtube-scraper) | $3.00 to **$0.25** | $2.40 to **$0.19** | **11x** | `searchQueries`, `startUrls` and `maxResults` keep their names |
| LinkedIn profiles by link | `harvestapi/linkedin-profile-scraper` | [`deepmine/linkedin-profile-scraper`](https://apify.com/deepmine/linkedin-profile-scraper) | $4.00 to **$0.29** | $3.20 to **$0.29** | **11x** | `queries`, `urls` and `publicIdentifiers` are read as they are |
| Instagram posts and everything in one | `apify/instagram-scraper` | [`deepmine/instagram-scraper`](https://apify.com/deepmine/instagram-scraper) | $2.30 to **$0.08** | $1.50 to **$0.08** | **18x** | `directUrls`, `resultsType` and `resultsLimit` keep their names |
| Facebook posts by page | `apify/facebook-posts-scraper` | [`deepmine/facebook-posts-scraper`](https://apify.com/deepmine/facebook-posts-scraper) | $4.00 to **$0.45** | $2.00 to **$0.34** | **5x** | All 5 input fields keep their names |
| LinkedIn jobs by keyword | `valig/linkedin-jobs-scraper` | [`deepmine/linkedin-jobs-search`](https://apify.com/deepmine/linkedin-jobs-search) | $0.36 to **$0.055** | $0.28 to **$0.049** | **5x** | `keywords`, `location`, `datePosted`, `companyName`, `limit` and 7 more are read as they are |
| TikTok Shop products with 7 and 28 day sales | `lergassy/tiktok-shop-top-products-scraper` | [`deepmine/tiktok-shop-scraper`](https://apify.com/deepmine/tiktok-shop-scraper) | $3.00 to **$0.69** | $3.00 to **$0.49** | **4x** | `keywords`, `country`, `maxResultsPerSource`, `minPrice` and `maxPrice` are read as they are |
| TikTok followers and following | `harshmaur/tiktok-scraper` | [`deepmine/tiktok-followers-scraper`](https://apify.com/deepmine/tiktok-followers-scraper) | $0.194 to **$0.12** | $0.18 to **$0.09** | **1.6x** | `profiles`, `maxFollowersPerProfile` and `maxFollowingPerProfile` are read as they are |
| Reddit posts, comments and search | `harshmaur/reddit-scraper` | [`deepmine/reddit-scraper`](https://apify.com/deepmine/reddit-scraper) | $1.80 to **$0.07** | $1.50 to **$0.05** | **25x** | `searchTerms`, `subredditUrls`, `maxPostsCount` and `crawlCommentsPerPost` are read as they are |
| Amazon products by link or search | `junglee/Amazon-crawler` | [`deepmine/amazon-scraper`](https://apify.com/deepmine/amazon-scraper) | $4.00 to **$0.25** | $3.00 to **$0.19** | **15x** | All 14 input fields keep their names |

USD per 1,000 results, Apify Store list prices checked December 24, 2026. "Cheaper" is the smallest gap over the Free, Starter, Scale and Business plans, rounded down. Start fees and add-ons of the other Actors are left out. From January 7, 2027, the Apify Store record of `harshmaur/tiktok-scraper` shows $0.25 on Free, $0.24 on Starter, $0.24 on Scale and $0.23 on Business per 1,000 accounts. Compare a small run with the columns your code reads before you move a schedule.

All 19 price cuts of December 24 and six more publishers are in [this guide](./switch-guides/december-24-price-cuts.md).

Switch your Instagram, Google Maps, TikTok, Facebook, Meta Ad Library, YouTube, LinkedIn, and Reddit scraping jobs on Apify in 60 seconds by changing **one line**: the Actor ID. Keep your schedules, API token, and n8n or Make flows while paying less per delivered result.

- **Drop-in input compatibility.** Use the included `migrate.mjs` or `migrate.py` translator (zero runtime dependencies), or pass existing field names directly to supported `deepmine/*` Actors.
- **One line changes.** `client.actor("old/actor")` becomes `client.actor("deepmine/...")`.
- **$0 start fee and 512 MB default memory.** Pay flat per delivered result with automatic volume discounts on paid Apify plans.
- **Safe side-by-side testing.** Cap any trial run with `maxTotalChargeUsd` and compare 50 rows before cutting over production.

> **Switch guides:** [`switch-guides/`](./switch-guides/README.md) has one guide per platform, with same-plan prices, copy-paste Python, JavaScript, curl, n8n, Make and MCP setups, a sample row and a list of what changes: [Google Maps](./switch-guides/google-maps.md), [Instagram](./switch-guides/instagram.md), [TikTok](./switch-guides/tiktok.md), [YouTube](./switch-guides/youtube.md), [Facebook and Meta Ad Library](./switch-guides/facebook-meta.md), [Reddit](./switch-guides/reddit.md), [Amazon](./switch-guides/amazon.md), [Indeed and LinkedIn jobs](./switch-guides/jobs-linkedin-indeed.md), and [LinkedIn](./switch-guides/linkedin.md). All numbers are in the [live price table](./switch-guides/price-table.md). Side-by-side speed tests, including the ones we lost, are on the [comparison page](https://preternix.com/benchmarks/).

> **More n8n workflows:** [Preternix/apify-n8n-templates](https://github.com/Preternix/apify-n8n-templates) has thirteen more ready-to-import workflows (TikTok, Google Maps, Facebook posts, YouTube comments and transcripts, Instagram, Meta Ads, Reddit, Google rank tracking and more), ten Make.com blueprints, a migration guide and an MCP quickstart.

---

> **Running 100k+ rows a month?** Email [enterprise@preternix.com](mailto:enterprise@preternix.com) for a free 1,000-row side-by-side test and a Business plan cost projection.

## Copy-paste quickstart

<!-- price-sync: actor=deepmine/google-maps-scraper -->
**Price, checked December 24, 2026:** [Google Maps Scraper](https://apify.com/deepmine/google-maps-scraper) costs $0.07 on Free and $0.05 on Business per 1,000 places, with no start fee.

Each snippet runs it by its permanent Actor ID, `tCSAxbHnQ5BBxJOFK`, which stays the same even if the Actor is renamed. `maxTotalChargeUsd` stops the run at $0.05, well above what this small test costs.

Copy your `APIFY_TOKEN` from the [Apify integrations settings](https://console.apify.com/settings/integrations) first.

**Python** (`pip install "apify-client>=2.5"`)

```python
import os
from decimal import Decimal

from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("tCSAxbHnQ5BBxJOFK").call(  # Google Maps Scraper
    run_input={
        "searchStringsArray": ["coffee shops"],
        "locationQuery": "Austin, TX",
        "maxCrawledPlacesPerSearch": 10,
    },
    max_total_charge_usd=Decimal("0.05"),
)
if not isinstance(run, dict):  # apify-client 3 returns an object
    run = {"defaultDatasetId": run.default_dataset_id}
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
```

**Node.js or TypeScript** (`npm install apify-client`, save as `quickstart.mjs` or `quickstart.mts`)

```typescript
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });
const run = await client.actor('tCSAxbHnQ5BBxJOFK').call( // Google Maps Scraper
  {
    searchStringsArray: ['coffee shops'],
    locationQuery: 'Austin, TX',
    maxCrawledPlacesPerSearch: 10,
  },
  { maxTotalChargeUsd: 0.05 },
);
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items);
```

**cURL** (waits for the run, then prints the dataset as JSON)

```bash
curl -sS -X POST "https://api.apify.com/v2/acts/tCSAxbHnQ5BBxJOFK/run-sync-get-dataset-items?maxTotalChargeUsd=0.05" \
  -H "Authorization: Bearer $APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"searchStringsArray":["coffee shops"],"locationQuery":"Austin, TX","maxCrawledPlacesPerSearch":10}'
```

**n8n** (copy the block, click the canvas, press Ctrl+V)

```json
{
  "nodes": [
    {
      "parameters": {
        "method": "POST",
        "url": "https://api.apify.com/v2/acts/tCSAxbHnQ5BBxJOFK/run-sync-get-dataset-items?maxTotalChargeUsd=0.05",
        "authentication": "genericCredentialType",
        "genericAuthType": "httpBearerAuth",
        "sendBody": true,
        "specifyBody": "json",
        "jsonBody": "{\"searchStringsArray\":[\"coffee shops\"],\"locationQuery\":\"Austin, TX\",\"maxCrawledPlacesPerSearch\":10}",
        "options": {
          "timeout": 310000
        }
      },
      "id": "57b65b78-d890-5f49-ab08-9c5c608d3f02",
      "name": "Google Maps Scraper",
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

Open the node and create a **Bearer Auth** credential with your Apify token. Every result row becomes one n8n item.

**Make** (add the **HTTP** app, module **Make a request**)

| Setting | Value |
| --- | --- |
| URL | `https://api.apify.com/v2/acts/tCSAxbHnQ5BBxJOFK/run-sync-get-dataset-items?maxTotalChargeUsd=0.05` |
| Method | `POST` |
| Header | Name `Authorization`, value `Bearer YOUR_APIFY_TOKEN` |
| Body type | `Raw`, content type `JSON (application/json)` |
| Request content | `{"searchStringsArray":["coffee shops"],"locationQuery":"Austin, TX","maxCrawledPlacesPerSearch":10}` |
| Parse response | `Yes` |
| Timeout | `300` |

Add an **Iterator** on `Data` to get one bundle per row. The n8n node and the Make module wait up to 5 minutes. For longer runs, start the run with `/runs` and read its dataset when it has finished.

**Claude, Cursor and other MCP clients** (sign in to Apify when asked)

```json
{
  "mcpServers": {
    "apify-google-maps-scraper": {
      "type": "http",
      "url": "https://mcp.apify.com/?tools=call-actor,deepmine/google-maps-scraper"
    }
  }
}
```

`call-actor` is the tool that accepts a spend cap, so ask your assistant to cap the run at $0.05.

Ready inputs in [examples/presets](examples/presets), each checked against the Actor's input schema on December 24, 2026:

- [`quickstart.json`](examples/presets/quickstart.json): the input above, 10 coffee shops in Austin.
- [`dentist-leads-with-email.json`](examples/presets/dentist-leads-with-email.json): up to 50 Chicago dentists that publish an email address.
- [`restaurant-reviews.json`](examples/presets/restaurant-reviews.json): 10 Boston restaurants with their 15 newest reviews each.

The same ID is on the Actor's **API** tab in Apify Console. The name `deepmine/google-maps-scraper` works too (`deepmine~google-maps-scraper` in REST URLs).

## Verified Side-by-Side Pricing (December 24, 2026)

All prices below are public Apify Store list prices per **1,000 results** verified on **December 24, 2026** (base result rate; compared Actor add-on fees are noted where applicable). Every Preternix (`deepmine/*`) Actor has a **$0 start fee**, and Platinum/Diamond Apify plans pay the Business rate. Rows marked "alternative" are a second drop-in that reads the same input: pick it with `--target`. Where another Actor lists lower, the table says so. Always verify live Store pricing before switching.

| Platform | Legacy Apify Actor | Preternix Drop-In (`deepmine/*`) | Legacy Price / 1k (Free / Business) | Preternix Price / 1k (Free / Business) | Base Savings (Business) |
|---|---|---|---:|---:|---:|
| **Instagram** | `apify/instagram-scraper` | [`deepmine/instagram-scraper`](https://apify.com/deepmine/instagram-scraper) | $2.70 / $1.50 | **$0.08 / $0.08** | **94.7%** |
| **Instagram** | `apify/instagram-scraper` (alternative) | [`deepmine/instagram-reels-search`](https://apify.com/deepmine/instagram-reels-search) | $2.70 / $1.50 | **$0.65 / $0.49** | **67.3%** |
| **Instagram** | `apify/instagram-profile-scraper` | [`deepmine/instagram-profile-scraper`](https://apify.com/deepmine/instagram-profile-scraper) | $2.60 / $1.60 (+about add-on) | **$0.49 / $0.45** | **71.9%** |
| **Instagram** | `apify/instagram-reel-scraper` | [`deepmine/instagram-reels-scraper`](https://apify.com/deepmine/instagram-reels-scraper) | $2.60 / $1.00 (+$0.001 start, +shares, +transcripts) | **$0.08 / $0.08** | **92.0%** |
| **Instagram** | `apify/instagram-reel-scraper` (alternative) | [`deepmine/instagram-reels-search`](https://apify.com/deepmine/instagram-reels-search) | $2.60 / $1.00 (+$0.001 start, +shares, +transcripts) | **$0.65 / $0.49** | **51.0%** |
| **Instagram** | `apify/instagram-search-scraper` | [`deepmine/instagram-scraper`](https://apify.com/deepmine/instagram-scraper) | $2.70 / $1.50 | **$0.08 / $0.08** | **94.7%** |
| **Instagram** | `apify/instagram-hashtag-scraper` | [`deepmine/instagram-hashtag-scraper`](https://apify.com/deepmine/instagram-hashtag-scraper) | $2.60 / $1.90 | **$0.10 / $0.10** | **94.7%** |
| **Instagram** | `apify/instagram-comment-scraper` | [`deepmine/instagram-comments-scraper`](https://apify.com/deepmine/instagram-comments-scraper) | $2.60 / $1.90 | **$0.09 / $0.07** | **96.3%** |
| **Instagram** | `steadyfetch/instagram-reel-transcript-scraper` | [`deepmine/instagram-reel-transcript-scraper`](https://apify.com/deepmine/instagram-reel-transcript-scraper) | $15.00 / $10.00 (+$5 per 1,000 long-video minutes) | **$0.45 / $0.29** | **97.1%** |
| **Instagram** | `apidojo/instagram-scraper` | [`deepmine/instagram-reels-search`](https://apify.com/deepmine/instagram-reels-search) | $0.50 / $0.47 | **$0.65 / $0.49** | none: lists lower |
| **Google Maps** | `compass/crawler-google-places` | [`deepmine/google-maps-scraper`](https://apify.com/deepmine/google-maps-scraper) | $4.00 / $1.50 base (up to $9.00 / $4.13 w/ add-ons) | **$0.07 / $0.05** all-in | **96.7%** |
| **Google Maps** | `lukaskrivka/google-maps-with-contact-details` | [`deepmine/google-maps-scraper`](https://apify.com/deepmine/google-maps-scraper) | $5.00 / $2.10 base (+details/filters) | **$0.07 / $0.05** all-in | **97.6%** |
| **Google Maps** | `kaix/google-maps-places-scraper` | [`deepmine/google-maps-scraper`](https://apify.com/deepmine/google-maps-scraper) | $0.08 / $0.06 (+$0.01 photos, +start, +platform usage) | **$0.07 / $0.05** all-in | **16.7%** |
| **TikTok** | `clockworks/tiktok-scraper` | [`deepmine/tiktok-scraper`](https://apify.com/deepmine/tiktok-scraper) | $3.70 / $1.70 (+$1.30 filters) | **$0.17 / $0.15** | **91.2%** |
| **TikTok** | `clockworks/tiktok-scraper` (alternative) | [`deepmine/tiktok-search-api`](https://apify.com/deepmine/tiktok-search-api) | $3.70 / $1.70 (+$1.30 filters) | **$0.15 / $0.12** | **92.9%** |
| **TikTok** | `clockworks/tiktok-profile-scraper` | [`deepmine/tiktok-profile-videos`](https://apify.com/deepmine/tiktok-profile-videos) | $3.00 / $1.00 (+$1.30 filters) | **$0.099 / $0.089** | **91.1%** |
| **TikTok** | `apidojo/tiktok-scraper` | [`deepmine/tiktok-scraper`](https://apify.com/deepmine/tiktok-scraper) | $0.30 / $0.291 | **$0.17 / $0.15** | **48.5%** |
| **TikTok** | `apidojo/tiktok-scraper` (alternative) | [`deepmine/tiktok-search-api`](https://apify.com/deepmine/tiktok-search-api) | $0.30 / $0.291 | **$0.15 / $0.12** | **58.8%** |
| **TikTok** | `apidojo/tiktok-profile-scraper` | [`deepmine/tiktok-scraper`](https://apify.com/deepmine/tiktok-scraper) | $0.30 / $0.291 | **$0.17 / $0.15** | **48.5%** |
| **Facebook** | `apify/facebook-posts-scraper` | [`deepmine/facebook-posts-scraper`](https://apify.com/deepmine/facebook-posts-scraper) | $5.00 / $2.00 (+$0.001 start, +date filter) | **$0.45 / $0.34** | **83.0%** |
| **Facebook** | `apify/facebook-posts-scraper` (alternative) | [`deepmine/facebook-scraper`](https://apify.com/deepmine/facebook-scraper) | $5.00 / $2.00 (+$0.001 start, +date filter) | **$0.99 / $0.69** | **65.5%** |
| **Facebook** | `apify/facebook-pages-scraper` | [`deepmine/facebook-pages-scraper`](https://apify.com/deepmine/facebook-pages-scraper) | $12.00 / $5.40 | **$0.89 / $0.65** | **88.0%** |
| **Facebook** | `apify/facebook-comments-scraper` | [`deepmine/facebook-comments-scraper`](https://apify.com/deepmine/facebook-comments-scraper) | $2.50 / $1.40 (+$0.001 start, +date filter) | **$0.15 / $0.12** | **91.4%** |
| **Facebook** | `apify/facebook-groups-scraper` | [`deepmine/facebook-groups-scraper`](https://apify.com/deepmine/facebook-groups-scraper) | $5.00 / $2.60 (+$0.001 start, +date filter) | **$0.42 / $0.22** | **91.5%** |
| **Facebook** | `apify/facebook-reels-scraper` | [`deepmine/facebook-reels-scraper`](https://apify.com/deepmine/facebook-reels-scraper) | $5.00 / $3.16 | **$0.35 / $0.25** | **92.1%** |
| **Meta Ad Library** | `apify/facebook-ads-scraper` | [`deepmine/meta-ad-library`](https://apify.com/deepmine/meta-ad-library) | $5.80 / $3.40 (+ecom add-on) | **$0.13 / $0.10** | **97.1%** |
| **Meta Ad Library** | `curious_coder/facebook-ads-library-scraper` | [`deepmine/meta-ad-library`](https://apify.com/deepmine/meta-ad-library) | $0.75 flat (+start) | **$0.13 / $0.10** | **86.7%** |
| **YouTube** | `streamers/youtube-scraper` | [`deepmine/youtube-scraper`](https://apify.com/deepmine/youtube-scraper) | $4.00 / $2.40 (+$1.30 date filter) | **$0.25 / $0.19** | **92.1%** |
| **YouTube** | `apidojo/youtube-scraper` | [`deepmine/youtube-scraper`](https://apify.com/deepmine/youtube-scraper) | $0.50 / $0.485 | **$0.25 / $0.19** | **60.8%** |
| **YouTube** | `pintostudio/youtube-transcript-scraper` | [`deepmine/youtube-transcript-scraper`](https://apify.com/deepmine/youtube-transcript-scraper) | $10.00 flat | **$0.39 / $0.29** | **97.1%** |
| **YouTube** | `starvibe/youtube-video-transcript` | [`deepmine/youtube-transcript-scraper`](https://apify.com/deepmine/youtube-transcript-scraper) | $5.00 flat | **$0.39 / $0.29** | **94.2%** |
| **LinkedIn** | `harvestapi/linkedin-post-search` | [`deepmine/linkedin-post-search`](https://apify.com/deepmine/linkedin-post-search) | $2.00 / $1.50 (+$2 to $4 author add-ons) | **$0.32 / $0.23** | **84.7%** |
| **LinkedIn** | `apimaestro/linkedin-posts-search-scraper-no-cookies` | [`deepmine/linkedin-post-search`](https://apify.com/deepmine/linkedin-post-search) | $5.00 flat | **$0.32 / $0.23** | **95.4%** |
| **LinkedIn** | `harvestapi/linkedin-profile-scraper` | [`deepmine/linkedin-profile-scraper`](https://apify.com/deepmine/linkedin-profile-scraper) | $4.00 / $3.20 | **$0.29 / $0.29** | **90.9%** |
| **LinkedIn** | `curious_coder/linkedin-jobs-scraper` | [`deepmine/linkedin-jobs-search`](https://apify.com/deepmine/linkedin-jobs-search) | $2.00 / $1.00 (+start) | **$0.055 / $0.049** with full details | **95.1%** |
| **LinkedIn** | `bebity/linkedin-jobs-scraper` | [`deepmine/linkedin-jobs-search`](https://apify.com/deepmine/linkedin-jobs-search) | $1.50 / $1.00 (+start, +company add-ons) | **$0.055 / $0.049** with full details | **95.1%** |
| **LinkedIn** | `valig/linkedin-jobs-scraper` | [`deepmine/linkedin-jobs-search`](https://apify.com/deepmine/linkedin-jobs-search) | $0.40 / $0.28 (+start) | **$0.055 / $0.049** with full details | **82.5%** |
| **LinkedIn** | `kaix/linkedin-jobs-scraper` | [`deepmine/linkedin-jobs-search`](https://apify.com/deepmine/linkedin-jobs-search) | $0.06 / $0.05 (+$0.01 details, +start, +platform usage) | **$0.055 / $0.049** with full details | 2.0% |
| **Reddit** | `trudax/reddit-scraper-lite` | [`deepmine/reddit-scraper`](https://apify.com/deepmine/reddit-scraper) | $1.80 / $1.00 (+platform usage) | **$0.07 / $0.05** | **95.0%** |
| **Reddit** | `trudax/reddit-scraper` | [`deepmine/reddit-scraper`](https://apify.com/deepmine/reddit-scraper) | $0.10 flat (+start, +platform usage; deprecated) | **$0.07 / $0.05** | **50.0%** |
| **Reddit** | `automation-lab/reddit-scraper` | [`deepmine/reddit-scraper`](https://apify.com/deepmine/reddit-scraper) | $1.15 / $0.60 per post (+$0.003 start) | **$0.07 / $0.05** | **91.7%** |

### Agency Volume Savings (Business Plan Base Rates)

| Workflow | Preternix / 1k | Legacy / 1k | Save at 100k rows/mo | Save at 1M rows/mo |
|---|---:|---:|---:|---:|
| YouTube Transcripts (vs $5.00 flat) | $0.29 | $5.00 | **$471 / mo** | **$4,710 / mo** |
| Google Maps with filters, details, contacts | $0.05 | $4.125 | **$407.50 / mo** | **$4,075 / mo** |
| Meta Ad Library (vs `apify/facebook-ads-scraper`) | $0.10 | $3.40 | **$330 / mo** | **$3,300 / mo** |
| YouTube Videos (base, before date filter fee) | $0.19 | $2.40 | **$221 / mo** | **$2,210 / mo** |
| TikTok Videos (vs `clockworks/tiktok-scraper`) | $0.15 | $1.70 | **$155 / mo** | **$1,550 / mo** |
| Facebook Posts (base, before date filter fee) | $0.34 | $2.00 | **$166 / mo** | **$1,660 / mo** |
| LinkedIn Post Search (base, before author add-ons) | $0.23 | $1.50 | **$127 / mo** | **$1,270 / mo** |
| Instagram Reels (base, before shares add-on) | $0.08 | $1.00 | **$92 / mo** | **$920 / mo** |

---

## 60-Second Quickstart

### 1. CLI Input Translator (No Dependencies)

Translate any legacy Actor ID and JSON payload into the matching `deepmine/*` Actor ID, normalized input JSON, and REST endpoint:

```bash
# Node.js (v18+)
node migrate.mjs clockworks/tiktok-scraper '{"hashtags":["booktok"],"resultsPerPage":50,"oldestPostDateUnified":"7 days","leastDiggs":1000}'

# Python (3.10+)
python3 migrate.py apify/instagram-reel-scraper '{"username":["natgeo","nasa"],"resultsLimit":20,"includeDownloadedVideo":true}'

# Estimate monthly and annual savings
node migrate.mjs --estimate compass/crawler-google-places 500000 --plan business
python3 migrate.py --estimate pintostudio/youtube-transcript-scraper 250000 --plan business

# Pick another listed drop-in, for example TikTok Search API for a keyword search job
node migrate.mjs clockworks/tiktok-scraper '{"searchQueries":["street food"],"resultsPerPage":50}' --target deepmine/tiktok-search-api

# List all 36 supported Actor mappings and their alternatives
node migrate.mjs --list
```

### 2. Node.js 1-Line Swap

```bash
npm install apify-client
```

```javascript
import { ApifyClient } from 'apify-client';
import { migrateJob } from './migrate.mjs';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });

// Option 1: swap the Actor ID directly
const run = await client.actor('deepmine/google-maps-scraper').call(
  {
    searchStringsArray: ['dentist'],
    locationQuery: 'Austin, TX, USA',
    maxCrawledPlacesPerSearch: 50,
    scrapeContacts: true,
  },
  { maxTotalChargeUsd: 0.5 },
);

// Option 2: route any legacy Actor ID + input through migrateJob()
const migrated = migrateJob('apify/instagram-reel-scraper', {
  username: ['natgeo', 'nasa'],
  resultsLimit: 20,
  includeDownloadedVideo: true,
});
const reelsRun = await client.actor(migrated.actorId).call(migrated.input, { maxTotalChargeUsd: 0.5 });
const { items } = await client.dataset(reelsRun.defaultDatasetId).listItems();
console.log(`${migrated.actorId}: ${items.length} items`);
```

### 3. Python 1-Line Swap

```bash
pip install "apify-client>=2.5"
```

```python
import os
from decimal import Decimal
from apify_client import ApifyClient
from migrate import migrate_job

client = ApifyClient(os.environ["APIFY_TOKEN"])

# Option 1: swap the Actor ID directly
# Before: ACTOR_ID = "apify/instagram-reel-scraper"
ACTOR_ID = "deepmine/instagram-reels-scraper"
run = client.actor(ACTOR_ID).call(
    run_input={"username": ["natgeo", "nasa"], "resultsLimit": 30},
    max_total_charge_usd=Decimal("0.5"),
)

# Option 2: translate any legacy Actor ID + input automatically
migrated = migrate_job(
    "clockworks/tiktok-scraper",
    {"hashtags": ["booktok"], "resultsPerPage": 50, "oldestPostDateUnified": "7 days"},
)
tiktok_run = client.actor(migrated["actorId"]).call(
    run_input=migrated["input"],
    max_total_charge_usd=Decimal("0.5"),
)
if not isinstance(tiktok_run, dict):  # apify-client 3 returns an object
    tiktok_run = {"defaultDatasetId": tiktok_run.default_dataset_id}
items = client.dataset(tiktok_run["defaultDatasetId"]).list_items().items
print(f"{migrated['actorId']}: {len(items)} items")
```

### 4. REST API (`curl`)

Replace `/` with `~` in the Apify REST API path:

```bash
curl -sS -X POST \
  "https://api.apify.com/v2/acts/deepmine~tiktok-scraper/run-sync-get-dataset-items?maxTotalChargeUsd=0.5" \
  -H "Authorization: Bearer $APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"hashtags": ["booktok"], "resultsPerInput": 50, "postedAfter": "7 days"}'
```

### 5. MCP (Claude, Cursor, and AI Agents)

Every Preternix Actor works with Apify's hosted MCP server:

```text
https://mcp.apify.com?tools=deepmine/google-maps-scraper,deepmine/instagram-reels-scraper,deepmine/tiktok-scraper,deepmine/youtube-transcript-scraper
```

See [`llms.txt`](./llms.txt) for a concise machine-readable catalog designed for AI coding assistants.

---

## Ready-to-Import n8n Workflow Templates

Five production-ready n8n workflow JSON templates live in [`n8n-templates/`](./n8n-templates/README.md). Each workflow uses standard HTTP Request nodes (works on any current n8n version), polls safely until completion, caps spend with `maxTotalChargeUsd`, and contains zero hardcoded API tokens:

1. **Google Maps B2B Lead Enricher** ([JSON](./n8n-templates/google-maps-b2b-lead-enricher.json) | [Setup Guide](./n8n-templates/google-maps-b2b-lead-enricher.md)) - `deepmine/google-maps-scraper` into Google Sheets with email enrichment, lead scoring, and deduplication.
2. **Instagram Reels Competitor Monitor** ([JSON](./n8n-templates/instagram-reels-competitor-monitor.json) | [Setup Guide](./n8n-templates/instagram-reels-competitor-monitor.md)) - `deepmine/instagram-reels-scraper` into Google Sheets and Slack alerts for 2x median breakout reels.
3. **Meta Ad Library Spy** ([JSON](./n8n-templates/meta-ad-library-spy.json) | [Setup Guide](./n8n-templates/meta-ad-library-spy.md)) - `deepmine/meta-ad-library` daily scan flagging 30+ day winning ads into Google Sheets and Slack.
4. **YouTube Transcript AI Summarizer** ([JSON](./n8n-templates/youtube-transcript-ai-pipeline.json) | [Setup Guide](./n8n-templates/youtube-transcript-ai-pipeline.md)) - `deepmine/youtube-transcript-scraper` into 1,500-word chunks, OpenAI-compatible LLM summaries, and Google Sheets.
5. **TikTok Viral Trend Tracker** ([JSON](./n8n-templates/tiktok-viral-trend-tracker.json) | [Setup Guide](./n8n-templates/tiktok-viral-trend-tracker.md)) - `deepmine/tiktok-scraper` every 6 hours ranking videos by plays per hour into Google Sheets and Slack.

Thirteen more workflows live in **[apify-n8n-templates](https://github.com/Preternix/apify-n8n-templates)**, among them YouTube Comments ($0.10 Free / $0.06 Business per 1,000 comments) and Reddit ($0.07 Free / $0.05 Business per 1,000 results).

---

## Need 100k+ rows/month? Custom Volume Support

Running high-volume agency pipelines, SaaS integrations, or 100k to 15M+ rows per month?

Email [enterprise@preternix.com](mailto:enterprise@preternix.com) or [open a Volume Migration request](./.github/ISSUE_TEMPLATE/volume-migration.md) with your current Actor ID, monthly row count, and sanitized input sample. We will send you:

1. A free **1,000-row side-by-side output diff** comparing your current Actor against the Preternix drop-in.
2. Exact 1-line swap configs for Node.js, Python, REST, or n8n.
3. A transparent monthly cost projection using published Apify Business/Gold plan discounts.

---

## Running the Local Test Suite

Both the Node.js and Python translators have zero runtime dependencies and full local test suites:

```bash
# Node.js tests
node --test tests/migrate.test.mjs

# Python tests (stdlib unittest or pytest)
python3 -m unittest discover -s tests -p "test_*.py" -v
```

---

## FAQ

### Are the output fields identical to my legacy Actor?

Inputs are compatible via direct alias support or `migrate.mjs` / `migrate.py`. Output datasets cover the same underlying entities, though some field names differ by platform. Run a $0.50 trial with `maxTotalChargeUsd: 0.5` to verify the exact columns your downstream code reads. For `deepmine/facebook-posts-scraper`, `migrateJob()` enables `apifyCompatible: true` by default to preserve legacy `topComments` and `collaborators` layouts.

### Do I need cookies, logins, or separate proxy accounts?

No. Keep your existing Apify API token. All Actors listed here extract public data only without social media logins or cookies, and proxy handling is built in.

### Are Free plan runs capped?

Not on the upgraded flagships. Google Maps Scraper, Instagram Scraper, TikTok Scraper, Facebook Posts Scraper and Facebook Ads Library return the full count you ask for on the Apify Free plan, paid from your monthly Apify credit. A few Actors in the table above still stop Free plan runs at 50 rows: Instagram Search, Instagram Hashtag, TikTok Profile Videos, YouTube Transcript, LinkedIn Profile, Facebook Pages and Facebook Reels. Paid plans have no row cap and get tiered per-result discounts automatically. Each Actor's Store page lists its own Free plan terms.

### Who maintains this repository?

Preternix publishes the `deepmine/*` Actors on the Apify Store and maintains this open-source migration kit. Comparison prices are public Apify Store list prices verified on December 24, 2026 and are subject to change.

## License

[MIT](./LICENSE)
