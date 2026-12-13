# Google Maps: switch from Compass, Kai or Lukas Krivka to deepmine/google-maps-scraper

List prices on Apify Store, checked December 13, 2026 (UTC). Every row compares the same Apify plan on both sides. Prices are per 1,000 places. deepmine/google-maps-scraper has no start fee. Compass, Kai and Lukas Krivka each add a start fee of $0.00005 per GB of run memory, which is left out below.

## 1. Price, same plan to same plan

**Place only (Compass "Scraped place" event):**

| Plan | deepmine/google-maps-scraper | compass/crawler-google-places | Lower by |
|---|---:|---:|---:|
| Free | **$0.07** | $4.00 | 57.1x |
| Starter | **$0.07** | $3.00 | 42.9x |
| Scale | **$0.06** | $2.00 | 33.3x |
| Business | **$0.05** | $1.50 | 30.0x |

**Place with details and website contacts (Compass place + "Additional place details scraped" + "Company contacts enrichment"):**

| Plan | deepmine/google-maps-scraper | compass/crawler-google-places | Lower by |
|---|---:|---:|---:|
| Free | **$0.07** | $8.00 | 114.3x |
| Starter | **$0.07** | $7.00 | 100.0x |
| Scale | **$0.06** | $5.00 | 83.3x |
| Business | **$0.05** | $3.60 | 72.0x |

**The same, plus one Compass filter (for example minimum rating or "with website"):**

| Plan | deepmine/google-maps-scraper | compass/crawler-google-places | Lower by |
|---|---:|---:|---:|
| Free | **$0.07** | $9.00 | 128.6x |
| Starter | **$0.07** | $8.00 | 114.3x |
| Scale | **$0.06** | $5.75 | 95.8x |
| Business | **$0.05** | $4.125 | 82.5x |

Compass charges each filter separately, per place: $1.00 per 1,000 places on Free and Starter, $0.75 on Scale, $0.525 on Business. Two filters cost twice that.

**Against Kai (kaix/google-maps-places-scraper), place only.** Kai is already low-cost; it adds $0.01 per 1,000 photos on top:

| Plan | deepmine/google-maps-scraper | kaix/google-maps-places-scraper | Lower by |
|---|---:|---:|---:|
| Free | **$0.07** | $0.08 | 1.1x |
| Starter | **$0.07** | $0.08 | 1.1x |
| Scale | **$0.06** | $0.06 | same price |
| Business | **$0.05** | $0.06 | 1.2x |

**Against Lukas Krivka (lukaskrivka/google-maps-with-contact-details), place with details and contacts:**

| Plan | deepmine/google-maps-scraper | lukaskrivka/google-maps-with-contact-details | Lower by |
|---|---:|---:|---:|
| Free | **$0.07** | $10.50 | 150.0x |
| Starter | **$0.07** | $8.00 | 114.3x |
| Scale | **$0.06** | $6.00 | 100.0x |
| Business | **$0.05** | $4.10 | 82.0x |

**At 100,000 places a month on Business, with details and contacts:** Compass $360, deepmine $5. That is $355 a month, or $4,260 a year.

## 2. The one-line switch

```diff
-run = client.actor("compass/crawler-google-places").call(run_input=run_input)
+run = client.actor("deepmine/google-maps-scraper").call(run_input=run_input)
```

Kai and Lukas Krivka inputs work the same way. Change only the Actor ID:

| Replace this Actor ID | Inputs read as-is |
|---|---|
| `compass/crawler-google-places` | `searchStringsArray`, `locationQuery`, `maxCrawledPlacesPerSearch`, `placeIds`, `maxReviews` and the rest of the Compass form (below) |
| `kaix/google-maps-places-scraper` | `query` or `searchTerms`, `location`, `maxResults`, `minRating`, `websiteFilter`, `includeContacts` |
| `lukaskrivka/google-maps-with-contact-details` | `searchStringsArray`, `locationQuery`, `startUrls`, `scrapeSocialMediaProfiles`, `verifyLeadsEnrichmentEmails` |

