# n8n Creator Portal Pack: Google Maps B2B Lead Enricher

- **Workflow JSON:** [`google-maps-b2b-lead-enricher.json`](./google-maps-b2b-lead-enricher.json)
- **Apify Actor:** [`deepmine/google-maps-scraper`](https://apify.com/deepmine/google-maps-scraper)
- **Verified Pricing (December 11, 2026):** $0.09 Free / $0.05 Business per 1,000 places all-in ($0 start fee; website emails, socials, and filters included)

---

## Creator Portal Title

Find local B2B leads with emails from Google Maps into Google Sheets

## Creator Portal Tags

`google-maps`, `lead-generation`, `b2b-sales`, `apify`, `google-sheets`, `crm`, `local-seo`

## Creator Portal Description (Ready to Paste)

Build a fresh, scored B2B lead list from Google Maps every Monday and sync it straight into Google Sheets with zero duplicate rows.

This workflow starts an Apify run on `deepmine/google-maps-scraper`, polls safely until completion, enriches each business with website emails, phone numbers, and social profiles (LinkedIn, Facebook, Instagram), assigns a 0 to 100 lead quality score, and upserts clean rows into Google Sheets matched by `place_id`.

### Who this template is for

- Lead generation and outbound SDR agencies building local business prospect lists.
- Local SEO consultants auditing businesses by rating, review count, and website presence.
- Growth teams replacing manual copy-paste prospecting with a weekly CRM feed.

### Why this workflow stays predictable

- **Built-in spend cap:** `maxTotalChargeUsd=1.00` stops each run automatically at your budget ceiling.
- **All-in per-place pricing:** Website contact extraction (`scrapeContacts: true`) and filters (`website: "withWebsite"`, `skipClosedPlaces: true`) are included in the base rate ($0.09/1k Free, $0.05/1k Business on Apify as of December 11, 2026; $0 start fee).
- **Zero custom nodes:** Uses native n8n HTTP Request, Wait, IF, Code, and Google Sheets nodes so it imports cleanly into any current n8n instance.
- **Drop-in input format:** Existing Google Maps inputs (`searchStringsArray`, `locationQuery`, `maxCrawledPlacesPerSearch`) work without rewriting your JSON.

## Setup Instructions

1. **Create an Apify credential:** In n8n, create an **HTTP Bearer Auth** credential named `Apify API token` with your Apify personal API token. Attach it to the **Start Actor**, **Get Run Status**, and **Read Dataset** nodes.
2. **Set your target niche and city:** Open **Start Actor** and replace `"REPLACE_with_niche e.g. dentist"` inside `searchStringsArray` and update `locationQuery` (for example `"Austin, TX, USA"`).
3. **Connect Google Sheets:** Open **Upsert Leads in Google Sheets**, attach your Google Sheets OAuth2 credential, replace `REPLACE_WITH_SPREADSHEET_ID` with your Sheet ID, and ensure a tab named `Maps Leads` exists.
4. **Run a manual test:** Click **Run Manually** to pull your first batch and verify columns (`place_id`, `business_name`, `email`, `phone`, `website`, `rating`, `reviews`, `lead_score`).
5. **Activate the schedule:** Toggle the workflow active to refresh leads automatically every Monday at 07:00 UTC.

*Note: This template uses the public `deepmine/google-maps-scraper` Actor published by Preternix on the Apify Store.*
