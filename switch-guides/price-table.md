# Live Price Table: deepmine Actors vs the Actors people use today

List prices per 1,000 results on Apify Store, checked December 11, 2026 (UTC). Each row compares the same Apify plan on both sides: Free with Free, Starter with Starter, Scale with Scale, Business with Business. "Lower by" is the other Actor's price divided by the deepmine price on that plan.

Start fees are left out of every number. deepmine Actors have no start fee. Platinum and Diamond (enterprise) plans pay the deepmine Business rate.

| Market | What is counted | deepmine Actor, Free / Starter / Scale / Business | Other Actor, Free / Starter / Scale / Business | Lower by, Free / Starter / Scale / Business |
|---|---|---|---|---|
| Maps | base place | deepmine/google-maps-scraper: $0.09 / $0.07 / $0.06 / $0.05 | compass/crawler-google-places: $4.00 / $3.00 / $2.00 / $1.50 | 44.4x / 42.9x / 33.3x / 30.0x |
| Maps | place + details + contacts | deepmine/google-maps-scraper: $0.09 / $0.07 / $0.06 / $0.05 | compass/crawler-google-places: $8.00 / $7.00 / $5.00 / $3.60 | 88.9x / 100.0x / 83.3x / 72.0x |
| Maps | place + details + contacts + 1 filter | deepmine/google-maps-scraper: $0.09 / $0.07 / $0.06 / $0.05 | compass/crawler-google-places: $9.00 / $8.00 / $5.75 / $4.125 | 100.0x / 114.3x / 95.8x / 82.5x |
| Meta | ad | deepmine/meta-ad-library: $0.14 / $0.13 / $0.11 / $0.10 | apify/facebook-ads-scraper: $5.80 / $5.00 / $4.20 / $3.40 | 41.4x / 38.5x / 38.2x / 34.0x |
| Meta | ad | deepmine/meta-ad-library: $0.14 / $0.13 / $0.11 / $0.10 | curious_coder/facebook-ads-library-scraper: $0.75 / $0.75 / $0.75 / $0.75 | 5.4x / 5.8x / 6.8x / 7.5x |
| Jobs | job with details (our default) | deepmine/linkedin-jobs-search: $0.40 / $0.33 / $0.28 / $0.24 | curious_coder/linkedin-jobs-scraper: $2.00 / $1.00 / $1.00 / $1.00 | 5.0x / 3.0x / 3.6x / 4.2x |
| Jobs | job with details (our default) | deepmine/linkedin-jobs-search: $0.40 / $0.33 / $0.28 / $0.24 | valig/linkedin-jobs-scraper: $0.40 / $0.36 / $0.32 / $0.28 | same price / 1.1x / 1.1x / 1.2x |
| Jobs | job, details off | deepmine/linkedin-jobs-search: $0.35 / $0.28 / $0.23 / $0.19 | valig/linkedin-jobs-scraper: $0.40 / $0.36 / $0.32 / $0.28 | 1.1x / 1.3x / 1.4x / 1.5x |
| Jobs | Indeed job | deepmine/indeed-jobs: $0.045 / $0.042 / $0.037 / $0.032 | valig/indeed-jobs-scraper: $0.10 / $0.09 / $0.08 / $0.07 | 2.2x / 2.1x / 2.2x / 2.2x |
| Jobs | Indeed job | deepmine/indeed-jobs: $0.045 / $0.042 / $0.037 / $0.032 | misceres/indeed-scraper: $6.00 / $5.00 / $4.00 / $3.00 | 133.3x / 119.0x / 108.1x / 93.8x |
| Tiktok | video | deepmine/tiktok-scraper: $0.28 / $0.25 / $0.22 / $0.19 | clockworks/tiktok-scraper: $3.70 / $3.00 / $2.30 / $1.70 | 13.2x / 12.0x / 10.5x / 8.9x |
| Tiktok | video + date filter | deepmine/tiktok-scraper: $0.28 / $0.25 / $0.22 / $0.19 | clockworks/tiktok-scraper: $5.00 / $4.00 / $3.10 / $2.30 | 17.9x / 16.0x / 14.1x / 12.1x |
| Tiktok | search video | deepmine/tiktok-search-api: $0.25 / $0.24 / $0.21 / $0.17 | clockworks/tiktok-scraper: $3.70 / $3.00 / $2.30 / $1.70 | 14.8x / 12.5x / 11.0x / 10.0x |
| Tiktok | search video + sorting | deepmine/tiktok-search-api: $0.25 / $0.24 / $0.21 / $0.17 | clockworks/tiktok-scraper: $5.00 / $4.00 / $3.10 / $2.30 | 20.0x / 16.7x / 14.8x / 13.5x |
| Instagram | result | deepmine/instagram-scraper: $1.15 / $0.99 / $0.85 / $0.69 | apify/instagram-scraper: $2.70 / $2.30 / $1.90 / $1.50 | 2.3x / 2.3x / 2.2x / 2.2x |
| Instagram | profile | deepmine/instagram-profile-scraper: $1.09 / $0.99 / $0.89 / $0.49 | apify/instagram-profile-scraper: $2.60 / $2.30 / $2.00 / $1.60 | 2.4x / 2.3x / 2.2x / 3.3x |
| Reddit | post | deepmine/reddit-scraper: $0.09 / $0.07 / $0.06 / $0.05 | automation-lab/reddit-scraper: $1.15 / $1.00 / $0.78 / $0.60 | 12.8x / 14.3x / 13.0x / 12.0x |
| Reddit | comment | deepmine/reddit-scraper: $0.09 / $0.07 / $0.06 / $0.05 | automation-lab/reddit-scraper: $0.75 / $0.65 / $0.51 / $0.39 | 8.3x / 9.3x / 8.5x / 7.8x |
| Reddit | result | deepmine/reddit-scraper: $0.09 / $0.07 / $0.06 / $0.05 | trudax/reddit-scraper-lite: $1.80 / $1.53 / $1.27 / $1.00 | 20.0x / 21.9x / 21.2x / 20.0x |
| Reddit | result | deepmine/reddit-scraper: $0.09 / $0.07 / $0.06 / $0.05 | harshmaur/reddit-scraper: $2.00 / $1.80 / $1.60 / $1.50 | 22.2x / 25.7x / 26.7x / 30.0x |
| Reddit | result | deepmine/reddit-scraper: $0.09 / $0.07 / $0.06 / $0.05 | fatihtahta/reddit-scraper-search-fast: $1.49 / $1.39 / $1.29 / $1.19 | 16.6x / 19.9x / 21.5x / 23.8x |
| Reddit | result | deepmine/reddit-scraper: $0.09 / $0.07 / $0.06 / $0.05 | trudax/reddit-scraper: $0.10 / $0.10 / $0.10 / $0.10 | 1.1x / 1.4x / 1.7x / 2.0x |
| Reddit | post | deepmine/reddit-scraper: $0.09 / $0.07 / $0.06 / $0.05 | apify/reddit-scraper: $4.00 / $3.50 / $3.00 / $2.50 | 44.4x / 50.0x / 50.0x / 50.0x |
| Youtube | video | deepmine/youtube-scraper: $0.29 / $0.25 / $0.22 / $0.19 | streamers/youtube-scraper: $4.00 / $3.00 / $2.60 / $2.40 | 13.8x / 12.0x / 11.8x / 12.6x |
| Youtube | channel video + date filter | deepmine/youtube-scraper: $0.29 / $0.25 / $0.22 / $0.19 | streamers/youtube-scraper: $5.30 / $4.00 / $3.40 / $3.00 | 18.3x / 16.0x / 15.5x / 15.8x |
| Youtube | comment | deepmine/youtube-comments-scraper: $0.12 / $0.10 / $0.08 / $0.06 | streamers/youtube-comments-scraper: $2.00 / $1.50 / $1.20 / $0.90 | 16.7x / 15.0x / 15.0x / 15.0x |

