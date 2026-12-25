import copy
import json
import pathlib
import re
import subprocess
import sys
import unittest

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT))

import migrate  # noqa: E402


class TestMigratePython(unittest.TestCase):
    def test_catalog_completeness(self):
        self.assertEqual(migrate.PRICE_VERIFIED_DATE, "2026-12-24")
        self.assertEqual(len(migrate.MIGRATION_MAP), 36)
        self.assertEqual(len(migrate.DROP_IN), 36)
        for source, spec in migrate.MIGRATION_MAP.items():
            self.assertIn("/", source)
            self.assertTrue(spec["target"].startswith("deepmine/"))
            self.assertGreater(spec["pricing"]["targetFreePer1k"], 0)
            self.assertGreater(spec["pricing"]["targetBusinessPer1k"], 0)
            self.assertLessEqual(spec["pricing"]["targetBusinessPer1k"], spec["pricing"]["targetFreePer1k"])
            for alt_id, alt in spec.get("alternatives", {}).items():
                self.assertTrue(alt_id.startswith("deepmine/"))
                self.assertNotEqual(alt_id, spec["target"])
                self.assertLessEqual(alt["pricing"]["targetBusinessPer1k"], alt["pricing"]["targetFreePer1k"])

    def test_normalize_actor_id(self):
        self.assertEqual(migrate.normalize_actor_id("compass~crawler-google-places"), "compass/crawler-google-places")
        self.assertEqual(
            migrate.normalize_actor_id("https://apify.com/Apify/Instagram-Reel-Scraper/"),
            "apify/instagram-reel-scraper",
        )
        self.assertEqual(migrate.to_rest_actor_id("deepmine/google-maps-scraper"), "deepmine~google-maps-scraper")

    def test_instagram_reels_verified_pricing_and_immutability(self):
        original = {
            "username": ["natgeo", "nasa"],
            "resultsLimit": 25,
            "includeDownloadedVideo": True,
            "includeSharesCount": True,
            "skipTrialReels": False,
        }
        snapshot = copy.deepcopy(original)

        result = migrate.migrate_job("apify/instagram-reel-scraper", original)
        self.assertEqual(original, snapshot)
        self.assertTrue(result["matched"])
        self.assertEqual(result["actorId"], "deepmine/instagram-reels-scraper")
        self.assertEqual(
            result["input"],
            {
                "profiles": ["natgeo", "nasa"],
                "maxReelsPerProfile": 25,
                "includeVideoUrl": True,
                "includeSharesCount": True,
                "skipTrialReels": False,
            },
        )
        self.assertEqual(result["pricing"]["currentFreePer1k"], 2.6)
        self.assertEqual(result["pricing"]["currentBusinessPer1k"], 1.0)
        self.assertEqual(result["pricing"]["targetFreePer1k"], 0.08)
        self.assertEqual(result["pricing"]["targetBusinessPer1k"], 0.08)
        self.assertEqual(len(result["warnings"]), 1)

    def test_big6_translations(self):
        # Google Maps
        gmaps = migrate.migrate_job(
            "compass/crawler-google-places",
            {
                "searchStringsArray": ["dentist"],
                "locationQuery": "Austin, TX",
                "maxCrawledPlacesPerSearch": 200,
                "maxLeadsEnrichmentDepartments": 2,
            },
        )
        self.assertEqual(gmaps["actorId"], "deepmine/google-maps-scraper")
        self.assertTrue(gmaps["input"]["scrapeContacts"])
        self.assertNotIn("maxLeadsEnrichmentDepartments", gmaps["input"])

        # TikTok
        tt = migrate.migrate_job(
            "clockworks/tiktok-scraper",
            {
                "hashtags": ["booktok"],
                "postURLs": ["https://www.tiktok.com/@zachking/video/123"],
                "resultsPerPage": 50,
                "oldestPostDateUnified": "7 days",
                "leastDiggs": 500,
            },
        )
        self.assertEqual(tt["actorId"], "deepmine/tiktok-scraper")
        self.assertEqual(tt["input"]["resultsPerInput"], 50)
        self.assertEqual(tt["input"]["postedAfter"], "7 days")
        self.assertEqual(tt["input"]["minLikes"], 500)
        self.assertEqual(tt["input"]["outputFormat"], "clockworks")

        # Facebook Posts
        fb = migrate.migrate_job(
            "apify/facebook-posts-scraper",
            {"startUrls": [{"url": "https://www.facebook.com/NASA"}], "resultsLimit": 40},
        )
        self.assertEqual(fb["actorId"], "deepmine/facebook-posts-scraper")
        self.assertTrue(fb["input"]["apifyCompatible"])

        # Meta Ad Library
        ads = migrate.migrate_job(
            "apify/facebook-ads-scraper",
            {"startUrls": ["https://www.facebook.com/ads/library/?q=coffee"], "resultsLimit": 100},
        )
        self.assertEqual(ads["actorId"], "deepmine/meta-ad-library")
        self.assertEqual(ads["input"]["startUrls"], [{"url": "https://www.facebook.com/ads/library/?q=coffee"}])
        self.assertEqual(ads["input"]["maxAdsPerQuery"], 100)

        # YouTube Transcripts
        yt = migrate.migrate_job(
            "pintostudio/youtube-transcript-scraper",
            {"videoUrl": "https://www.youtube.com/watch?v=dQw4w9WgXcQ", "language": "en"},
        )
        self.assertEqual(yt["actorId"], "deepmine/youtube-transcript-scraper")
        self.assertEqual(yt["input"]["urls"], ["https://www.youtube.com/watch?v=dQw4w9WgXcQ"])
        self.assertEqual(yt["input"]["languages"], ["en"])

        # LinkedIn Posts (strips session cookies)
        li = migrate.migrate_job(
            "harvestapi/linkedin-post-search",
            {"searchQueries": ["b2b"], "scrapeComments": True, "li_at": "FAKE_COOKIE"},
        )
        self.assertEqual(li["actorId"], "deepmine/linkedin-post-search")
        self.assertTrue(li["input"]["includeComments"])
        self.assertNotIn("li_at", li["input"])
        self.assertEqual(len(li["warnings"]), 1)

        # LinkedIn Jobs
        jobs = migrate.migrate_job(
            "bebity/linkedin-jobs-scraper",
            {"title": "Backend Engineer", "location": "Remote", "rows": 50},
        )
        self.assertEqual(jobs["actorId"], "deepmine/linkedin-jobs-search")
        self.assertEqual(jobs["input"]["keywords"], "Backend Engineer")
        self.assertEqual(jobs["input"]["maxResults"], 50)

    def test_tiktok_scraper_output_format_default(self):
        def migrate_tiktok(run_input):
            return migrate.migrate_job("clockworks/tiktok-scraper", run_input)["input"]

        # Published BookTok example.
        self.assertEqual(
            migrate_tiktok({"hashtags": ["booktok"], "resultsPerPage": 50, "oldestPostDateUnified": "7 days"}),
            {"hashtags": ["booktok"], "resultsPerInput": 50, "postedAfter": "7 days", "outputFormat": "clockworks"},
        )

        # Date-less Clockworks input.
        self.assertEqual(
            migrate_tiktok({"hashtags": ["booktok"], "resultsPerPage": 30, "leastDiggs": 500}),
            {"hashtags": ["booktok"], "resultsPerInput": 30, "minLikes": 500, "outputFormat": "clockworks"},
        )

        # Explicit choices, including invalid ones, pass through untouched.
        for output_format in ("native", "auto", "clockworks", "invalid", None):
            with self.subTest(output_format=output_format):
                self.assertEqual(
                    migrate_tiktok({"hashtags": ["booktok"], "resultsPerPage": 50, "outputFormat": output_format}),
                    {"hashtags": ["booktok"], "resultsPerInput": 50, "outputFormat": output_format},
                )

        # Pure native payloads stay native.
        native = {"hashtags": ["booktok"], "resultsPerInput": 50, "postedAfter": "7 days", "minLikes": 1000}
        self.assertEqual(migrate_tiktok(native), native)
        self.assertEqual(migrate_tiktok({}), {})

        # Mixed Clockworks and native limits keep current rename precedence.
        self.assertEqual(
            migrate_tiktok({"hashtags": ["booktok"], "resultsPerPage": 20, "resultsPerInput": 5, "maxItems": 100}),
            {"hashtags": ["booktok"], "resultsPerInput": 20, "maxItems": 100, "outputFormat": "clockworks"},
        )

        # The caller's input dict is not mutated.
        original = {"hashtags": ["booktok"], "resultsPerPage": 50}
        migrate.migrate_job("clockworks/tiktok-scraper", original)
        self.assertEqual(original, {"hashtags": ["booktok"], "resultsPerPage": 50})

        # TikTok Profile Scraper mapping is unaffected.
        self.assertEqual(
            migrate.migrate_job("clockworks/tiktok-profile-scraper", {"profiles": ["zachking"], "resultsPerPage": 40})["input"],
            {"profiles": ["zachking"], "maxVideosPerProfile": 40},
        )

    def test_unknown_actor_passthrough(self):
        unknown = migrate.migrate_job("other/custom-actor", {"k": "v"})
        self.assertFalse(unknown["matched"])
        self.assertEqual(unknown["actorId"], "other/custom-actor")
        self.assertEqual(unknown["input"], {"k": "v"})
        self.assertEqual(len(unknown["warnings"]), 1)

    def test_youtube_subtitles_mode(self):
        def migrate_youtube(run_input):
            return migrate.migrate_job("streamers/youtube-scraper", run_input)["input"]

        # deepmine/youtube-scraper accepts subtitlesMode NONE or ALWAYS_SUBTITLES (default NONE).
        self.assertEqual(
            migrate_youtube({"searchQueries": ["n8n"], "downloadSubtitles": True, "subtitlesLanguage": "en"}),
            {"searchQueries": ["n8n"], "subtitlesLanguage": "en", "subtitlesMode": "ALWAYS_SUBTITLES"},
        )
        self.assertEqual(migrate_youtube({"searchQueries": ["n8n"], "downloadSubtitles": False}), {"searchQueries": ["n8n"]})
        self.assertEqual(migrate_youtube({"searchQueries": ["n8n"]}), {"searchQueries": ["n8n"]})
        self.assertEqual(migrate_youtube({"downloadSubtitles": True, "subtitlesMode": "NONE"}), {"subtitlesMode": "NONE"})
        self.assertEqual(
            migrate_youtube({"downloadSubtitles": False, "subtitlesMode": "ALWAYS_SUBTITLES"}),
            {"subtitlesMode": "ALWAYS_SUBTITLES"},
        )

    def test_google_maps_all_places_area_sweep(self):
        def migrate_gmaps(run_input):
            return migrate.migrate_job("compass/crawler-google-places", run_input)

        # deepmine/google-maps-scraper runs allPlacesNoSearchAction as an area sweep, so it passes through.
        swept = migrate_gmaps({"allPlacesNoSearchAction": "all_places_no_search_ocr", "locationQuery": "Austin, TX"})
        self.assertEqual(swept["input"]["allPlacesNoSearchAction"], "all_places_no_search_ocr")
        self.assertEqual(swept["warnings"], [])
        for area in (
            {"city": "Austin", "state": "TX"},
            {"countryCode": "us"},
            {"customGeolocation": {"type": "Point", "coordinates": [-97.74, 30.27]}},
            {"searchStringsArray": ["cafe"]},
            {"startUrls": [{"url": "https://www.google.com/maps/search/cafe"}]},
        ):
            with self.subTest(area=area):
                self.assertEqual(migrate_gmaps({"allPlacesNoSearchAction": "all_places_no_search_ocr", **area})["warnings"], [])

        # Without an area or anything to search, the Actor stops the run, so the translator says why.
        bare = migrate_gmaps({"allPlacesNoSearchAction": "all_places_no_search_ocr", "locationQuery": "  "})
        self.assertEqual(len(bare["warnings"]), 1)
        self.assertIn("every place in an area", bare["warnings"][0])
        self.assertNotIn("not supported", bare["warnings"][0])
        self.assertEqual(migrate_gmaps({"allPlacesNoSearchAction": ""})["warnings"], [])

    def test_estimate_savings(self):
        est = migrate.estimate_savings("apify/instagram-reel-scraper", 100_000, "business")
        self.assertEqual(est["currentMonthlyUsd"], 100.0)
        self.assertEqual(est["targetMonthlyUsd"], 8.0)
        self.assertEqual(est["monthlySavingsUsd"], 92.0)
        self.assertEqual(est["annualSavingsUsd"], 1104.0)
        self.assertEqual(est["savingsPct"], 92.0)

        est_yt = migrate.estimate_savings("starvibe/youtube-video-transcript", 1_000_000, "business")
        self.assertEqual(est_yt["monthlySavingsUsd"], 4710.0)

        jobs = migrate.estimate_savings("curious_coder/linkedin-jobs-scraper", 100_000, "business")
        self.assertEqual(jobs["currentMonthlyUsd"], 100.0)
        self.assertEqual(jobs["targetMonthlyUsd"], 4.9)

        # Kai's base rate is within a cent of ours: the estimate must show the small real gap, never a big one.
        kai = migrate.estimate_savings("kaix/linkedin-jobs-scraper", 100_000, "business")
        self.assertGreater(kai["monthlySavingsUsd"], 0)
        self.assertLess(kai["monthlySavingsUsd"], 0.2)
        self.assertLess(kai["savingsPct"], 3)

        fb_alt = migrate.estimate_savings(
            "apify/facebook-posts-scraper", 100_000, "business", target="deepmine/facebook-scraper"
        )
        self.assertEqual(fb_alt["targetActorId"], "deepmine/facebook-scraper")
        self.assertEqual(fb_alt["targetMonthlyUsd"], 69.0)

    def test_hotswap_mappings_and_target_option(self):
        passthrough = [
            ("kaix/google-maps-places-scraper", "deepmine/google-maps-scraper", {"query": "dentist", "maxResults": 10}),
            ("apidojo/tiktok-scraper", "deepmine/tiktok-scraper", {"keywords": ["street food"], "maxItems": 20}),
            ("apidojo/tiktok-profile-scraper", "deepmine/tiktok-scraper", {"usernames": ["nasa"], "until": "2026-12-01"}),
            ("valig/linkedin-jobs-scraper", "deepmine/linkedin-jobs-search", {"keywords": "data engineer", "limit": 50}),
            ("kaix/linkedin-jobs-scraper", "deepmine/linkedin-jobs-search", {"queries": ["data engineer"], "maxJobs": 50}),
            ("automation-lab/reddit-scraper", "deepmine/reddit-scraper", {"urls": ["https://www.reddit.com/r/technology/"]}),
        ]
        for source, target, payload in passthrough:
            job = migrate.migrate_job(source, payload)
            self.assertEqual(job["actorId"], target, source)
            self.assertEqual(job["input"], payload, source)

        reddit = migrate.migrate_job("trudax/reddit-scraper", {"searches": ["crm"], "sessionToken": "secret"})
        self.assertEqual(reddit["input"], {"searches": ["crm"]})
        self.assertIn("sessionToken", reddit["warnings"][0])

        yt = migrate.migrate_job("apidojo/youtube-scraper", {"startUrls": ["https://www.youtube.com/@TED"], "maxItems": 5})
        self.assertEqual(yt["input"]["startUrls"], [{"url": "https://www.youtube.com/@TED"}])

        search = migrate.migrate_job(
            "clockworks/tiktok-scraper", {"searchQueries": ["street food"]}, target="deepmine/tiktok-search-api"
        )
        self.assertEqual(search["actorId"], "deepmine/tiktok-search-api")
        self.assertEqual(search["input"], {"searchQueries": ["street food"]})
        self.assertEqual(search["alternatives"], ["deepmine/tiktok-scraper"])

        fb = migrate.migrate_job("apify/facebook-posts-scraper", {"resultsLimit": 5}, target="deepmine/facebook-scraper")
        self.assertTrue(fb["input"]["apifyCompatible"])

        with self.assertRaises(ValueError):
            migrate.migrate_job("clockworks/tiktok-scraper", {}, target="deepmine/nope")

        cli = subprocess.run(
            [sys.executable, str(REPO_ROOT / "migrate.py"), "clockworks/tiktok-scraper", "{}", "--target", "deepmine/nope"],
            capture_output=True,
            text=True,
        )
        self.assertEqual(cli.returncode, 1)
        self.assertIn("not a listed drop-in", cli.stderr)

    def test_run_migrated_reads_the_run_of_apify_client_3_and_2(self):
        class Run:  # apify-client 3: fields are attributes, run["..."] is a TypeError
            status = "SUCCEEDED"
            default_dataset_id = "dataset1"

        class Client:
            def __init__(self, run):
                self.run, self.read, self.calls = run, [], []

            def actor(self, actor_id):
                self.calls.append(actor_id)
                return self

            def call(self, *, run_input, max_total_charge_usd):
                self.calls.append((run_input, max_total_charge_usd))
                return self.run

            def dataset(self, dataset_id):
                self.read.append(dataset_id)
                return self

            def list_items(self):
                return type("Page", (), {"items": [{"id": 1}, {"id": 2}]})()

        for run in (Run(), {"status": "SUCCEEDED", "defaultDatasetId": "dataset1"}):
            client = Client(run)
            result = migrate.run_migrated(client, "apify/instagram-reel-scraper", {"username": ["natgeo"]})
            self.assertEqual(client.calls[0], "deepmine/instagram-reels-scraper")
            self.assertEqual(client.calls[1], ({"profiles": ["natgeo"]}, migrate.Decimal("0.5")))
            self.assertEqual(client.read, ["dataset1"])
            self.assertEqual((result["status"], result["datasetId"], len(result["items"])), ("SUCCEEDED", "dataset1", 2))

    def test_cli_and_js_parity(self):
        cases = [
            ("apify/instagram-reel-scraper", {"username": ["natgeo"], "resultsLimit": 20, "includeDownloadedVideo": True}),
            ("compass/crawler-google-places", {"searchStringsArray": ["dentist"], "locationQuery": "Austin, TX"}),
            ("clockworks/tiktok-scraper", {"hashtags": ["booktok"], "resultsPerPage": 30, "leastDiggs": 500}),
            ("apify/facebook-posts-scraper", {"startUrls": [{"url": "https://www.facebook.com/NASA"}], "resultsLimit": 20}),
            ("apify/facebook-ads-scraper", {"urls": ["https://www.facebook.com/ads/library/?q=coffee"], "resultsLimit": 50}),
            ("streamers/youtube-scraper", {"searchQueries": ["n8n"], "maxResults": 10, "downloadSubtitles": True}),
            ("pintostudio/youtube-transcript-scraper", {"videoUrl": "https://www.youtube.com/watch?v=abc", "language": "en"}),
            ("harvestapi/linkedin-post-search", {"searchQueries": ["outbound"], "scrapeComments": True}),
            ("curious_coder/linkedin-jobs-scraper", {"urls": ["https://www.linkedin.com/jobs/search/?keywords=ai"], "count": 25}),
            ("apidojo/youtube-scraper", {"startUrls": ["https://www.youtube.com/@TED"], "keywords": ["n8n"]}),
            ("trudax/reddit-scraper-lite", {"searches": ["crm"], "sessionToken": "x"}),
            ("kaix/linkedin-jobs-scraper", {"queries": ["ai"], "maxJobs": 5}),
        ]
        for actor_id, payload in cases:
            py_res = migrate.migrate_job(actor_id, payload)
            js_raw = subprocess.check_output(
                ["node", str(REPO_ROOT / "migrate.mjs"), actor_id, json.dumps(payload)],
                text=True,
            )
            js_res = json.loads(js_raw)
            self.assertEqual(py_res, js_res, f"JS/Python parity mismatch for {actor_id}")

        # Verify Python CLI directly too
        py_cli = subprocess.check_output(
            [sys.executable, str(REPO_ROOT / "migrate.py"), "--estimate", "compass/crawler-google-places", "100000"],
            text=True,
        )
        self.assertEqual(json.loads(py_cli)["monthlySavingsUsd"], 145.0)

    def test_n8n_templates_valid_and_clean(self):
        templates_dir = REPO_ROOT / "n8n-templates"
        expected = {
            "google-maps-b2b-lead-enricher.json": "deepmine~google-maps-scraper",
            "instagram-reels-competitor-monitor.json": "deepmine~instagram-reels-scraper",
            "meta-ad-library-spy.json": "deepmine~meta-ad-library",
            "youtube-transcript-ai-pipeline.json": "deepmine~youtube-transcript-scraper",
            "tiktok-viral-trend-tracker.json": "deepmine~tiktok-scraper",
        }
        for fname, expected_slug in expected.items():
            raw = (templates_dir / fname).read_text(encoding="utf-8")
            self.assertNotIn("\u2014", raw)
            self.assertIsNone(re.search(r"apify_api_[A-Za-z0-9]{10,}", raw))
            self.assertIsNone(re.search(r"sk-[A-Za-z0-9_-]{12,}", raw))
            wf = json.loads(raw)
            start = next(n for n in wf["nodes"] if n["name"] == "Start Actor")
            self.assertIn(f"/acts/{expected_slug}/runs", start["parameters"]["url"])
            self.assertIn("maxTotalChargeUsd=", start["parameters"]["url"])
            json.loads(start["parameters"]["jsonBody"])


if __name__ == "__main__":
    unittest.main()
