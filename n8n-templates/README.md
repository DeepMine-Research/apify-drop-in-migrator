# Ready-to-Import n8n Community Templates

Five production-ready n8n workflows powered by Preternix (`deepmine/*`) Apify Actors. Every template uses standard n8n HTTP Request nodes (no custom community nodes required), polls safely until run completion, deduplicates output rows, caps spend with `maxTotalChargeUsd`, and ships with zero hardcoded credentials.

## Template Index

| # | Workflow Template | Preternix Actor | Schedule | Spend Cap | Price / 1k (Free / Business) | Submission Pack |
|---:|---|---|---|---|---:|---|
| 1 | [Google Maps B2B Lead Enricher](./google-maps-b2b-lead-enricher.json) | [`deepmine/google-maps-scraper`](https://apify.com/deepmine/google-maps-scraper) | Mondays 07:00 UTC | `$1.00` | **$0.09 / $0.05** all-in | [Creator Portal Pack](./google-maps-b2b-lead-enricher.md) |
| 2 | [Instagram Reels Competitor Monitor](./instagram-reels-competitor-monitor.json) | [`deepmine/instagram-reels-scraper`](https://apify.com/deepmine/instagram-reels-scraper) | Daily 08:00 UTC | `$0.50` | **$0.69 / $0.39** | [Creator Portal Pack](./instagram-reels-competitor-monitor.md) |
| 3 | [Meta Ad Library Spy](./meta-ad-library-spy.json) | [`deepmine/meta-ad-library`](https://apify.com/deepmine/meta-ad-library) | Daily 09:00 UTC | `$0.50` | **$0.14 / $0.10** | [Creator Portal Pack](./meta-ad-library-spy.md) |
| 4 | [YouTube Transcript AI Summarizer](./youtube-transcript-ai-pipeline.json) | [`deepmine/youtube-transcript-scraper`](https://apify.com/deepmine/youtube-transcript-scraper) | Mondays 06:00 UTC | `$0.25` | **$0.49 / $0.29** | [Creator Portal Pack](./youtube-transcript-ai-pipeline.md) |
| 5 | [TikTok Viral Trend Tracker](./tiktok-viral-trend-tracker.json) | [`deepmine/tiktok-scraper`](https://apify.com/deepmine/tiktok-scraper) | Every 6 hours | `$0.50` | **$0.28 / $0.19** | [Creator Portal Pack](./tiktok-viral-trend-tracker.md) |

All prices above are verified Apify Store list prices as of December 11, 2026 ($0 start fee across every Actor).

Five more ready-to-import workflows (TikTok, Google Maps, Facebook Posts, YouTube Comments, Reddit) live in [DeepMine-Research/apify-n8n-templates](https://github.com/DeepMine-Research/apify-n8n-templates).

## How to Import Any Template Into n8n

1. Download or copy the raw `.json` file from this folder.
2. In n8n, open a new workflow and click **Menu -> Import from File** (or paste the JSON directly onto the canvas).
3. Create one **HTTP Bearer Auth** credential containing your Apify API token (`Settings -> Integrations` in Apify Console) and select it on **Start Actor**, **Get Run Status**, and **Read Dataset**.
4. Connect your destination credentials (Google Sheets, Slack, or your OpenAI-compatible LLM endpoint) and replace all `REPLACE_*` placeholder values.
5. Click **Execute Workflow** on the **Run Manually** trigger to run your first capped test before activating the schedule.
