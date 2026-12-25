# Switch from Curious Coder LinkedIn Jobs Scraper

Change the Actor ID from `curious_coder/linkedin-jobs-scraper` to `deepmine/linkedin-jobs-search` and keep your input. Prices are Apify Store list prices from December 24, 2026.

[Cost](#cost-per-100000-rows) | [Code](#change-one-line) | [n8n](#n8n) | [Make](#make) | [MCP](#mcp-for-claude-cursor-and-other-ai-tools) | [Output](#what-comes-back) | [Differences](#what-stays-and-what-changes)

## Cost per 100,000 rows

| Apify plan | `curious_coder/linkedin-jobs-scraper` | `deepmine/linkedin-jobs-search` |
|---|---:|---:|
| Starter | $100 | $5.50 |
| Scale | $100 | $5.20 |
| Business | $100 | $4.90 |

You pay per delivered row. There is no start fee, and Apify platform usage is not billed on top.

## Change one line

Your Apify account and token stay the same. The input below works on both Actors. The spend cap stops our run at $0.10.

**Python** (`pip install "apify-client>=2.5"`)

```python
import os
from decimal import Decimal

from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
# ACTOR = "curious_coder/linkedin-jobs-scraper"  # before
ACTOR = "deepmine/linkedin-jobs-search"

run_input = {
    "urls": [
        "https://www.linkedin.com/jobs/search/?keywords=data%20engineer&location=United%20States&f_TPR=r604800"
    ],
    "limitPerSource": 50,
    "scrapeCompany": True
}
run = client.actor(ACTOR).call(run_input=run_input, max_total_charge_usd=Decimal("0.10"))
if not isinstance(run, dict):  # apify-client 3 returns an object
    run = {"defaultDatasetId": run.default_dataset_id}
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
```

**JavaScript** (`npm install apify-client`, save as `switch.mjs`)

```javascript
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });
// const ACTOR = 'curious_coder/linkedin-jobs-scraper'; // before
const ACTOR = 'deepmine/linkedin-jobs-search';

const input = {
  "urls": [
    "https://www.linkedin.com/jobs/search/?keywords=data%20engineer&location=United%20States&f_TPR=r604800"
  ],
  "limitPerSource": 50,
  "scrapeCompany": true
};
const run = await client.actor(ACTOR).call(input, { maxTotalChargeUsd: 0.1 });
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items);
```

**curl** (waits up to 5 minutes, then prints the rows)

```bash
curl -sS -X POST "https://api.apify.com/v2/acts/deepmine~linkedin-jobs-search/run-sync-get-dataset-items?maxTotalChargeUsd=0.10" \
  -H "Authorization: Bearer $APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"urls": ["https://www.linkedin.com/jobs/search/?keywords=data%20engineer&location=United%20States&f_TPR=r604800"], "limitPerSource": 50, "scrapeCompany": true}'
```

For longer runs, start the Actor without waiting and read the dataset when it finishes. The permanent ID `0IXbIKrdAJaQ1rQVM` works anywhere the name does.

## n8n

Already using an HTTP Request node? Replace the Actor name in its URL. Starting fresh? Copy this node, click the n8n canvas and paste. Then pick a **Bearer Auth** credential that holds your Apify token.

```json
{
  "nodes": [
    {
      "parameters": {
        "method": "POST",
        "url": "https://api.apify.com/v2/acts/deepmine~linkedin-jobs-search/run-sync-get-dataset-items?timeout=240&maxTotalChargeUsd=0.10",
        "authentication": "genericCredentialType",
        "genericAuthType": "httpBearerAuth",
        "sendBody": true,
        "specifyBody": "json",
        "jsonBody": "{\"urls\": [\"https://www.linkedin.com/jobs/search/?keywords=data%20engineer&location=United%20States&f_TPR=r604800\"], \"limitPerSource\": 50, \"scrapeCompany\": true}",
        "options": {
          "timeout": 300000
        }
      },
      "name": "Get jobs",
      "type": "n8n-nodes-base.httpRequest",
      "typeVersion": 4.2,
      "position": [
        0,
        0
      ]
    }
  ],
  "connections": {}
}
```

Each row arrives as its own n8n item. For full workflows with Google Sheets and Slack, see the [n8n templates](https://github.com/Preternix/apify-n8n-templates).

## Make

Use the **HTTP: Make a request** module:

| Field | Value |
|---|---|
| URL | `https://api.apify.com/v2/acts/deepmine~linkedin-jobs-search/run-sync-get-dataset-items?timeout=280&maxTotalChargeUsd=0.10` |
| Method | POST |
| Headers | `Authorization` with the value `Bearer YOUR_APIFY_TOKEN` |
| Body type and content type | Raw, JSON (application/json) |
| Request content | The JSON input from the curl example |
| Parse response | Yes |
| Timeout | 300 |

Add an **Iterator** on `Data` to handle one row at a time.

## MCP for Claude, Cursor and other AI tools

Apify hosts an MCP server that offers any Actor as a tool. Add this to your client's MCP settings and sign in to Apify when it asks:

```json
{
  "mcpServers": {
    "apify": {
      "type": "http",
      "url": "https://mcp.apify.com/?tools=deepmine/linkedin-jobs-search,deepmine/linkedin-company-scraper"
    }
  }
}
```

Or run the Preternix server on your own machine. Its `linkedin_jobs_search` tool covers this job, and it caps each call at $1 by default:

```json
{
  "mcpServers": {
    "preternix": {
      "command": "npx",
      "args": [
        "-y",
        "@preternix/apify-mcp@1.0.1"
      ],
      "env": {
        "APIFY_TOKEN": "YOUR_APIFY_TOKEN"
      }
    }
  }
}
```

## What comes back

A real row from our December 2026 tests. One job, trimmed to 13 of about 55 filled fields. With a Curious Coder input, matching columns for that Actor are added next to ours.

```json
{
  "title": "Senior Software Engineer, Backend (Trust Infra)",
  "company": "Affirm",
  "location": "Boise, ID",
  "salary": "$173,000 - $233,000 per year",
  "salaryMin": 173000,
  "salaryMax": 233000,
  "workplaceType": "Remote",
  "seniority": "Mid-Senior level",
  "postedAt": "2026-12-19T00:00:00.000Z",
  "jobUrl": "https://www.linkedin.com/jobs/view/senior-software-engineer-backend-trust-infra-at-affirm-4495302736",
  "companyWebsite": "https://www.affirm.com/careers",
  "companyIndustry": "Financial Services",
  "companySize": "1,001-5,000 employees"
}
```

## What stays and what changes

**Your input stays.** `urls`, `limitPerSource`, `scrapeCompany`, `keywords`, `location`, `datePosted` and `companyIds` are read as they are.

- **Company details are included.** Website, industry, size and headquarters come with each job at no extra charge.
- **Salary comes from the pay box or the job text.** `salarySource` tells you which.
- **No LinkedIn login and no cookies.** The Actor reads public job pages, so LinkedIn can show a different top 10 on each run.

## Speed

- 20 US software engineer jobs with company details: 15.1 s against 42.6 s for 20 rows, 2.8x faster, on an earlier release of ours.
- Same 20-job search, our run repeated a day later: 6.5 s against 42.6 s for 20 rows, 6.5x faster, on an earlier release of ours.
- 10 US software engineer jobs with company details: 11.7 s against 81.1 s for 10 rows, 6.9x faster, on the release that is live today.

These are small single runs, so treat a gap under 2x as a tie.

Both sides ran on Apify between December 19 and 21, 2026.
Every test we publish, including the ones we lost, is on the [comparison page](https://preternix.com/benchmarks/#speed-tests).

## Other LinkedIn jobs you can switch

USD per 1,000 rows, Starter / Business.

| Job | From | To | Input |
|---|---|---|---|
| Companies | `harvestapi/linkedin-company` $4.00 / $2.50 | [`deepmine/linkedin-company-scraper`](https://apify.com/deepmine/linkedin-company-scraper) **$0.25 / $0.20** | `companies` keeps its name |
| Profiles | `harvestapi/linkedin-profile-scraper` $4.00 / $3.20 | [`deepmine/linkedin-profile-scraper`](https://apify.com/deepmine/linkedin-profile-scraper) **$0.29 / $0.29** | `urls` is read as it is; email search is not offered |

## Coming from another Actor

USD per 1,000 rows, Starter / Business.

| From | Price | To | Price | Read as it is |
|---|---:|---|---:|---|
| `valig/linkedin-jobs-scraper` | $0.36 / $0.28, plus a start fee | `deepmine/linkedin-jobs-search` | **$0.055 / $0.049** | `keywords`, `location`, `limit`, `datePosted`, `companyId`, `companyName`, `titleInclude`, `titleExclude`, `skipJobId`, `easyApply`, `under10Applicants`, `urlParam` |
| `kaix/linkedin-jobs-scraper` | $0.06 / $0.05, plus platform usage | `deepmine/linkedin-jobs-search` | **$0.055 / $0.049** | `queries`, `geoIds`, `maxJobs`, `maxJobsPerSearch`, `datePostedSeconds`, `easyApplyOnly`, `jobType`, `fetchDetails`, `fetchCompanyDetails`, `includeSimilar` |

Moving an Indeed feed too? See [Indeed and LinkedIn jobs](jobs-linkedin-indeed.md).

## Switch safely

1. Take a saved input and lower the limit to 50 rows.
2. Run both Actors with a spend cap. Ours needs $0.10 at most for 50 rows.
3. Compare the columns your code reads, the number of rows and the two bills.
4. Change the Actor ID in your schedule, n8n, Make or code. Keep the old ID in a comment so you can go back.

Moving more than 100,000 rows a month? Email enterprise@preternix.com and we will run the side-by-side test on your input.

---

[All switch guides](README.md) | [Live price table](price-table.md) | [Migrator](../README.md)
