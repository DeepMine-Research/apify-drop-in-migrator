# Jobs (no login): switch LinkedIn and Indeed job feeds to deepmine/linkedin-jobs-search and deepmine/indeed-jobs

List prices on Apify Store, checked December 11, 2026 (UTC). Every row compares the same Apify plan on both sides. Prices are per 1,000 jobs. Neither deepmine Actor has a start fee. Start fees of the other Actors are left out of the tables and covered in section 1.

Both deepmine Actors read public job listings. No LinkedIn or Indeed account, cookies or login.

## 1. Price, same plan to same plan

**LinkedIn, against curious_coder/linkedin-jobs-scraper.** The deepmine price includes job page details (description, job type, seniority, pay range, benefits, job poster), which are on by default and cost $0.05 per 1,000 on every plan:

| Plan | deepmine/linkedin-jobs-search | curious_coder/linkedin-jobs-scraper | Lower by |
|---|---:|---:|---:|
| Free | **$0.40** | $2.00 | 5.0x |
| Starter | **$0.33** | $1.00 | 3.0x |
| Scale | **$0.28** | $1.00 | 3.6x |
| Business | **$0.24** | $1.00 | 4.2x |

Curious Coder's result also carries company details. With deepmine company details turned on as well (another $0.05 per 1,000), deepmine is $0.45 / $0.38 / $0.33 / $0.29, still 4.4x / 2.6x / 3.0x / 3.4x lower than Curious Coder's $2.00 / $1.00 / $1.00 / $1.00.

**LinkedIn, against valig/linkedin-jobs-scraper.** Honest read: the per-job price is about the same.

| Plan | deepmine/linkedin-jobs-search | valig/linkedin-jobs-scraper | Lower by |
|---|---:|---:|---:|
| Free | **$0.40** | $0.40 | same price |
| Starter | **$0.33** | $0.36 | 1.1x |
| Scale | **$0.28** | $0.32 | 1.1x |
| Business | **$0.24** | $0.28 | 1.2x |

With job details turned off (`includeDetails: false`, list-page data only), deepmine is $0.35 / $0.28 / $0.23 / $0.19:

| Plan | deepmine/linkedin-jobs-search | valig/linkedin-jobs-scraper | Lower by |
|---|---:|---:|---:|
| Free | **$0.35** | $0.40 | 1.1x |
| Starter | **$0.28** | $0.36 | 1.3x |
| Scale | **$0.23** | $0.32 | 1.4x |
| Business | **$0.19** | $0.28 | 1.5x |

valig also charges a start fee of $0.001 / $0.0009 / $0.0008 / $0.0007 per GB of run memory, and its runs default to 1 GB. On small scheduled runs that fee shows: a 20-job run on Starter costs $0.0081 there and $0.0066 here, with details.

**Indeed, against valig/indeed-jobs-scraper (plus its start fee, as above):**

| Plan | deepmine/indeed-jobs | valig/indeed-jobs-scraper | Lower by |
|---|---:|---:|---:|
| Free | **$0.045** | $0.10 | 2.2x |
| Starter | **$0.042** | $0.09 | 2.1x |
| Scale | **$0.037** | $0.08 | 2.2x |
| Business | **$0.032** | $0.07 | 2.2x |

**Indeed, against misceres/indeed-scraper:**

| Plan | deepmine/indeed-jobs | misceres/indeed-scraper | Lower by |
|---|---:|---:|---:|
| Free | **$0.045** | $6.00 | 133.3x |
| Starter | **$0.042** | $5.00 | 119.0x |
| Scale | **$0.037** | $4.00 | 108.1x |
| Business | **$0.032** | $3.00 | 93.8x |

**At 100,000 Indeed jobs a month on Business:** misceres $300, valig $7 plus start fees, deepmine $3.20.

## 2. The switch

**LinkedIn: one line.** The live code reads the input names of both LinkedIn Actors:

```diff
-run = client.actor("curious_coder/linkedin-jobs-scraper").call(run_input=run_input)
+run = client.actor("deepmine/linkedin-jobs-search").call(run_input=run_input)
```

