# TikTok: switch from Clockworks or API Dojo to deepmine/tiktok-scraper and deepmine/tiktok-search-api

List prices on Apify Store, checked December 13, 2026 (UTC). Every row compares the same Apify plan on both sides. Prices are per 1,000 videos. Neither deepmine Actor has a start fee. clockworks/tiktok-scraper adds $0.001 per run; it is left out below. API Dojo has no start fee.

Use **deepmine/tiktok-scraper** as the drop-in for profiles, hashtags, video links and searches. Use **deepmine/tiktok-search-api** for keyword search at volume (related searches, one video per creator, plain-text captions).

## 1. Price, same plan to same plan

**deepmine/tiktok-scraper against clockworks, video only:**

| Plan | deepmine/tiktok-scraper | clockworks/tiktok-scraper | Lower by |
|---|---:|---:|---:|
| Free | **$0.25** | $3.70 | 14.8x |
| Starter | **$0.25** | $3.00 | 12.0x |
| Scale | **$0.22** | $2.30 | 10.5x |
| Business | **$0.19** | $1.70 | 8.9x |

**The same, with a date filter.** clockworks adds its "Date filter" add-on per video; date filters are free here:

| Plan | deepmine/tiktok-scraper | clockworks/tiktok-scraper | Lower by |
|---|---:|---:|---:|
| Free | **$0.25** | $5.00 | 20.0x |
| Starter | **$0.25** | $4.00 | 16.0x |
| Scale | **$0.22** | $3.10 | 14.1x |
| Business | **$0.19** | $2.30 | 12.1x |

**deepmine/tiktok-search-api against clockworks, search video only:**

| Plan | deepmine/tiktok-search-api | clockworks/tiktok-scraper | Lower by |
|---|---:|---:|---:|
| Free | **$0.24** | $3.70 | 15.4x |
| Starter | **$0.24** | $3.00 | 12.5x |
| Scale | **$0.21** | $2.30 | 11.0x |
| Business | **$0.17** | $1.70 | 10.0x |

**The same, with search sorting.** clockworks adds its "Search video sorting" add-on per video; sorting is free here:

| Plan | deepmine/tiktok-search-api | clockworks/tiktok-scraper | Lower by |
|---|---:|---:|---:|
| Free | **$0.24** | $5.00 | 20.8x |
| Starter | **$0.24** | $4.00 | 16.7x |
| Scale | **$0.21** | $3.10 | 14.8x |
| Business | **$0.17** | $2.30 | 13.5x |

Other clockworks add-ons, per 1,000 on Free / Starter / Scale / Business: popularity filter $1.30 / $1.00 / $0.80 / $0.60, scrape as in country $1.30 / $1.00 / $0.80 / $0.60, comments $1.25 / $1.00 / $0.75 / $0.50 per 1,000 comments. Each one stacks on the video price.

**At 1,000,000 videos a month on Business with a date filter:** clockworks $2,300, deepmine $190.

**Against API Dojo (apidojo/tiktok-scraper), per video.** API Dojo has one flat price with no add-ons:

| Plan | deepmine/tiktok-scraper | apidojo/tiktok-scraper | Lower by |
|---|---:|---:|---:|
| Free | **$0.25** | $0.30 | 1.2x |
| Starter | **$0.25** | $0.297 | 1.2x |
| Scale | **$0.22** | $0.294 | 1.3x |
| Business | **$0.19** | $0.291 | 1.5x |

**deepmine/tiktok-search-api against API Dojo, search video:**

| Plan | deepmine/tiktok-search-api | apidojo/tiktok-scraper | Lower by |
|---|---:|---:|---:|
| Free | **$0.24** | $0.30 | 1.2x |
| Starter | **$0.24** | $0.297 | 1.2x |
| Scale | **$0.21** | $0.294 | 1.4x |
| Business | **$0.17** | $0.291 | 1.7x |

**API Dojo's profile scraper (apidojo/tiktok-profile-scraper) against deepmine/tiktok-scraper:**

| Plan | deepmine/tiktok-scraper | apidojo/tiktok-profile-scraper | Lower by |
|---|---:|---:|---:|
| Free | **$0.25** | $0.30 | 1.2x |
| Starter | **$0.25** | $0.297 | 1.2x |
| Scale | **$0.22** | $0.294 | 1.3x |
| Business | **$0.19** | $0.291 | 1.5x |

## 2. The one-line switch

