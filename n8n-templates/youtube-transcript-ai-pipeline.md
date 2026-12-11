# n8n Creator Portal Pack: YouTube Transcript AI Summarizer

- **Workflow JSON:** [`youtube-transcript-ai-pipeline.json`](./youtube-transcript-ai-pipeline.json)
- **Apify Actor:** [`deepmine/youtube-transcript-scraper`](https://apify.com/deepmine/youtube-transcript-scraper)
- **Verified Pricing (December 11, 2026):** $0.49 Free / $0.29 Business per 1,000 transcripts ($0 start fee)

---

## Creator Portal Title

Turn YouTube videos into chunked transcripts and AI summaries

## Creator Portal Tags

`youtube`, `transcripts`, `ai`, `rag`, `llm`, `apify`, `google-sheets`, `knowledge-base`

## Creator Portal Description (Ready to Paste)

Turn recent YouTube videos, playlists, or channels on any topic into clean, 1,500-word transcript chunks paired with structured AI bullet summaries and quotable lines stored in Google Sheets.

Built for AI engineers, researchers, and content teams who want a low-cost, repeatable YouTube-to-knowledge-base pipeline without wrestling with brittle transcript scrapers or oversized context windows.

### Who this template is for

- AI and RAG developers ingesting YouTube lectures, podcasts, and tutorials into searchable knowledge bases.
- Content and research teams summarizing industry talks and competitor channels every week.
- Newsletter writers extracting 5 key takeaways and 3 direct quotes from newly published videos.

### Key workflow features

- **Automatic 1,500-word chunking:** Long interviews and multi-hour videos split cleanly into deterministic `video_url#chunk_index` records ready for LLM summarization or vector embeddings.
- **Model-agnostic LLM step:** Uses a standard HTTP Request node compatible with OpenAI, OpenRouter, Together, Groq, Ollama, or any `/v1/chat/completions` endpoint with built-in request batching.
- **Predictable low spend:** `maxTotalChargeUsd=0.25` caps each Apify run ($0.49/1k Free, $0.29/1k Business on Apify as of December 11, 2026; $0 start fee).
- **Flexible targeting:** Pull videos by topic (`searchQueries`) or pass direct video, playlist, or channel URLs in `urls`.

## Setup Instructions

1. **Create an Apify credential:** Add an **HTTP Bearer Auth** credential named `Apify API token` in n8n and select it on **Start Actor**, **Get Run Status**, and **Read Dataset**.
2. **Set your topic or URLs:** Open **Start Actor** and replace `"REPLACE_with_topic e.g. n8n tutorial"` in `searchQueries` (or swap to `"urls": ["https://www.youtube.com/watch?v=..."]`).
3. **Configure your LLM endpoint:** Open **Summarize with LLM**, replace `REPLACE_WITH_OPENAI_COMPATIBLE_BASE_URL` and `REPLACE_WITH_MODEL_ID`, and attach an **HTTP Header Auth** credential for your LLM API key (for example header name `Authorization` with value `Bearer YOUR_KEY`).
4. **Connect Google Sheets:** Open **Upsert Summaries in Google Sheets**, attach your Google Sheets credential, replace `REPLACE_WITH_SPREADSHEET_ID`, and create a tab named `YouTube Knowledge Base`.
5. **Test and activate:** Trigger **Run Manually** to verify summaries and deduplication on `chunk_id`, then activate the weekly Monday 06:00 UTC schedule.

*Note: This template uses the public `deepmine/youtube-transcript-scraper` Actor published by Preternix on the Apify Store.*
