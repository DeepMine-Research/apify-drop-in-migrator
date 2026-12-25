# Switch guides: move one Apify scraping job at a time

One guide per platform. Each one compares list prices on the same Apify plan and shows the one-line Actor ID change in Python, JavaScript and curl. You also get ready n8n, Make and MCP setups, a sample row, and a list of what the new Actor does not do.

Prices are public Apify Store list prices per 1,000 rows, checked December 24, 2026. Start fees are left out of every number, and no Actor in the "Switch to" column charges one.

| Platform | Switch from | Switch to | Starter / Business today | Starter / Business after |
|---|---|---|---:|---:|
| [Google Maps](google-maps.md) | `compass/crawler-google-places` | `deepmine/google-maps-scraper` | $3.00 / $1.50 | **$0.07 / $0.05** |
| [Instagram](instagram.md) | `apify/instagram-scraper` | `deepmine/instagram-scraper` | $2.30 / $1.50 | **$0.08 / $0.08** |
| [TikTok](tiktok.md) | `clockworks/tiktok-scraper` | `deepmine/tiktok-scraper` | $3.00 / $1.70 | **$0.17 / $0.15** |
| [YouTube](youtube.md) | `streamers/youtube-scraper` | `deepmine/youtube-scraper` | $3.00 / $2.40 | **$0.25 / $0.19** |
| [Facebook and Meta Ad Library](facebook-meta.md) | `apify/facebook-ads-scraper` | `deepmine/meta-ad-library` | $5.00 / $3.40 | **$0.13 / $0.10** |
| [Reddit](reddit.md) | `automation-lab/reddit-scraper` | `deepmine/reddit-scraper` | $1.00 / $0.60 | **$0.07 / $0.05** |
| [Amazon](amazon.md) | `junglee/Amazon-crawler` | `deepmine/amazon-scraper` | $4.00 / $3.00 | **$0.25 / $0.19** |
| [Indeed and LinkedIn jobs](jobs-linkedin-indeed.md) | `misceres/indeed-scraper` | `deepmine/indeed-jobs` | $5.00 / $3.00 | **$0.042 / $0.032** |
| [LinkedIn](linkedin.md) | `curious_coder/linkedin-jobs-scraper` | `deepmine/linkedin-jobs-search` | $1.00 / $1.00 | $0.055 / $0.049 |

The guides also cover the other Actors people switch from: Kai and Lukas Krivka for Google Maps, API Dojo for TikTok, YouTube and Instagram, Curious Coder for Meta ads, and Trudax, Harshmaur, Fatih Tahta and Apify for Reddit. Every price on all four plans is in the [live price table](price-table.md), with the pricing events each number is built from. Where another Actor lists lower, the table says so.

Speed tests against the most used Actors, wins and losses, are on the [comparison page](https://preternix.com/benchmarks/).

New on December 24, 2026: [19 price cuts and six more publishers](december-24-price-cuts.md), with the price changes other listings have scheduled.

## How to switch safely

1. Change the Actor ID in your code, task, n8n or Make flow. Most guides need nothing else, because the new Actor reads the input names you already use. The Indeed guide has a 4-field rename table, and API Dojo YouTube inputs need their `startUrls` links wrapped as objects (the migrator does it).
2. Prefer new names? Run `node migrate.mjs <old-actor-id> '<your input JSON>'` or `python3 migrate.py <old-actor-id> '<your input JSON>'` from [this repository](../README.md) to print the translated input and the REST call. Add `--target <deepmine Actor>` to pick another listed drop-in, for example `deepmine/tiktok-search-api` for a keyword search job.
3. Run both Actors once on the same small input with `maxTotalChargeUsd` set, and compare the columns your workflow reads before you switch production.

Prices change. Each Actor's Pricing tab on Apify Store has the current rates.
