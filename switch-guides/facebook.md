# Facebook: switch from apify/facebook-posts-scraper to deepmine/facebook-scraper or deepmine/facebook-posts-scraper

List prices on Apify Store, checked December 13, 2026 (UTC). Every row compares the same Apify plan on both sides. Prices are per 1,000 posts. Neither deepmine Actor has a start fee. apify/facebook-posts-scraper adds $0.001 per run; it is left out below.

Both deepmine Actors read public Facebook pages with no login and no cookies.

## 1. Price, same plan to same plan

**deepmine/facebook-scraper against apify/facebook-posts-scraper, post only:**

| Plan | deepmine/facebook-scraper | apify/facebook-posts-scraper | Lower by |
|---|---:|---:|---:|
| Free | **$0.99** | $5.00 | 5.1x |
| Starter | **$0.99** | $4.00 | 4.0x |
| Scale | **$0.89** | $2.50 | 2.8x |
| Business | **$0.69** | $2.00 | 2.9x |

**The same, with a date filter.** Apify's Posts Scraper adds its "Filter applied" add-on per post; date filters are free here:

| Plan | deepmine/facebook-scraper | apify/facebook-posts-scraper | Lower by |
|---|---:|---:|---:|
| Free | **$0.99** | $7.00 | 7.1x |
| Starter | **$0.99** | $5.00 | 5.1x |
| Scale | **$0.89** | $3.30 | 3.7x |
| Business | **$0.69** | $2.60 | 3.8x |

**deepmine/facebook-posts-scraper against apify/facebook-posts-scraper, post only:**

| Plan | deepmine/facebook-posts-scraper | apify/facebook-posts-scraper | Lower by |
|---|---:|---:|---:|
| Free | **$0.89** | $5.00 | 5.6x |
| Starter | **$0.69** | $4.00 | 5.8x |
| Scale | **$0.59** | $2.50 | 4.2x |
| Business | **$0.49** | $2.00 | 4.1x |

Comments are their own event on both deepmine Actors: $0.24 per 1,000 comments on every plan, only when you turn comments on.

**At 100,000 posts a month on Business with a date filter:** Apify's Posts Scraper $260, deepmine/facebook-scraper $69, deepmine/facebook-posts-scraper $49.

## 2. The one-line switch

```diff
-run = client.actor("apify/facebook-posts-scraper").call(run_input=run_input)
+run = client.actor("deepmine/facebook-scraper").call(run_input=run_input)
```

Keep your input JSON. Every field of the apify/facebook-posts-scraper form has the same name on deepmine/facebook-scraper: `startUrls`, `resultsLimit`, `captionText`, `onlyPostsNewerThan` and `onlyPostsOlderThan`, with the same date formats (`2026-01-31`, an ISO time, or `3 months`).

Turn on `apifyCompatible` to shape rows like apify/facebook-posts-scraper (`topComments` and `collaborators` as objects, and empty fields left out), so code written for those rows keeps working. The free [apify-drop-in-migrator](../README.md) sets it for you and prints the input:

```bash
node migrate.mjs apify/facebook-posts-scraper '{"startUrls":[{"url":"https://www.facebook.com/nasa"}],"resultsLimit":50,"onlyPostsNewerThan":"30 days"}' --target deepmine/facebook-scraper
```

Leave out `--target` to get deepmine/facebook-posts-scraper, the lower per-post price.

## 3. Included at no extra charge

**deepmine/facebook-scraper:**

- Reactions by type on every post (like, love, care, haha, wow, sad, angry), plus comment, share and video view counts.
- Date filters, which stop reading a page once its posts are older than your window.
- Video captions as plain text (`captionText`) and a direct video link on video and reel rows.
- Keyword search of public posts, sorted by top or recent, and a tagged-place filter.

Runs default to 512 MB.

## 4. What it does not do

- Public pages and posts only. Private groups, private profiles and anything behind a login are not read.
- Comments and replies are an opt-in event ($0.24 per 1,000 comments), not part of the post price.
- deepmine/facebook-scraper reads a page's recent posts on a rolling window. For a deep history of one page, test your oldest date first.

## 5. Check it yourself

- Store pages: [deepmine/facebook-scraper](https://apify.com/deepmine/facebook-scraper), [deepmine/facebook-posts-scraper](https://apify.com/deepmine/facebook-posts-scraper), [apify/facebook-posts-scraper](https://apify.com/apify/facebook-posts-scraper), Pricing tab.
- Run one page on both with `maxTotalChargeUsd` set and compare the post IDs and columns you read.

---

[All switch guides](README.md) | [Live price table](price-table.md) | [Migrator](../README.md)
