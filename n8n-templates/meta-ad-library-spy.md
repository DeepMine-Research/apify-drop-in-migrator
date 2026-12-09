# n8n Creator Portal Pack: Meta Ad Library Spy

- **Workflow JSON:** [`meta-ad-library-spy.json`](./meta-ad-library-spy.json)
- **Apify Actor:** [`deepmine/meta-ad-library-scraper`](https://apify.com/deepmine/meta-ad-library-scraper)
- **Verified Pricing (December 8, 2026):** $0.55 Free / $0.34 Business per 1,000 ads ($0 start fee)

---

## Creator Portal Title

Find long-running Facebook and Instagram ads in your niche daily

## Creator Portal Tags

`meta-ads`, `facebook-ads`, `ad-library`, `ecommerce`, `marketing`, `apify`, `google-sheets`, `slack`

## Creator Portal Description (Ready to Paste)

Automate daily competitive ad research across the Meta Ad Library. This workflow pulls active Facebook and Instagram ads for your niche keywords or target advertisers, flags likely winning creatives (ads running 30+ days or scaling across 5+ active variants), logs every creative to Google Sheets, and posts a concise daily briefing to Slack.

### Who this template is for

- DTC media buyers and performance marketing agencies hunting proven angles, hooks, and landing pages.
- E-commerce brands monitoring competitor promotions and fresh ad launches each morning.
- Creative strategists building a searchable swipe file in Google Sheets without manual Ad Library browsing.

### Key workflow features

- **Winner & freshness tagging:** Automatically marks ads as `likely_winner` (`days_active >= 30` or `variants >= 5`) and `new_this_week` (`days_active <= 7`).
- **Complete creative metadata:** Captures page name, headline, copy snippet, CTA text, ad format, platforms, landing page URL, start date, active days, and direct Ad Library link.
- **Built-in cost control:** `maxTotalChargeUsd=0.50` caps each daily run ($0.55/1k Free, $0.34/1k Business on Apify as of December 8, 2026; $0 start fee).
- **Drop-in Ad Library URLs:** You can search by `searchQueries`, track brand pages via `advertisers`, or paste Meta Ad Library search URLs directly into `startUrls`.

## Setup Instructions

1. **Create an Apify credential:** Add an **HTTP Bearer Auth** credential named `Apify API token` in n8n and select it on **Start Actor**, **Get Run Status**, and **Read Dataset**.
2. **Choose your niche or brands:** Open **Start Actor** and replace `"REPLACE_with_your_category e.g. protein powder"` inside `searchQueries` (and optionally adjust `country`, `activeStatus`, or `maxAdsPerQuery`).
3. **Connect Google Sheets:** Open **Upsert Ads in Google Sheets**, attach your Google Sheets credential, replace `REPLACE_WITH_SPREADSHEET_ID`, and create a tab named `Meta Ads`.
4. **Connect Slack:** Open **Post Ads Digest to Slack**, attach your Slack credential, and replace `REPLACE_WITH_CHANNEL_ID` with your Slack channel ID.
5. **Test and activate:** Trigger **Run Manually** to inspect your first swipe file rows, then enable the daily 09:00 UTC schedule.

*Note: This template uses the public `deepmine/meta-ad-library-scraper` Actor published by Preternix on the Apify Store.*
