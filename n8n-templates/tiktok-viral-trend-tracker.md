# n8n Creator Portal Pack: TikTok Viral Trend Tracker

- **Workflow JSON:** [`tiktok-viral-trend-tracker.json`](./tiktok-viral-trend-tracker.json)
- **Apify Actor:** [`deepmine/tiktok-scraper`](https://apify.com/deepmine/tiktok-scraper)
- **Verified Pricing (December 11, 2026):** $0.28 Free / $0.19 Business per 1,000 videos ($0 start fee; filters included)

---

## Creator Portal Title

Rank fastest-rising TikTok videos by hashtag every 6 hours

## Creator Portal Tags

`tiktok`, `trend-tracking`, `social-media`, `ecommerce`, `apify`, `google-sheets`, `slack`

## Creator Portal Description (Ready to Paste)

Spot viral TikTok videos while they are still climbing. Every 6 hours, this workflow pulls recent videos for your niche hashtags (or keywords and creator profiles), calculates plays per hour since posting and share rate, saves deduplicated rows to Google Sheets, and posts the top 10 fastest-rising videos to Slack.

### Who this template is for

- E-commerce brands and TikTok Shop teams tracking fast-moving product trends and sounds.
- Creator and social media agencies catching breakout formats before they peak.
- Consumer research teams monitoring niche hashtags across 6-hour windows.

### Key workflow features

- **Velocity ranking:** Computes `plays_per_hour` and `share_rate` for every video so rising clips from newer posts surface ahead of stale viral hits.
- **All-in-one TikTok targeting:** Accepts `hashtags`, `searchQueries`, `profiles`, and `startUrls` in a single run, with date and like filters included at $0 extra charge.
- **Strict spend control:** `maxTotalChargeUsd=0.50` caps every run ($0.28/1k Free, $0.19/1k Business on Apify as of December 11, 2026; $0 start fee).
- **Drop-in compatibility:** Existing payloads using `resultsPerPage`, `oldestPostDateUnified`, and `leastDiggs` also work directly on `deepmine/tiktok-scraper`.

## Setup Instructions

1. **Create an Apify credential:** Add an **HTTP Bearer Auth** credential named `Apify API token` in n8n and select it on **Start Actor**, **Get Run Status**, and **Read Dataset**.
2. **Add your hashtags:** Open **Start Actor** and replace `REPLACE_hashtag_one` and `REPLACE_hashtag_two` inside `hashtags` (without `#`), or switch to `searchQueries` or `profiles`.
3. **Connect Google Sheets:** Open **Upsert Videos in Google Sheets**, attach your Google Sheets credential, replace `REPLACE_WITH_SPREADSHEET_ID`, and create a tab named `TikTok Trends`.
4. **Connect Slack:** Open **Post Top 10 to Slack**, attach your Slack credential, and replace `REPLACE_WITH_CHANNEL_ID` with your Slack channel ID.
5. **Test and activate:** Run once via **Run Manually** to check velocity scores and Slack formatting, then enable the 6-hour schedule.

*Note: This template uses the public `deepmine/tiktok-scraper` Actor published by Preternix on the Apify Store.*