```diff
-run = client.actor("clockworks/tiktok-scraper").call(run_input=run_input)
+run = client.actor("deepmine/tiktok-scraper").call(run_input=run_input)
```

Keep your clockworks input JSON. These clockworks names are fields on the live deepmine input form: `profiles`, `hashtags`, `searchQueries`, `postURLs`, `resultsPerPage`, `profileScrapeSections`, `profileSorting`, `excludePinnedPosts`, `oldestPostDateUnified`, `newestPostDate`, `leastDiggs`, `mostDiggs`, `videoSearchSorting`, `videoSearchDateFilter`.

The rest of the clockworks form is read too: `commentsPerPost` and `topLevelCommentsPerPost` add up to 500 public comments per video, `proxyCountryCode` sets the Apify Proxy country, `downloadSubtitlesOptions` adds TikTok's own subtitle tracks, and switches for things this Actor does not do (listed in section 4) are accepted and named in the run log, so a saved task never fails on them.

**API Dojo inputs work the same way.** Change only the Actor ID:

| Replace this Actor ID | With | Inputs read as-is |
|---|---|---|
| `apidojo/tiktok-scraper` | `deepmine/tiktok-scraper` | `keywords`, `startUrls`, `sortType`, `dateRange`, `location`, `maxItems` |
| `apidojo/tiktok-scraper` (keyword search jobs) | `deepmine/tiktok-search-api` | `keywords`, `hashtags`, `startUrls`, `sortType`, `dateRange`, `resultsPerPage`, `maxItems` |
| `apidojo/tiktok-profile-scraper` | `deepmine/tiktok-scraper` | `usernames`, `maxPostsPerProfile`, `profileSorting`, `until`, `since`, `excludePinnedPosts` |
| `clockworks/tiktok-scraper` (keyword or creator search jobs) | `deepmine/tiktok-search-api` | `searchQueries`, `hashtags`, `resultsPerPage`, `videoSearchSorting`, `videoSearchDateFilter`, `searchSection` set to `/user`, `maxProfilesPerQuery` |

On API Dojo jobs, `maxItems` caps the whole run, so add `resultsPerPage` when every source must deliver. API Dojo jobs return deepmine rows. Custom JavaScript (`customMapFunction`) does not run here.

When your input uses clockworks names, every row also carries the clockworks output keys (`authorMeta`, `musicMeta`, `videoMeta`, `diggCount`, `playCount`, `webVideoUrl`, `createTimeISO` and more) next to this Actor's own fields.

The free [apify-drop-in-migrator](../README.md) prints the translated input if you prefer the new names:

```bash
node migrate.mjs clockworks/tiktok-scraper '{"hashtags":["booktok"],"resultsPerPage":50,"oldestPostDateUnified":"7 days","leastDiggs":1000}'
```

## 3. Included in the video price, $0 extra

| What you get | What clockworks charges for it (Starter / Business, per 1,000) |
|---|---|
| Date filters (posted after, posted before) | $1.00 / $0.60 per video |
| Like filters (minimum and maximum likes) | $1.00 / $0.60 per video |
| Search sorting (most recent, most views, most likes) | $1.00 / $0.60 per video |
| Proxy country | $1.00 / $0.60 per video |
| Up to 500 public comments per video, inside the video row | $1.00 / $0.50 per comment |

**deepmine/tiktok-search-api** adds, free: related searches when a keyword runs out (TikTok stops one search at about 140 videos), one video per creator or a per-creator cap, exact-hashtag matching, photo posts, and plain-text captions from TikTok's own caption files. Videos it leaves out are not charged.

Both default to 512 MB.

## 4. What it does not do

- No video, cover, avatar, music cover or slideshow file downloads.
- No follower or following lists, related videos or related search words.
- No AI video descriptions, AI summaries or audio transcription. Captions are TikTok's own tracks only.
- "Posted before" applies to profiles. Search results take a posted-within window instead.

## 5. Check it yourself

- Store pages: [deepmine/tiktok-scraper](https://apify.com/deepmine/tiktok-scraper), [deepmine/tiktok-search-api](https://apify.com/deepmine/tiktok-search-api), [clockworks/tiktok-scraper](https://apify.com/clockworks/tiktok-scraper), Pricing tab.
- clockworks sets a $0.50 minimum spending limit per run. Here a run can be capped at any amount with `maxTotalChargeUsd`.

---

[All switch guides](README.md) | [Live price table](price-table.md) | [Migrator](../README.md)
