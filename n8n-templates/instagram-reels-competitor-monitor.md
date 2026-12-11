# n8n Creator Portal Pack: Instagram Reels Competitor Monitor

- **Workflow JSON:** [`instagram-reels-competitor-monitor.json`](./instagram-reels-competitor-monitor.json)
- **Apify Actor:** [`deepmine/instagram-reels-scraper`](https://apify.com/deepmine/instagram-reels-scraper)
- **Verified Pricing (December 11, 2026):** $0.69 Free / $0.39 Business per 1,000 reels ($0 start fee)

---

## Creator Portal Title

Track competitor Instagram Reels and flag breakouts in Slack

## Creator Portal Tags

`instagram`, `instagram-reels`, `social-media`, `competitor-analysis`, `apify`, `google-sheets`, `slack`

## Creator Portal Description (Ready to Paste)

Monitor competitor Instagram accounts daily, calculate each creator's median Reel performance, log every Reel into Google Sheets, and send a clean Slack digest whenever a Reel hits 2x or more of that creator's median plays.

Instead of scrolling competitor feeds manually or chasing raw view counts that skew toward huge accounts, this template normalizes performance against each creator's own baseline so your creative team spots breakout hooks and audio trends early.

### Who this template is for

- Social media and UGC agencies tracking client competitors across dozens of accounts.
- Brand creative teams sourcing proven short-form hooks, captions, and audio tracks.
- Creator managers monitoring client growth and breakout posts automatically.

### Key workflow features

- **Breakout detection:** Computes each creator's median plays and flags any Reel at `>= 2x` median (`vs_creator_median` and `breakout` columns).
- **Zero login required:** Reads public Reels via `deepmine/instagram-reels-scraper` with no Instagram cookies or account risk.
- **Strict budget guard:** `maxTotalChargeUsd=0.50` caps spend per daily run ($0.69/1k Free, $0.39/1k Business on Apify as of December 11, 2026; $0 start fee).
- **Drop-in compatibility:** Already using `username` and `resultsLimit` payloads from another Reels Actor? Those keys are also accepted as-is.

## Setup Instructions

1. **Create an Apify credential:** Add an **HTTP Bearer Auth** credential named `Apify API token` in n8n and select it on **Start Actor**, **Get Run Status**, and **Read Dataset**.
2. **Add competitor handles:** Open **Start Actor** and replace `REPLACE_competitor_one`, `REPLACE_competitor_two`, and `REPLACE_competitor_three` inside `profiles` with public Instagram handles.
3. **Connect Google Sheets:** Open **Upsert Reels in Google Sheets**, attach your Google Sheets credential, replace `REPLACE_WITH_SPREADSHEET_ID`, and create a tab named `Competitor Reels`.
4. **Connect Slack:** Open **Post Breakouts to Slack**, select your Slack credential, and replace `REPLACE_WITH_CHANNEL_ID` with your target Slack channel ID.
5. **Test and activate:** Run once via **Run Manually** to populate your sheet, then enable the daily 08:00 UTC schedule.

*Note: This template uses the public `deepmine/instagram-reels-scraper` Actor published by Preternix on the Apify Store.*