## How each other-Actor number is built

Each price is the sum of the events that Actor charges for one result of that kind, from its live pricing on Apify Store:

- compass/crawler-google-places (base place): place-scraped. deepmine side: apify-default-dataset-item.
- compass/crawler-google-places (place + details + contacts): place-scraped, place-details-scraped, contact-details-scraped. deepmine side: apify-default-dataset-item.
- compass/crawler-google-places (place + details + contacts + 1 filter): place-scraped, place-details-scraped, contact-details-scraped, filter-applied. deepmine side: apify-default-dataset-item.
- apify/facebook-ads-scraper (ad): apify-default-dataset-item. deepmine side: apify-default-dataset-item.
- curious_coder/facebook-ads-library-scraper (ad): apify-default-dataset-item. deepmine side: apify-default-dataset-item.
- curious_coder/linkedin-jobs-scraper (job with details (our default)): apify-default-dataset-item. deepmine side: apify-default-dataset-item, job-details.
- valig/linkedin-jobs-scraper (job with details (our default)): apify-default-dataset-item. deepmine side: apify-default-dataset-item, job-details.
- valig/linkedin-jobs-scraper (job, details off): apify-default-dataset-item. deepmine side: apify-default-dataset-item.
- valig/indeed-jobs-scraper (Indeed job): apify-default-dataset-item. deepmine side: apify-default-dataset-item.
- misceres/indeed-scraper (Indeed job): result. deepmine side: apify-default-dataset-item.
- clockworks/tiktok-scraper (video): result. deepmine side: apify-default-dataset-item.
- clockworks/tiktok-scraper (video + date filter): result, filter-applied. deepmine side: apify-default-dataset-item.
- clockworks/tiktok-scraper (search video): result. deepmine side: apify-default-dataset-item.
- clockworks/tiktok-scraper (search video + sorting): result, mobile-filter-sorting-applied. deepmine side: apify-default-dataset-item.
- apify/instagram-scraper (result): result. deepmine side: apify-default-dataset-item.
- apify/instagram-profile-scraper (profile): profile. deepmine side: apify-default-dataset-item.
- automation-lab/reddit-scraper (post): post. deepmine side: apify-default-dataset-item.
- automation-lab/reddit-scraper (comment): comment. deepmine side: apify-default-dataset-item.
- trudax/reddit-scraper-lite (result): result. deepmine side: apify-default-dataset-item.
- harshmaur/reddit-scraper (result): result. deepmine side: apify-default-dataset-item.
- fatihtahta/reddit-scraper-search-fast (result): apify-default-dataset-item. deepmine side: apify-default-dataset-item.
- trudax/reddit-scraper (result): apify-default-dataset-item. deepmine side: apify-default-dataset-item.
- apify/reddit-scraper (post): post. deepmine side: apify-default-dataset-item.
- streamers/youtube-scraper (video): result. deepmine side: apify-default-dataset-item.
- streamers/youtube-scraper (channel video + date filter): result, date-filter. deepmine side: apify-default-dataset-item.
- streamers/youtube-comments-scraper (comment): result. deepmine side: apify-default-dataset-item.

Event names are the ones each Actor lists on its Pricing tab. `apify-default-dataset-item` is the standard per-result event. On deepmine/linkedin-jobs-search, `job-details` ($0.05 per 1,000 on every plan) is on by default, so the default job price includes it.

---

[All switch guides](README.md) | [Live price table](price-table.md) | [Migrator](../README.md)
