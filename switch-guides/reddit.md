# Reddit: switch to deepmine/reddit-scraper and deepmine/subreddit-scraper

List prices on Apify Store, checked December 13, 2026 (UTC). Every row compares the same Apify plan on both sides. Prices are per 1,000 results (a post, comment, user or community row). Neither deepmine Actor has a start fee, and Apify platform usage is included in the deepmine price.

The four most-used Reddit Actors on Apify Store by 30-day users are automation-lab/reddit-scraper, trudax/reddit-scraper-lite, harshmaur/reddit-scraper and fatihtahta/reddit-scraper-search-fast.

## 1. Price, same plan to same plan

deepmine/reddit-scraper lists at $0.07 / $0.07 / $0.06 / $0.05 and deepmine/subreddit-scraper at $0.09 / $0.07 / $0.06 / $0.05 (Free / Starter / Scale / Business).

**automation-lab/reddit-scraper, per post** (plus a $0.003 start fee per run):

| Plan | deepmine/reddit-scraper | automation-lab/reddit-scraper | Lower by |
|---|---:|---:|---:|
| Free | **$0.07** | $1.15 | 16.4x |
| Starter | **$0.07** | $1.00 | 14.3x |
| Scale | **$0.06** | $0.78 | 13.0x |
| Business | **$0.05** | $0.60 | 12.0x |

**automation-lab/reddit-scraper, per comment:**

| Plan | deepmine/reddit-scraper | automation-lab/reddit-scraper | Lower by |
|---|---:|---:|---:|
| Free | **$0.07** | $0.75 | 10.7x |
| Starter | **$0.07** | $0.65 | 9.3x |
| Scale | **$0.06** | $0.51 | 8.5x |
| Business | **$0.05** | $0.39 | 7.8x |

**trudax/reddit-scraper-lite, per result.** trudax bills Apify platform usage (compute and proxy) to the user on top of this price, so the real gap is wider than shown:

| Plan | deepmine/reddit-scraper | trudax/reddit-scraper-lite | Lower by |
|---|---:|---:|---:|
| Free | **$0.07** | $1.80 | 25.7x |
| Starter | **$0.07** | $1.53 | 21.9x |
| Scale | **$0.06** | $1.27 | 21.2x |
| Business | **$0.05** | $1.00 | 20.0x |

**harshmaur/reddit-scraper, per result** (plus a $0.02 start fee per run):

| Plan | deepmine/reddit-scraper | harshmaur/reddit-scraper | Lower by |
|---|---:|---:|---:|
| Free | **$0.07** | $2.00 | 28.6x |
| Starter | **$0.07** | $1.80 | 25.7x |
| Scale | **$0.06** | $1.60 | 26.7x |
| Business | **$0.05** | $1.50 | 30.0x |

**fatihtahta/reddit-scraper-search-fast, per result:**

| Plan | deepmine/reddit-scraper | fatihtahta/reddit-scraper-search-fast | Lower by |
|---|---:|---:|---:|
| Free | **$0.07** | $1.49 | 21.3x |
| Starter | **$0.07** | $1.39 | 19.9x |
| Scale | **$0.06** | $1.29 | 21.5x |
| Business | **$0.05** | $1.19 | 23.8x |

**apify/reddit-scraper, per post** (comments $2.90 per 1,000 on Starter, communities $5.75):

| Plan | deepmine/reddit-scraper | apify/reddit-scraper | Lower by |
|---|---:|---:|---:|
| Free | **$0.07** | $4.00 | 57.1x |
| Starter | **$0.07** | $3.50 | 50.0x |
| Scale | **$0.06** | $3.00 | 50.0x |
| Business | **$0.05** | $2.50 | 50.0x |

**trudax/reddit-scraper (the full version, now marked deprecated on Apify Store), per result.** It bills platform usage to the user on top, plus a start fee:

| Plan | deepmine/reddit-scraper | trudax/reddit-scraper | Lower by |
|---|---:|---:|---:|
| Free | **$0.07** | $0.10 | 1.4x |
| Starter | **$0.07** | $0.10 | 1.4x |
| Scale | **$0.06** | $0.10 | 1.7x |
| Business | **$0.05** | $0.10 | 2.0x |

**Start fees on frequent schedules:** a brand monitor that runs every 2 hours makes 360 runs a month. At $0.02 a run, that is $7.20 a month in start fees alone on harshmaur/reddit-scraper, before any results. deepmine charges no start fee.

## 2. The one-line switch

```diff
-run = client.actor("trudax/reddit-scraper-lite").call(run_input=run_input)
+run = client.actor("deepmine/reddit-scraper").call(run_input=run_input)
```

Keep your input JSON. `searches`, `startUrls`, `sort`, `time` and `includeNSFW` are fields on the live form, and the live code reads the other Actors' API input names for sources, limits, dates and sorting:

- **trudax/reddit-scraper-lite and trudax/reddit-scraper:** 27 of 28 input names (leave out any saved `sessionToken`: no Reddit login is needed), including `maxItems`, `maxPostCount`, `maxComments`, `searchPosts`, `searchComments`, `searchCommunities`, `searchUsers`, `searchCommunityName`, `postDateLimit`, `commentDateLimit`, `skipComments`.
- **fatihtahta/reddit-scraper-search-fast and apify/reddit-scraper:** all of their input names.
- **automation-lab/reddit-scraper:** all source, limit and date names (`searchQueries`, `searchQuery`, `searchSubreddit`, `urls`, `maxPostsPerSource`, `timeFilter`, `includeNsfw` and more). A zero `maxPostsPerSource` uses the 100,000 per-source ceiling, and duplicate posts are saved once.
- **harshmaur/reddit-scraper:** all source, limit and date names (`searchTerms`, `subredditUrls`, `maxPostsCount`, `crawlCommentsPerPost`, `postedAfter` and more).

Not read: switches that tune another Actor's own crawler (`maxRequestRetries`), its AI labels and its MCP or Slack exports. Use the free labels in section 3 instead.

For a subreddit feed, `deepmine/subreddit-scraper` takes `subreddits`, `sort`, `time` and `maxItemsPerSource`, and reads past Reddit's 1,000-post listing limit when you ask for more than 1,000 posts.

## 3. Included at no extra charge

- **Sentiment** (`includeSentiment`): positive, neutral or negative, plus a score from -1 to 1, on posts and comments.
- **Lead intent** (`includeLeadIntent`): how plainly a post or comment asks for a product: high, medium, low or none.
- **Filters:** include and exclude words, exact phrase, flair, minimum score, minimum and maximum comments, moderator posts only, posted after and before.
- **Comments with context:** reply trees, reply depth, comment sort, and the parent post for comment search results.
- **RAG output** (`outputFormat: rag_markdown`): citeable Markdown on eligible rows for AI pipelines.
- A result found by several inputs is charged once per run. Runs default to 512 MB.

## 4. What it does not do

- No AI analysis beyond the built-in sentiment and lead-intent labels (no custom AI labels, pain-point or competitor tags).
- No built-in MCP, Slack or email export. Use the Apify integrations, n8n or Make.
- Public Reddit data only, no login and no private communities.

## 5. Check it yourself

- Store pages: [deepmine/reddit-scraper](https://apify.com/deepmine/reddit-scraper), [deepmine/subreddit-scraper](https://apify.com/deepmine/subreddit-scraper) and the Actor you use now, Pricing tab.
- Compare each Actor's 30-day run success on its Store page, and run your own keyword on both with `maxTotalChargeUsd` set.

---

[All switch guides](README.md) | [Live price table](price-table.md) | [Migrator](../README.md)