- **From curious_coder/linkedin-jobs-scraper:** `urls` (LinkedIn search links), `count`, `limitPerSource`, `datePosted`, `companyIds`, `scrapeCompany`, `keywords`, `location`, `geoId`, `distance`, `under10Applicants`. `splitByLocation`, `splitCountry` and `autoConvertToAiSearch` are accepted.
- **From valig/linkedin-jobs-scraper:** `keywords`, `location`, `limit`, `datePosted`, `companyId`, `companyName`, `titleInclude`, `titleExclude`, `skipJobId`, `easyApply`, `under10Applicants`, `urlParam`. `urlPath` is accepted.

The free [apify-drop-in-migrator](../README.md) prints the new names if you prefer them:

```bash
node migrate.mjs curious_coder/linkedin-jobs-scraper '{"urls":["https://www.linkedin.com/jobs/search/?keywords=data%20engineer&location=United%20States&f_TPR=r86400"],"count":100}'
```

**Indeed: rename four fields.** deepmine/indeed-jobs does not read other Indeed Actors' input names, so map them once:

| Your current input | deepmine/indeed-jobs |
|---|---|
| valig `title` or misceres `position` | `keywords` (a list: each keyword is its own search) |
| valig `limit` or misceres `maxItemsPerSearch` | `maxResults` (per keyword) |
| valig `datePosted` `1`, `3`, `7`, `14` | `postedWithin` `past24Hours`, `past3Days`, `pastWeek`, `past2Weeks` |
| valig `country` `us`, `uk` | `country` `US`, `GB` (upper case) |
| `location` `remote` | leave `location` empty and set `workplace` to `remote` |
| misceres `parseCompanyDetails` | not needed: company name, rating, size, revenue and website are in every row |

## 3. Included at no extra charge

**deepmine/linkedin-jobs-search** (form fields on the live input):

- Searches past LinkedIn's 1,000-result limit by reading time window after time window, when you set a posted-within period.
- Several job titles times several locations in one run, with a job found twice delivered once (`moreKeywords`, `moreLocations`).
- Job-page filters: job type, experience level, remote, hybrid or on-site, industries, only jobs that show pay, only jobs that name a job poster, leave out staffing agencies, leave out companies, title must or must not include.
- Only-new runs: `skipJobIds` skips jobs you already have, and skipped jobs are not charged.
- Skill matching (`matchKeywords` adds matched skills and a match score), similar jobs, and description HTML.

**deepmine/indeed-jobs:** full description, salary range and period, job type, workplace, benefits, apply link and company details (rating, review count, size, revenue, website) in every row, for one job price. Large searches are read hour window by hour window, newest first.

Both default to 512 MB.

## 4. What it does not do

- LinkedIn per-job price is close to valig's. Switch from valig for the filters, multi-search runs and only-new runs, not for price alone.
- Company details on LinkedIn are an add-on here ($0.05 per 1,000 on every plan), off by default.
- deepmine/indeed-jobs covers 27 Indeed country sites (US, GB, CA, AU, IE, NZ, IN, SG, PH, MY, ZA, AE, DE, AT, CH, FR, BE, NL, ES, IT, PT, PL, SE, MX, BR, AR, JP). valig/indeed-jobs-scraper lists more.
- deepmine/indeed-jobs takes keyword searches, not pasted Indeed URLs.

## 5. Check it yourself

- Store pages: [deepmine/linkedin-jobs-search](https://apify.com/deepmine/linkedin-jobs-search), [deepmine/indeed-jobs](https://apify.com/deepmine/indeed-jobs), [curious_coder/linkedin-jobs-scraper](https://apify.com/curious_coder/linkedin-jobs-scraper), [valig/linkedin-jobs-scraper](https://apify.com/valig/linkedin-jobs-scraper), [valig/indeed-jobs-scraper](https://apify.com/valig/indeed-jobs-scraper), [misceres/indeed-scraper](https://apify.com/misceres/indeed-scraper), Pricing tab.
- Compare one day of the same search on both, with `maxTotalChargeUsd` set.

---

[All switch guides](README.md) | [Live price table](price-table.md) | [Migrator](../README.md)