Kai's `searchTerms` replaces `query` and shares one `maxResults` limit across the run.

Keep your input JSON. These Compass input names are fields on the live deepmine input form: `searchStringsArray`, `locationQuery`, `maxCrawledPlacesPerSearch`, `scrapeContacts`, `scrapePlaceDetailPage`, `placeMinimumStars`, `website`, `skipClosedPlaces`, `searchMatching`, `categoryFilterWords`, `maxReviews`, `reviewsSort`, `reviewsStartDate`, `reviewsFilterString`, `reviewsOrigin`, `scrapeReviewsPersonalData`, `maxImages`, `startUrls`, `placeIds`, `countryCode`, `city`, `state`, `county`, `postalCode`, `customGeolocation`, `language`.

A full Compass Console export, with every Compass form field at its default, runs as-is: the live code is tested on one. Compass's leads add-on settings turn on the website contact scan, `verifyLeadsEnrichmentEmails` turns on a free email check (syntax and the domain's mail servers, no mail sent), `allPlacesNoSearchAction` runs an area sweep over the location you give (`locationQuery`, `city`, `countryCode` or `customGeolocation`), and Compass switches with nothing to change here (for example `scrapeTableReservationProvider`, because every row already carries reservation providers) are accepted without errors.

Prefer a translator? The free [apify-drop-in-migrator](../README.md) prints the new Actor ID, the input and the REST call:

```bash
node migrate.mjs compass/crawler-google-places '{"searchStringsArray":["dentist"],"locationQuery":"Austin, TX, USA","maxCrawledPlacesPerSearch":50,"scrapeContacts":true}'
```

Columns you probably read keep their Compass names: `title`, `placeId`, `categoryName`, `address`, `city`, `state`, `countryCode`, `phone`, `website`, `totalScore`, `reviewsCount`, `url`, `permanentlyClosed`, `emails`, `phones`, `facebooks`, `instagrams`, `linkedIns`, `twitters`, `youtubes`, `tiktoks`. Rows also add `primaryEmail`, `allEmailsCsv`, `emailMxValid`, `facebookUrl`, `instagramUrl` and `linkedinUrl` for one-column CRM imports.

## 3. Included in the place price, $0 extra

| What you get | What Compass charges for it (Starter / Business, per 1,000) |
|---|---|
| Full place details: Popular Times, live busyness, star breakdown, owner description, menus, related places | $2.00 / $1.05 ("Additional place details scraped") |
| Emails, phones and social profiles from each business's own website | $2.00 / $1.05 ("Company contacts enrichment") |
| Filters: minimum rating, with or without website, skip closed places, name match, categories | $1.00 / $0.525 per filter |
| Up to 15 reviews and 100 photos per place | $0.50 / $0.26 per 1,000 reviews, and again per 1,000 images |

Places your filters leave out are not charged. Runs default to 512 MB.

## 4. What it does not do

- No purchased B2B contact database. Compass's "Business leads enrichment" sells named employees with job titles and work emails. Here, leads are the people, emails and links the business's own website shows.
- No AI competitor analysis, and no "order online" provider links.
- Email checks here cover syntax and the domain's mail servers. Compass's paid email verification ($4.00 / $2.00 per 1,000) goes further and labels each address valid, invalid or disposable.
- Social links are included. Follower counts and profile details from each social page (Compass's social profile enrichment) are not part of the standard place row.

## 5. Check it yourself

- Store pages: [deepmine/google-maps-scraper](https://apify.com/deepmine/google-maps-scraper) and [compass/crawler-google-places](https://apify.com/compass/crawler-google-places), Pricing tab.
- Run both on the same 50 places with `maxTotalChargeUsd` set, then compare the columns your workflow reads.

---

[All switch guides](README.md) | [Live price table](price-table.md) | [Migrator](../README.md)
