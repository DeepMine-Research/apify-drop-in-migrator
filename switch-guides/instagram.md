# Instagram: switch from Apify's Instagram Actors or API Dojo to deepmine Instagram Actors

List prices on Apify Store, checked December 13, 2026 (UTC). Every row compares the same Apify plan on both sides. Prices are per 1,000 results. No deepmine Actor here has a start fee. Apify's Instagram Reel Scraper adds $0.001 per run; it is left out below.

## 1. Price, same plan to same plan

**deepmine/instagram-scraper against apify/instagram-scraper (posts, reels or comments):**

| Plan | deepmine/instagram-scraper | apify/instagram-scraper | Lower by |
|---|---:|---:|---:|
| Free | **$0.14** | $2.70 | 19.3x |
| Starter | **$0.12** | $2.30 | 19.2x |
| Scale | **$0.10** | $1.90 | 19.0x |
| Business | **$0.09** | $1.50 | 16.7x |

Profile **Details** rows (Content to scrape = Details) cost the same flat rate as every other row. There is no add-on event, so a Details row is $0.14 / $0.12 / $0.10 / $0.09 against Apify's $2.70 / $2.30 / $1.90 / $1.50.

**deepmine/instagram-profile-scraper against apify/instagram-profile-scraper (per profile):**

| Plan | deepmine/instagram-profile-scraper | apify/instagram-profile-scraper | Lower by |
|---|---:|---:|---:|
| Free | **$0.59** | $2.60 | 4.4x |
| Starter | **$0.59** | $2.30 | 3.9x |
| Scale | **$0.52** | $2.00 | 3.8x |
| Business | **$0.45** | $1.60 | 3.6x |

Apify's Profile Scraper also sells an "About account" add-on (date joined and account country) at $7.00 / $6.00 / $5.00 / $4.00 per 1,000 profiles.

**At 1,000,000 profiles a month on Business:** Apify's Profile Scraper $1,600, deepmine $450.

**deepmine/instagram-reels-search against apify/instagram-reel-scraper (per reel):**

| Plan | deepmine/instagram-reels-search | apify/instagram-reel-scraper | Lower by |
|---|---:|---:|---:|
| Free | **$0.65** | $2.60 | 4.0x |
| Starter | **$0.65** | $2.30 | 3.5x |
| Scale | **$0.55** | $1.40 | 2.5x |
| Business | **$0.49** | $1.00 | 2.0x |

Apify's Reel Scraper also charges per reel for transcripts ($41.00 / $27.00 per 1,000 on Starter / Business) and for video downloads. Transcripts and video links are free on deepmine/instagram-reels-search.

**deepmine/instagram-reels-search against apidojo/instagram-scraper (per reel).** Honest read: API Dojo lists lower per result.

| Plan | deepmine/instagram-reels-search | apidojo/instagram-scraper | Lower by |
|---|---:|---:|---:|
| Free | **$0.65** | $0.50 | none, other 23% lower |
| Starter | **$0.65** | $0.49 | none, other 25% lower |
| Scale | **$0.55** | $0.48 | none, other 13% lower |
| Business | **$0.49** | $0.47 | none, other 4% lower |

## 2. The one-line switch

```diff
-run = client.actor("apify/instagram-scraper").call(run_input=run_input)
+run = client.actor("deepmine/instagram-scraper").call(run_input=run_input)
```

```diff
-run = client.actor("apify/instagram-profile-scraper").call(run_input=run_input)
+run = client.actor("deepmine/instagram-profile-scraper").call(run_input=run_input)
```

- **apify/instagram-scraper:** all 8 of its input names are fields on the live deepmine form: `directUrls`, `resultsType`, `resultsLimit`, `onlyPostsNewerThan`, `search`, `searchType`, `searchLimit`, `addParentData`.
- **apify/instagram-reel-scraper, apify/instagram-scraper and apidojo/instagram-scraper to deepmine/instagram-reels-search:** swap the Actor ID and keep the JSON.

| Your current Actor | Fields read unchanged by deepmine/instagram-reels-search |
|---|---|
| `apify/instagram-reel-scraper` | `username` (profiles, profile links or reel links, one or many), `resultsLimit`, `onlyPostsNewerThan`, `skipPinnedPosts`, `includeTranscript` |
| `apify/instagram-scraper` | `directUrls`, `resultsLimit`, `onlyPostsNewerThan`, `search` with `searchType` hashtag or user, `resultsType` posts or reels |
| `apidojo/instagram-scraper` | `startUrls` (profile, reel, hashtag and search links), `keywords`, `resultsLimit`, `until`, `maxItems` |

deepmine/instagram-reels-search returns reels only. A request for comments, profile details, mentions, stories or a place search ends at $0 with a clear message, so you never pay for rows you did not ask for.

- **apify/instagram-profile-scraper:** `usernames` is the same field, and `includeAboutSection` is read. Rows include Apify's Profile Scraper key names by default (`includeCompatibilityKeys`).

The free [apify-drop-in-migrator](../README.md) checks and prints the input for both:

```bash
node migrate.mjs apify/instagram-scraper '{"directUrls":["https://www.instagram.com/natgeo/"],"resultsType":"posts","resultsLimit":50}'
```

## 3. Included at no extra charge

**deepmine/instagram-scraper:**

- Instagram's own speech transcript for public reels and videos (`includeTranscript`).
- Comment replies where Instagram shows them without login (`includeNestedComments`), and comments sorted newest or most liked.
- Usernames and hashtags as plain lists, skip pinned posts, and a run-wide result cap (`maxResults`).

**deepmine/instagram-profile-scraper:**

- Up to 12 latest posts and 12 latest reels per profile, with reel views and average and median views.
- Engagement stats: post counts, average likes and comments, engagement rate, last post date.
- Bio, links, category, account type, public contact fields, highlights and related profiles.
- Business contact details from the profile's linked website (`includeContactDetails`).
- Only delivered profiles are charged.

Both default to 512 MB.

## 4. What it does not do

- Both read public data without login. Profile and place searches return what Instagram shows to logged-out visitors, and replies appear only where Instagram shows them.
- deepmine/instagram-scraper uses datacenter requests.
- `includeAboutSection` adds an `about` field at no extra charge. It has not been compared field by field with Apify's paid "About account" add-on, so test it on your own profiles if you need date joined or country.
- The per-result price gap on Instagram (about 2x to 4x on the same plan) is smaller than on TikTok, Google Maps or Meta Ads, and API Dojo lists lower than deepmine/instagram-reels-search. Most of the gain is the extras in section 3.

## 5. Check it yourself

- Store pages: [deepmine/instagram-scraper](https://apify.com/deepmine/instagram-scraper), [deepmine/instagram-profile-scraper](https://apify.com/deepmine/instagram-profile-scraper), [apify/instagram-scraper](https://apify.com/apify/instagram-scraper), [apify/instagram-profile-scraper](https://apify.com/apify/instagram-profile-scraper), Pricing tab.
- Run 50 of the same profiles on both and compare the fields your workflow reads.

---

[All switch guides](README.md) | [Live price table](price-table.md) | [Migrator](../README.md)
