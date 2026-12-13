# Switch guides: move your Apify scraping jobs to deepmine Actors

One guide per market. Each one shows the list price on the same Apify plan on both sides (Free, Starter, Scale and Business), the one-line Actor ID switch, the input names that keep working, what is included at no extra charge, and what the deepmine Actor does not do. Prices are public Apify Store list prices per 1,000 results, checked December 13, 2026 (UTC). Start fees are left out of every number, and no deepmine Actor charges one.

| Switch from | Switch to | Guide | Lower by, Starter / Business |
|---|---|---|---|
| `compass/crawler-google-places`, `kaix/google-maps-places-scraper`, `lukaskrivka/google-maps-with-contact-details` | `deepmine/google-maps-scraper` | [Google Maps](google-maps.md) | Compass 42.9x / 30x (100x / 72x with details and contacts); Kai 1.1x / 1.2x; Lukas Krivka 114.3x / 82x |
| `apify/facebook-ads-scraper`, `curious_coder/facebook-ads-library-scraper` | `deepmine/meta-ad-library` | [Meta Ads](meta-ads.md) | 38.5x / 34x; 5.8x / 7.5x |
| `apify/facebook-posts-scraper` | `deepmine/facebook-scraper`, `deepmine/facebook-posts-scraper` | [Facebook](facebook.md) | 4x / 2.9x; 5.8x / 4.1x |
| `curious_coder/linkedin-jobs-scraper`, `valig/linkedin-jobs-scraper`, `kaix/linkedin-jobs-scraper` | `deepmine/linkedin-jobs-search` | [LinkedIn and Indeed jobs](jobs-linkedin-indeed.md) | 10x / 10.5x; 3.6x / 2.9x; Kai lists lower |
| `valig/indeed-jobs-scraper`, `misceres/indeed-scraper` | `deepmine/indeed-jobs` | [LinkedIn and Indeed jobs](jobs-linkedin-indeed.md) | 2.1x / 2.2x; 119x / 93.8x |
| `clockworks/tiktok-scraper`, `apidojo/tiktok-scraper`, `apidojo/tiktok-profile-scraper` | `deepmine/tiktok-scraper`, `deepmine/tiktok-search-api` | [TikTok](tiktok.md) | Clockworks 12x / 8.9x (16x / 12.1x with a date filter); API Dojo 1.2x / 1.5x |
| `apify/instagram-scraper`, `apify/instagram-profile-scraper`, `apify/instagram-reel-scraper`, `apidojo/instagram-scraper` | `deepmine/instagram-scraper`, `deepmine/instagram-profile-scraper`, `deepmine/instagram-reels-search` | [Instagram](instagram.md) | 2.3x / 2.2x; 3.9x / 3.6x; reels 3.5x / 2x; API Dojo lists lower |
| `automation-lab/reddit-scraper`, `trudax/reddit-scraper-lite`, `harshmaur/reddit-scraper`, `fatihtahta/reddit-scraper-search-fast`, `apify/reddit-scraper`, `trudax/reddit-scraper` | `deepmine/reddit-scraper`, `deepmine/subreddit-scraper` | [Reddit](reddit.md) | 1.4x to 50x, see the guide |
| `streamers/youtube-scraper`, `apidojo/youtube-scraper`, `streamers/youtube-comments-scraper` | `deepmine/youtube-scraper`, `deepmine/youtube-comments-scraper` | [YouTube](youtube.md) | Streamers 12x / 12.6x; API Dojo 2x / 2.6x; comments 15x / 15x |

Every number, on all four plans, is in the [live price table](price-table.md), along with the pricing events each one is built from. "Lower by" is the other Actor's price divided by the deepmine price on the same plan. Where another Actor lists lower, the table says so.

## How to switch safely

1. Change the Actor ID in your code, task, n8n or Make flow. Most guides need nothing else, because the deepmine Actor reads the input names you already use. The Indeed guide has a 4-field rename table, and API Dojo YouTube inputs need their `startUrls` links wrapped as objects (the migrator does it).
2. Prefer new names? Run `node migrate.mjs <old-actor-id> '<your input JSON>'` or `python3 migrate.py <old-actor-id> '<your input JSON>'` from [this repository](../README.md) to print the translated input and the REST call. Add `--target <deepmine Actor>` to pick another listed drop-in, for example `deepmine/tiktok-search-api` for a keyword search job.
3. Run both Actors once on the same small input with `maxTotalChargeUsd` set, and compare the columns your workflow reads before you switch production.

Prices change. Each Actor's Pricing tab on Apify Store has the current rates.
