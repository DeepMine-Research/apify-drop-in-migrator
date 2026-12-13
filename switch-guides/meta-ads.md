# Meta Ads: switch from apify/facebook-ads-scraper or curious_coder/facebook-ads-library-scraper to deepmine/meta-ad-library

List prices on Apify Store, checked December 13, 2026 (UTC). Every row compares the same Apify plan on both sides. Prices are per 1,000 ads. deepmine/meta-ad-library has no start fee. Curious Coder adds a start fee of $0.00005 per GB of run memory; it is left out below.

## 1. Price, same plan to same plan

**Against apify/facebook-ads-scraper (per ad):**

| Plan | deepmine/meta-ad-library | apify/facebook-ads-scraper | Lower by |
|---|---:|---:|---:|
| Free | **$0.13** | $5.80 | 44.6x |
| Starter | **$0.13** | $5.00 | 38.5x |
| Scale | **$0.11** | $4.20 | 38.2x |
| Business | **$0.10** | $3.40 | 34.0x |

**Against curious_coder/facebook-ads-library-scraper (per ad, same price on every plan):**

| Plan | deepmine/meta-ad-library | curious_coder/facebook-ads-library-scraper | Lower by |
|---|---:|---:|---:|
| Free | **$0.13** | $0.75 | 5.8x |
| Starter | **$0.13** | $0.75 | 5.8x |
| Scale | **$0.11** | $0.75 | 6.8x |
| Business | **$0.10** | $0.75 | 7.5x |

**At 1,000,000 ads a month on Business:** Apify's Facebook Ads Library Scraper $3,400, Curious Coder $750, deepmine $100.

Apify's Facebook Ads Library Scraper also sells an "E-commerce enrichment" add-on at $5.70 / $3.20 / $2.80 / $2.40 per 1,000 ad URLs (Free / Starter / Scale / Business). deepmine's landing-page enrichment is included in the ad price, but it returns different data (see section 3), so compare it on the fields you need.

## 2. The one-line switch

```diff
-run = client.actor("apify/facebook-ads-scraper").call(run_input=run_input)
+run = client.actor("deepmine/meta-ad-library").call(run_input=run_input)
```

```diff
-run = client.actor("curious_coder/facebook-ads-library-scraper").call(run_input=run_input)
+run = client.actor("deepmine/meta-ad-library").call(run_input=run_input)
```

Keep your input JSON. The live code reads both Actors' input names:

- **From apify/facebook-ads-scraper:** `startUrls`, `resultsLimit`, `activeStatus`, `isDetailsPerAd`, `includeAboutPage`, `onlyTotal`, `onlyAdsNewerThan`, `onlyAdsOlderThan`, `sorting`, `enrichWithEcommerceData`. All 10 of its input names.
- **From curious_coder/facebook-ads-library-scraper:** `urls`, `count`, `limitPerSource`, `scrapeAdDetails`, `scrapePageAds.activeStatus`, `scrapePageAds.countryCode`, `scrapePageAds.period`, `scrapePageAds.sortBy`, `proxy`, `runTag`. All 10 of its input names.

Saved inputs from Automation Lab, JMLP, Igolaizola and Memo23 Ad Library Actors also run unchanged after the Actor ID swap. A run-total limit from another tool (`count`, `maxItems`, `maxResults`, `maxAds`) is split across your searches, so a switched run never delivers or charges for more ads than you asked for.

Ad Library search links, Facebook page links and Instagram profile links all work as start URLs. The free [apify-drop-in-migrator](../README.md) prints the translated input if you prefer the new names:

```bash
node migrate.mjs curious_coder/facebook-ads-library-scraper '{"urls":[{"url":"https://www.facebook.com/ads/library/?active_status=active&ad_type=all&country=US&q=protein%20powder"}],"count":100}'
```

Rows keep the raw Ad Library names many pipelines read (`adArchiveID`, `pageID`, `pageName`, `snapshot`, `startDate`, `endDate`, `isActive`, `publisherPlatform`, `collationId`, `collationCount`) next to clean ones (`adArchiveId`, `adLibraryUrl`, `adText`, `headline`, `ctaText`, `landingUrl`, `image`, `videoUrl`, `daysActive`, `platforms`).

## 3. Included in the ad price, $0 extra

- **Landing-page enrichment** (`enrichStores`, or Apify's `enrichWithEcommerceData` name): store platform, currency, tracking tools, public contact emails and social links, checked once per domain per run. It does not return product prices.
- **Ad details** (`includeAdDetails`): advertiser verification, Instagram account and followers, and for ads shown in the EU or UK, reach, reach by country, targeted ages and gender, payer and beneficiary.
- **Only-new monitoring** (`onlyNewAds`): a scheduled search skips ads it already delivered, so a daily monitor pays only for new ads.
- **Advertiser page info and active ad counts** (`includeAboutPage`, `includeTotalActiveAds`).
- **Counts only** (`onlyTotal`): Meta's totals in the run summary, with no ad rows written or charged.
- **Filters:** several countries in one search, media type, ad category, ad language, platforms, exact phrase, and the Ad Library's own shown-on date range.

Runs default to 512 MB.

## 4. What it does not do

- Landing-page enrichment returns store and contact data, not product catalogs or prices.
- Reach and targeting detail exists only where Meta publishes it: ads shown in the EU or UK, plus spend and impression ranges for political and issue ads.
- The Ad Library is public data. Ads Meta hides from the public library cannot be read.

## 5. Check it yourself

- Store pages: [deepmine/meta-ad-library](https://apify.com/deepmine/meta-ad-library), [apify/facebook-ads-scraper](https://apify.com/apify/facebook-ads-scraper), [curious_coder/facebook-ads-library-scraper](https://apify.com/curious_coder/facebook-ads-library-scraper), Pricing tab.
- Use `deepmine/meta-ad-library`, not the older `deepmine/meta-ad-library-scraper` listing, which has different pricing.

---

[All switch guides](README.md) | [Live price table](price-table.md) | [Migrator](../README.md)
