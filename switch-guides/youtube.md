# YouTube: switch from Streamers or API Dojo to deepmine/youtube-scraper and deepmine/youtube-comments-scraper

List prices on Apify Store, checked December 13, 2026 (UTC). Every row compares the same Apify plan on both sides. Prices are per 1,000 videos or comments. Neither deepmine Actor has a start fee.

## 1. Price, same plan to same plan

**Videos, against streamers/youtube-scraper:**

| Plan | deepmine/youtube-scraper | streamers/youtube-scraper | Lower by |
|---|---:|---:|---:|
| Free | **$0.25** | $4.00 | 16.0x |
| Starter | **$0.25** | $3.00 | 12.0x |
| Scale | **$0.22** | $2.60 | 11.8x |
| Business | **$0.19** | $2.40 | 12.6x |

**Channel videos with a date filter.** streamers adds its "Date range for channels" add-on per video; the date filter is free here:

| Plan | deepmine/youtube-scraper | streamers/youtube-scraper | Lower by |
|---|---:|---:|---:|
| Free | **$0.25** | $5.30 | 21.2x |
| Starter | **$0.25** | $4.00 | 16.0x |
| Scale | **$0.22** | $3.40 | 15.5x |
| Business | **$0.19** | $3.00 | 15.8x |

**Comments, against streamers/youtube-comments-scraper:**

| Plan | deepmine/youtube-comments-scraper | streamers/youtube-comments-scraper | Lower by |
|---|---:|---:|---:|
| Free | **$0.12** | $2.00 | 16.7x |
| Starter | **$0.10** | $1.50 | 15.0x |
| Scale | **$0.08** | $1.20 | 15.0x |
| Business | **$0.06** | $0.90 | 15.0x |

**Videos, against apidojo/youtube-scraper.** API Dojo has one flat price with no add-ons:

| Plan | deepmine/youtube-scraper | apidojo/youtube-scraper | Lower by |
|---|---:|---:|---:|
| Free | **$0.25** | $0.50 | 2.0x |
| Starter | **$0.25** | $0.495 | 2.0x |
| Scale | **$0.22** | $0.49 | 2.2x |
| Business | **$0.19** | $0.485 | 2.6x |

**At 1,000,000 videos a month on Business:** API Dojo $485, streamers $2,400 ($3,000 with the channel date filter), deepmine $190. **At 1,000,000 comments a month on Business:** streamers $900, deepmine $60.

## 2. The one-line switch

```diff
-run = client.actor("streamers/youtube-scraper").call(run_input=run_input)
+run = client.actor("deepmine/youtube-scraper").call(run_input=run_input)
```

```diff
-run = client.actor("streamers/youtube-comments-scraper").call(run_input=run_input)
+run = client.actor("deepmine/youtube-comments-scraper").call(run_input=run_input)
```

- **streamers/youtube-scraper:** all 29 of its input names are fields on the live deepmine form, including `searchQueries`, `startUrls`, `maxResults`, `maxResultsShorts`, `maxResultStreams`, `oldestPostDate`, `dateFilter`, `sortingOrder`, `sortVideosBy`, `lengthFilter`, the `isHD`, `is4K`, `hasSubtitles` style feature switches and the subtitle fields. `downloadSubtitles: true` from older saved inputs turns subtitles on as well.
- **streamers/youtube-comments-scraper:** all 4 of its input names are fields on the live form: `startUrls`, `maxComments`, `sortCommentsBy`, `oldestCommentDate`. Its field names (`cid`, `comment`, `voteCount`, `replyToCid`, `hasCreatorHeart`) carry over in the rows.

- **apidojo/youtube-scraper:** `youtubeHandles`, `keywords`, `startUrls`, `maxItems`, `includeShorts`, `uploadDate`, `duration`, `sort`, `features`, `gl` and `hl` are read. One difference: Apify's input form here expects `startUrls` as `{"url": "..."}` objects, so plain link strings are refused before the run starts. Wrap each link, or let the free [apify-drop-in-migrator](../README.md) do it:

```bash
node migrate.mjs apidojo/youtube-scraper '{"startUrls":["https://www.youtube.com/@TED"],"keywords":["pixel art"],"maxItems":40}'
```

Pass your current Streamers input straight to the new Actor ID. That is the most direct route for YouTube.

Prefer a translator? The free [apify-drop-in-migrator](../README.md) prints the new Actor ID, the input and the REST call, and turns `downloadSubtitles: true` into `subtitlesMode: ALWAYS_SUBTITLES`:

```bash
node migrate.mjs streamers/youtube-scraper '{"searchQueries":["n8n tutorial"],"maxResults":20,"downloadSubtitles":true,"subtitlesLanguage":"en"}'
```

## 3. Included at no extra charge

**deepmine/youtube-scraper:**

- Each video's own subtitles in the row (`subtitlesMode: ALWAYS_SUBTITLES`), in SRT, VTT, XML or plain text, in the language you pick.
- Channel date filter (`oldestPostDate`), which streamers charges $1.00 per 1,000 videos on Starter and $0.60 on Business.
- Shorts and live streams per channel or search, search filters (upload date, length, type, HD, 4K, subtitles and more), and channel sort order.
- RAG output (`outputFormat: rag_markdown`) with cited Markdown for AI pipelines.

**deepmine/youtube-comments-scraper:**

- Replies per comment, newest or top order, a comments-newer-than date, and an ISO `publishedAt` date on every comment.
- RAG output for AI pipelines.

Both default to 512 MB.

## 4. What it does not do

- No AI video descriptions or summaries, and no speech-to-text. Subtitles are YouTube's own tracks; videos without a track have none. (streamers sells AI descriptions, summaries and transcription as add-ons.) The `aiVideoDescription`, `aiVideoSummary` and `saveSubsToKVS` switches are accepted and ignored.
- Search results come from YouTube in English (United States).
- There is a "published after" date, but no "published before" bound.
- A comment's `publishedAt` is worked out from the age YouTube shows ("3 weeks ago"), and `publishedAtEstimated` marks it.

## 5. Check it yourself

- Store pages: [deepmine/youtube-scraper](https://apify.com/deepmine/youtube-scraper), [deepmine/youtube-comments-scraper](https://apify.com/deepmine/youtube-comments-scraper), [streamers/youtube-scraper](https://apify.com/streamers/youtube-scraper), [streamers/youtube-comments-scraper](https://apify.com/streamers/youtube-comments-scraper), Pricing tab.
- Run one channel on both with `maxTotalChargeUsd` set and compare the columns you read.

---

[All switch guides](README.md) | [Live price table](price-table.md) | [Migrator](../README.md)
