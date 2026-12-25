#!/usr/bin/env python3
"""apify-drop-in-migrator (Python 3)

Translate legacy Apify Actor IDs and input JSON payloads into drop-in
Preternix (deepmine/*) Actors across Instagram, Google Maps, TikTok,
Facebook/Meta, YouTube, LinkedIn, and Reddit.

Verified Store list prices: December 24, 2026 (USD per 1,000 results, base tier).
"""

from __future__ import annotations

import copy
import json
import os
import re
import sys
from decimal import Decimal
from typing import Any, Callable

PRICE_VERIFIED_DATE = "2026-12-24"


def _to_string_array(value: Any) -> list[str]:
    if isinstance(value, list):
        out: list[str] = []
        for item in value:
            if isinstance(item, str) and item.strip():
                out.append(item.strip())
            elif isinstance(item, dict) and isinstance(item.get("url"), str) and item["url"].strip():
                out.append(item["url"].strip())
        return out
    if isinstance(value, str) and value.strip():
        return [value.strip()]
    return []


def _to_request_objects(value: Any) -> list[dict[str, Any]]:
    if not isinstance(value, list):
        if isinstance(value, str) and value.strip():
            return [{"url": value.strip()}]
        return []
    out: list[dict[str, Any]] = []
    for item in value:
        if isinstance(item, str) and item.strip():
            out.append({"url": item.strip()})
        elif isinstance(item, dict) and isinstance(item.get("url"), str) and item["url"].strip():
            copied = copy.deepcopy(item)
            copied["url"] = copied["url"].strip()
            out.append(copied)
    return out


def _merge_unique_strings(existing: Any, incoming: list[str]) -> list[str]:
    seen: set[str] = set()
    out: list[str] = []
    for item in [*_to_string_array(existing), *_to_string_array(incoming)]:
        if item not in seen:
            seen.add(item)
            out.append(item)
    return out


def _transform_ig_profile(src: dict[str, Any], out: dict[str, Any], _warnings: list[str], _options: dict[str, Any]) -> None:
    if src.get("includeAboutSection") is True:
        out.pop("includeAboutSection", None)
        out["includeDetails"] = True
        out["includeContactDetails"] = True
    elif "includeAboutSection" in out:
        out.pop("includeAboutSection", None)
    if "usernames" in out:
        out["usernames"] = _to_string_array(out["usernames"])


def _transform_ig_search(_src: dict[str, Any], out: dict[str, Any], warnings: list[str], _options: dict[str, Any]) -> None:
    if out.pop("enhanceUserSearchWithFacebookPage", None) is not None:
        warnings.append("Removed enhanceUserSearchWithFacebookPage: deepmine/instagram-scraper has no Facebook page lookup.")
    out.setdefault("resultsType", "details")


def _transform_ig_reels(src: dict[str, Any], out: dict[str, Any], warnings: list[str], _options: dict[str, Any]) -> None:
    if any(k in out for k in ("username", "usernames", "directUrls")):
        merged = _merge_unique_strings(
            out.get("profiles"),
            [
                *_to_string_array(out.pop("username", None)),
                *_to_string_array(out.pop("usernames", None)),
                *_to_string_array(out.pop("directUrls", None)),
            ],
        )
        if merged:
            out["profiles"] = merged
    if src.get("includeSharesCount") is True:
        warnings.append(
            "includeSharesCount is accepted at $0 extra charge; public runs do not expose logged-in share counts."
        )


def _transform_ig_reel_transcript(
    _src: dict[str, Any], out: dict[str, Any], _warnings: list[str], _options: dict[str, Any]
) -> None:
    if any(k in out for k in ("urls", "reelUrls", "username")):
        merged = _merge_unique_strings(
            out.get("profiles"),
            [
                *_to_string_array(out.pop("urls", None)),
                *_to_string_array(out.pop("reelUrls", None)),
                *_to_string_array(out.pop("username", None)),
            ],
        )
        if merged:
            out["profiles"] = merged
    if "includeTranscript" not in out:
        out["includeTranscript"] = True


_GMAPS_AREA_KEYS = ("locationQuery", "city", "county", "state", "postalCode", "countryCode")


def _gmaps_sweep_needs_area(src: dict[str, Any]) -> bool:
    """True when allPlacesNoSearchAction is the whole job but no area is named, which the Actor refuses."""
    if not src.get("allPlacesNoSearchAction"):
        return False
    if any(_to_string_array(src.get(k)) for k in ("searchStringsArray", "categoryFilterWords", "placeIds", "startUrls")):
        return False
    if any(isinstance(src.get(k), str) and src[k].strip() for k in _GMAPS_AREA_KEYS):
        return False
    if isinstance(src.get("customGeolocation"), dict):
        return False
    return not _to_string_array(src.get("locations"))


def _transform_gmaps_compass(
    src: dict[str, Any], out: dict[str, Any], warnings: list[str], _options: dict[str, Any]
) -> None:
    if "maxLeadsEnrichmentDepartments" in out or "scrapeContacts" in src:
        out["scrapeContacts"] = src.get("scrapeContacts") is not False
        out.pop("maxLeadsEnrichmentDepartments", None)
    if _gmaps_sweep_needs_area(src):
        warnings.append(
            "allPlacesNoSearchAction sweeps every place in an area: add locationQuery, city, state, postalCode, "
            "countryCode or customGeolocation, or the run stops without charging."
        )


def _transform_gmaps_contacts(
    _src: dict[str, Any], out: dict[str, Any], _warnings: list[str], _options: dict[str, Any]
) -> None:
    if "scrapeContacts" not in out:
        out["scrapeContacts"] = True


_TIKTOK_SCRAPER_RENAMES = {
    "postURLs": "startUrls",
    "resultsPerPage": "resultsPerInput",
    "profileScrapeSections": "profileSections",
    "oldestPostDateUnified": "postedAfter",
    "newestPostDate": "postedBefore",
    "leastDiggs": "minLikes",
    "mostDiggs": "maxLikes",
    "videoSearchSorting": "sortOrder",
    "videoSearchDateFilter": "datePosted",
    "shouldDownloadSubtitles": "includeSubtitles",
}


def _transform_tiktok_scraper(
    src: dict[str, Any], out: dict[str, Any], _warnings: list[str], _options: dict[str, Any]
) -> None:
    if "outputFormat" not in src and any(key in src for key in _TIKTOK_SCRAPER_RENAMES):
        out["outputFormat"] = "clockworks"


def _transform_fb_posts(
    _src: dict[str, Any], out: dict[str, Any], _warnings: list[str], options: dict[str, Any]
) -> None:
    if options.get("apify_compatible", True) is not False and "apifyCompatible" not in out:
        out["apifyCompatible"] = True


def _transform_meta_ads(
    _src: dict[str, Any], out: dict[str, Any], _warnings: list[str], _options: dict[str, Any]
) -> None:
    if "startUrls" in out:
        out["startUrls"] = _to_request_objects(out["startUrls"])


def _transform_youtube(
    src: dict[str, Any], out: dict[str, Any], _warnings: list[str], _options: dict[str, Any]
) -> None:
    if "downloadSubtitles" in out:
        want_subs = bool(src.get("downloadSubtitles"))
        out.pop("downloadSubtitles", None)
        if want_subs and "subtitlesMode" not in out:
            out["subtitlesMode"] = "ALWAYS_SUBTITLES"


def _transform_youtube_transcript(
    _src: dict[str, Any], out: dict[str, Any], _warnings: list[str], _options: dict[str, Any]
) -> None:
    merged = _merge_unique_strings(
        out.get("urls"),
        [
            *_to_string_array(out.pop("youtube_url", None)),
            *_to_string_array(out.pop("videoUrl", None)),
            *_to_string_array(out.pop("videoUrls", None)),
            *_to_string_array(out.pop("startUrls", None)),
        ],
    )
    if merged:
        out["urls"] = merged
    lang = out.get("language")
    if isinstance(lang, str) and lang.strip():
        out["languages"] = _merge_unique_strings(out.get("languages"), [lang.strip()])
        out.pop("language", None)


def _transform_linkedin_posts_harvest(
    src: dict[str, Any], out: dict[str, Any], warnings: list[str], _options: dict[str, Any]
) -> None:
    for secret_key in ("cookie", "cookies", "li_at"):
        if secret_key in out:
            out.pop(secret_key, None)
            warnings.append(
                f"Removed {secret_key}: deepmine/linkedin-post-search reads public posts without cookies or login."
            )
    if src.get("scrapeReactions") is True:
        out.pop("scrapeReactions", None)
        warnings.append(
            "Removed scrapeReactions: reaction totals and reactionsByType are returned automatically without login; individual reactor lists require sign-in."
        )
    elif "scrapeReactions" in out:
        out.pop("scrapeReactions", None)


def _transform_linkedin_posts_apimaestro(
    _src: dict[str, Any], out: dict[str, Any], _warnings: list[str], _options: dict[str, Any]
) -> None:
    if "keyword" in out or "keywords" in out:
        merged = _merge_unique_strings(
            out.get("searchQueries"),
            [
                *_to_string_array(out.pop("keyword", None)),
                *_to_string_array(out.pop("keywords", None)),
            ],
        )
        if merged:
            out["searchQueries"] = merged


def _transform_linkedin_profile(
    _src: dict[str, Any], out: dict[str, Any], _warnings: list[str], _options: dict[str, Any]
) -> None:
    if "profileUrls" in out:
        out["profileUrls"] = _to_string_array(out["profileUrls"])


def _transform_linkedin_jobs_urls(
    _src: dict[str, Any], out: dict[str, Any], _warnings: list[str], _options: dict[str, Any]
) -> None:
    if "searchUrls" in out:
        out["searchUrls"] = _to_string_array(out["searchUrls"])


def _transform_reddit(
    _src: dict[str, Any], out: dict[str, Any], warnings: list[str], _options: dict[str, Any]
) -> None:
    for secret_key in ("sessionToken", "cookie", "cookies"):
        if secret_key in out:
            out.pop(secret_key, None)
            warnings.append(f"Removed {secret_key}: deepmine/reddit-scraper reads public Reddit without a login.")


def _transform_youtube_apidojo(
    _src: dict[str, Any], out: dict[str, Any], _warnings: list[str], _options: dict[str, Any]
) -> None:
    if "startUrls" in out:
        out["startUrls"] = _to_request_objects(out["startUrls"])


def _transform_ig_reels_search_apidojo(
    _src: dict[str, Any], _out: dict[str, Any], warnings: list[str], _options: dict[str, Any]
) -> None:
    warnings.append(
        "deepmine/instagram-reels-search returns reels only; requests for posts, comments or profiles end at $0 with a message."
    )


TransformFn = Callable[[dict[str, Any], dict[str, Any], list[str], dict[str, Any]], None]

MIGRATION_MAP: dict[str, dict[str, Any]] = {
    # --- Instagram ---
    "apify/instagram-scraper": {
        "platform": "Instagram",
        "target": "deepmine/instagram-scraper",
        "pricing": {"currentFreePer1k": 2.7, "currentBusinessPer1k": 1.5, "targetFreePer1k": 0.08, "targetBusinessPer1k": 0.08},
        "renames": {},
        "alternatives": {
            "deepmine/instagram-reels-search": {
                "pricing": {"targetFreePer1k": 0.65, "targetBusinessPer1k": 0.49},
                "note": "Reels by keyword, hashtag or profile with free transcripts; reads the same input as-is.",
            },
        },
    },
    "apify/instagram-profile-scraper": {
        "platform": "Instagram",
        "target": "deepmine/instagram-profile-scraper",
        "pricing": {"currentFreePer1k": 2.6, "currentBusinessPer1k": 1.6, "targetFreePer1k": 0.49, "targetBusinessPer1k": 0.45},
        "renames": {"resultsLimit": "maxResults"},
        "transform": _transform_ig_profile,
    },
    "apify/instagram-reel-scraper": {
        "platform": "Instagram",
        "target": "deepmine/instagram-reels-scraper",
        "pricing": {"currentFreePer1k": 2.6, "currentBusinessPer1k": 1.0, "targetFreePer1k": 0.08, "targetBusinessPer1k": 0.08},
        "renames": {
            "resultsLimit": "maxReelsPerProfile",
            "includeDownloadedVideo": "includeVideoUrl",
        },
        "transform": _transform_ig_reels,
        "alternatives": {
            "deepmine/instagram-reels-search": {
                "pricing": {"targetFreePer1k": 0.65, "targetBusinessPer1k": 0.49},
                "note": "Reels by keyword, hashtag or profile with free transcripts; reads the same input as-is.",
            },
        },
    },
    "apify/instagram-search-scraper": {
        "platform": "Instagram",
        "target": "deepmine/instagram-scraper",
        "pricing": {"currentFreePer1k": 2.7, "currentBusinessPer1k": 1.5, "targetFreePer1k": 0.08, "targetBusinessPer1k": 0.08},
        "renames": {},
        "transform": _transform_ig_search,
    },
    "apify/instagram-hashtag-scraper": {
        "platform": "Instagram",
        "target": "deepmine/instagram-hashtag-scraper",
        "pricing": {"currentFreePer1k": 2.6, "currentBusinessPer1k": 1.9, "targetFreePer1k": 0.1, "targetBusinessPer1k": 0.1},
        "renames": {},
    },
    "apify/instagram-comment-scraper": {
        "platform": "Instagram",
        "target": "deepmine/instagram-comments-scraper",
        "pricing": {"currentFreePer1k": 2.6, "currentBusinessPer1k": 1.9, "targetFreePer1k": 0.09, "targetBusinessPer1k": 0.07},
        "renames": {},
    },
    "steadyfetch/instagram-reel-transcript-scraper": {
        "platform": "Instagram",
        "target": "deepmine/instagram-reel-transcript-scraper",
        "pricing": {"currentFreePer1k": 15.0, "currentBusinessPer1k": 10.0, "targetFreePer1k": 0.45, "targetBusinessPer1k": 0.29},
        "renames": {"resultsLimit": "maxReelsPerProfile"},
        "transform": _transform_ig_reel_transcript,
    },
    "apidojo/instagram-scraper": {
        "platform": "Instagram",
        "target": "deepmine/instagram-reels-search",
        "pricing": {"currentFreePer1k": 0.5, "currentBusinessPer1k": 0.47, "targetFreePer1k": 0.65, "targetBusinessPer1k": 0.49},
        "renames": {},
        "transform": _transform_ig_reels_search_apidojo,
    },
    # --- Google Maps ---
    "compass/crawler-google-places": {
        "platform": "Google Maps",
        "target": "deepmine/google-maps-scraper",
        "pricing": {"currentFreePer1k": 4.0, "currentBusinessPer1k": 1.5, "targetFreePer1k": 0.07, "targetBusinessPer1k": 0.05},
        "renames": {},
        "transform": _transform_gmaps_compass,
    },
    "lukaskrivka/google-maps-with-contact-details": {
        "platform": "Google Maps",
        "target": "deepmine/google-maps-scraper",
        "pricing": {"currentFreePer1k": 5.0, "currentBusinessPer1k": 2.1, "targetFreePer1k": 0.07, "targetBusinessPer1k": 0.05},
        "renames": {},
        "transform": _transform_gmaps_contacts,
    },
    "kaix/google-maps-places-scraper": {
        "platform": "Google Maps",
        "target": "deepmine/google-maps-scraper",
        "pricing": {"currentFreePer1k": 0.08, "currentBusinessPer1k": 0.06, "targetFreePer1k": 0.07, "targetBusinessPer1k": 0.05},
        "renames": {},
    },
    # --- TikTok ---
    "clockworks/tiktok-scraper": {
        "platform": "TikTok",
        "target": "deepmine/tiktok-scraper",
        "pricing": {"currentFreePer1k": 3.7, "currentBusinessPer1k": 1.7, "targetFreePer1k": 0.17, "targetBusinessPer1k": 0.15},
        "renames": _TIKTOK_SCRAPER_RENAMES,
        "transform": _transform_tiktok_scraper,
        "alternatives": {
            "deepmine/tiktok-search-api": {
                "pricing": {"targetFreePer1k": 0.15, "targetBusinessPer1k": 0.12},
                "note": "Keyword, hashtag and creator search jobs; reads the same input as-is.",
            },
        },
    },
    "clockworks/tiktok-profile-scraper": {
        "platform": "TikTok",
        "target": "deepmine/tiktok-profile-videos",
        "pricing": {"currentFreePer1k": 3.0, "currentBusinessPer1k": 1.0, "targetFreePer1k": 0.099, "targetBusinessPer1k": 0.089},
        "renames": {
            "resultsPerPage": "maxVideosPerProfile",
            "profileScrapeSections": "profileSections",
            "oldestPostDateUnified": "postedAfter",
            "newestPostDate": "postedBefore",
            "leastDiggs": "minLikes",
            "mostDiggs": "maxLikes",
        },
    },
    "apidojo/tiktok-scraper": {
        "platform": "TikTok",
        "target": "deepmine/tiktok-scraper",
        "pricing": {"currentFreePer1k": 0.3, "currentBusinessPer1k": 0.291, "targetFreePer1k": 0.17, "targetBusinessPer1k": 0.15},
        "renames": {},
        "alternatives": {
            "deepmine/tiktok-search-api": {
                "pricing": {"targetFreePer1k": 0.15, "targetBusinessPer1k": 0.12},
                "note": "Keyword, hashtag and creator search jobs; reads the same input as-is.",
            },
        },
    },
    "apidojo/tiktok-profile-scraper": {
        "platform": "TikTok",
        "target": "deepmine/tiktok-scraper",
        "pricing": {"currentFreePer1k": 0.3, "currentBusinessPer1k": 0.291, "targetFreePer1k": 0.17, "targetBusinessPer1k": 0.15},
        "renames": {},
    },
    # --- Facebook & Meta Ad Library ---
    "apify/facebook-posts-scraper": {
        "platform": "Facebook",
        "target": "deepmine/facebook-posts-scraper",
        "pricing": {"currentFreePer1k": 5.0, "currentBusinessPer1k": 2.0, "targetFreePer1k": 0.45, "targetBusinessPer1k": 0.34},
        "renames": {},
        "transform": _transform_fb_posts,
        "alternatives": {
            "deepmine/facebook-scraper": {
                "pricing": {"targetFreePer1k": 0.99, "targetBusinessPer1k": 0.69},
                "transform": _transform_fb_posts,
                "note": "Page tracker with reactions by type, keyword search and opt-in comments; reads the same input as-is.",
            },
        },
    },
    "apify/facebook-pages-scraper": {
        "platform": "Facebook",
        "target": "deepmine/facebook-pages-scraper",
        "pricing": {"currentFreePer1k": 12.0, "currentBusinessPer1k": 5.4, "targetFreePer1k": 0.89, "targetBusinessPer1k": 0.65},
        "renames": {"urls": "startUrls"},
    },
    "apify/facebook-comments-scraper": {
        "platform": "Facebook",
        "target": "deepmine/facebook-comments-scraper",
        "pricing": {"currentFreePer1k": 2.5, "currentBusinessPer1k": 1.4, "targetFreePer1k": 0.15, "targetBusinessPer1k": 0.12},
        "renames": {},
    },
    "apify/facebook-groups-scraper": {
        "platform": "Facebook",
        "target": "deepmine/facebook-groups-scraper",
        "pricing": {"currentFreePer1k": 5.0, "currentBusinessPer1k": 2.6, "targetFreePer1k": 0.42, "targetBusinessPer1k": 0.22},
        "renames": {},
    },
    "apify/facebook-reels-scraper": {
        "platform": "Facebook",
        "target": "deepmine/facebook-reels-scraper",
        "pricing": {"currentFreePer1k": 5.0, "currentBusinessPer1k": 3.16, "targetFreePer1k": 0.35, "targetBusinessPer1k": 0.25},
        "renames": {},
    },
    "apify/facebook-ads-scraper": {
        "platform": "Meta Ad Library",
        "target": "deepmine/meta-ad-library",
        "pricing": {"currentFreePer1k": 5.8, "currentBusinessPer1k": 3.4, "targetFreePer1k": 0.13, "targetBusinessPer1k": 0.1},
        "renames": {
            "urls": "startUrls",
            "resultsLimit": "maxAdsPerQuery",
            "isDetailsPerAd": "includeAdDetails",
        },
        "transform": _transform_meta_ads,
    },
    "curious_coder/facebook-ads-library-scraper": {
        "platform": "Meta Ad Library",
        "target": "deepmine/meta-ad-library",
        "pricing": {"currentFreePer1k": 0.75, "currentBusinessPer1k": 0.75, "targetFreePer1k": 0.13, "targetBusinessPer1k": 0.1},
        "renames": {
            "urls": "startUrls",
            "count": "maxAdsPerQuery",
            "limitPerSource": "maxAdsPerQuery",
            "scrapeAdDetails": "includeAdDetails",
        },
        "transform": _transform_meta_ads,
    },
    # --- YouTube ---
    "streamers/youtube-scraper": {
        "platform": "YouTube",
        "target": "deepmine/youtube-scraper",
        "pricing": {"currentFreePer1k": 4.0, "currentBusinessPer1k": 2.4, "targetFreePer1k": 0.25, "targetBusinessPer1k": 0.19},
        "renames": {},
        "transform": _transform_youtube,
    },
    "apidojo/youtube-scraper": {
        "platform": "YouTube",
        "target": "deepmine/youtube-scraper",
        "pricing": {"currentFreePer1k": 0.5, "currentBusinessPer1k": 0.485, "targetFreePer1k": 0.25, "targetBusinessPer1k": 0.19},
        "renames": {},
        "transform": _transform_youtube_apidojo,
    },
    "pintostudio/youtube-transcript-scraper": {
        "platform": "YouTube",
        "target": "deepmine/youtube-transcript-scraper",
        "pricing": {"currentFreePer1k": 10.0, "currentBusinessPer1k": 10.0, "targetFreePer1k": 0.39, "targetBusinessPer1k": 0.29},
        "renames": {},
        "transform": _transform_youtube_transcript,
    },
    "starvibe/youtube-video-transcript": {
        "platform": "YouTube",
        "target": "deepmine/youtube-transcript-scraper",
        "pricing": {"currentFreePer1k": 5.0, "currentBusinessPer1k": 5.0, "targetFreePer1k": 0.39, "targetBusinessPer1k": 0.29},
        "renames": {},
        "transform": _transform_youtube_transcript,
    },
    # --- LinkedIn ---
    "harvestapi/linkedin-post-search": {
        "platform": "LinkedIn",
        "target": "deepmine/linkedin-post-search",
        "pricing": {"currentFreePer1k": 2.0, "currentBusinessPer1k": 1.5, "targetFreePer1k": 0.32, "targetBusinessPer1k": 0.23},
        "renames": {"scrapeComments": "includeComments"},
        "transform": _transform_linkedin_posts_harvest,
    },
    "apimaestro/linkedin-posts-search-scraper-no-cookies": {
        "platform": "LinkedIn",
        "target": "deepmine/linkedin-post-search",
        "pricing": {"currentFreePer1k": 5.0, "currentBusinessPer1k": 5.0, "targetFreePer1k": 0.32, "targetBusinessPer1k": 0.23},
        "renames": {
            "total_posts": "maxPosts",
            "date_filter": "postedLimit",
            "sort_type": "sortBy",
        },
        "transform": _transform_linkedin_posts_apimaestro,
    },
    "harvestapi/linkedin-profile-scraper": {
        "platform": "LinkedIn",
        "target": "deepmine/linkedin-profile-scraper",
        "pricing": {"currentFreePer1k": 4.0, "currentBusinessPer1k": 3.2, "targetFreePer1k": 0.29, "targetBusinessPer1k": 0.29},
        "renames": {
            "queries": "profileUrls",
            "urls": "profileUrls",
        },
        "transform": _transform_linkedin_profile,
    },
    "curious_coder/linkedin-jobs-scraper": {
        "platform": "LinkedIn",
        "target": "deepmine/linkedin-jobs-search",
        "pricing": {"currentFreePer1k": 2.0, "currentBusinessPer1k": 1.0, "targetFreePer1k": 0.055, "targetBusinessPer1k": 0.049},
        "renames": {
            "urls": "searchUrls",
            "count": "maxResults",
            "scrapeCompany": "includeCompanyDetails",
        },
        "transform": _transform_linkedin_jobs_urls,
    },
    "bebity/linkedin-jobs-scraper": {
        "platform": "LinkedIn",
        "target": "deepmine/linkedin-jobs-search",
        "pricing": {"currentFreePer1k": 1.5, "currentBusinessPer1k": 1.0, "targetFreePer1k": 0.055, "targetBusinessPer1k": 0.049},
        "renames": {
            "title": "keywords",
            "rows": "maxResults",
            "publishedAt": "postedWithin",
        },
    },
    "valig/linkedin-jobs-scraper": {
        "platform": "LinkedIn",
        "target": "deepmine/linkedin-jobs-search",
        "pricing": {"currentFreePer1k": 0.4, "currentBusinessPer1k": 0.28, "targetFreePer1k": 0.055, "targetBusinessPer1k": 0.049},
        "renames": {},
    },
    "kaix/linkedin-jobs-scraper": {
        "platform": "LinkedIn",
        "target": "deepmine/linkedin-jobs-search",
        "pricing": {"currentFreePer1k": 0.06, "currentBusinessPer1k": 0.05, "targetFreePer1k": 0.055, "targetBusinessPer1k": 0.049},
        "renames": {},
    },
    # --- Reddit ---
    "trudax/reddit-scraper-lite": {
        "platform": "Reddit",
        "target": "deepmine/reddit-scraper",
        "pricing": {"currentFreePer1k": 1.8, "currentBusinessPer1k": 1.0, "targetFreePer1k": 0.07, "targetBusinessPer1k": 0.05},
        "renames": {},
        "transform": _transform_reddit,
    },
    "trudax/reddit-scraper": {
        "platform": "Reddit",
        "target": "deepmine/reddit-scraper",
        "pricing": {"currentFreePer1k": 0.1, "currentBusinessPer1k": 0.1, "targetFreePer1k": 0.07, "targetBusinessPer1k": 0.05},
        "renames": {},
        "transform": _transform_reddit,
    },
    "automation-lab/reddit-scraper": {
        "platform": "Reddit",
        "target": "deepmine/reddit-scraper",
        "pricing": {"currentFreePer1k": 1.15, "currentBusinessPer1k": 0.6, "targetFreePer1k": 0.07, "targetBusinessPer1k": 0.05},
        "renames": {},
        "transform": _transform_reddit,
    },
}

DROP_IN: dict[str, str] = {src: cfg["target"] for src, cfg in MIGRATION_MAP.items()}


def _resolve_target(spec: dict[str, Any], target: str | None) -> dict[str, Any]:
    """Pick the default drop-in or a listed alternative. Alternatives read the source input as-is."""
    if target is None or normalize_actor_id(target) == spec["target"]:
        return {
            "target": spec["target"],
            "renames": spec.get("renames", {}),
            "transform": spec.get("transform"),
            "pricing": spec["pricing"],
        }
    wanted = normalize_actor_id(target)
    alt = spec.get("alternatives", {}).get(wanted)
    if alt is None:
        options = ", ".join([spec["target"], *spec.get("alternatives", {}).keys()])
        raise ValueError(f'"{wanted}" is not a listed drop-in for this Actor. Choose one of: {options}.')
    return {
        "target": wanted,
        "renames": alt.get("renames", {}),
        "transform": alt.get("transform"),
        "pricing": {
            "currentFreePer1k": spec["pricing"]["currentFreePer1k"],
            "currentBusinessPer1k": spec["pricing"]["currentBusinessPer1k"],
            **alt["pricing"],
        },
    }


def normalize_actor_id(actor_id: str) -> str:
    if not isinstance(actor_id, str):
        return ""
    clean = actor_id.strip()
    clean = re.sub(r"^https?://(?:www\.)?apify\.com/", "", clean, flags=re.IGNORECASE)
    clean = clean.rstrip("/")
    if "~" in clean and "/" not in clean:
        clean = clean.replace("~", "/", 1)
    return clean.lower()


def to_rest_actor_id(actor_id: str) -> str:
    return normalize_actor_id(actor_id).replace("/", "~", 1)


def migrate_job(
    actor_id: str,
    run_input: dict[str, Any] | None = None,
    *,
    apify_compatible: bool = True,
    target: str | None = None,
) -> dict[str, Any]:
    source_actor_id = normalize_actor_id(actor_id)
    spec = MIGRATION_MAP.get(source_actor_id)
    raw_input = run_input if isinstance(run_input, dict) else {}

    if not spec:
        return {
            "sourceActorId": source_actor_id,
            "actorId": source_actor_id,
            "restEndpoint": (
                f"https://api.apify.com/v2/acts/{to_rest_actor_id(source_actor_id)}/run-sync-get-dataset-items"
                if source_actor_id
                else None
            ),
            "matched": False,
            "platform": None,
            "input": copy.deepcopy(raw_input),
            "warnings": [f'No drop-in mapping found for "{source_actor_id}". Returning input unchanged.'],
            "pricing": None,
        }

    chosen = _resolve_target(spec, target)
    out: dict[str, Any] = {}
    renames = chosen["renames"]
    for key, value in raw_input.items():
        target_key = renames.get(key, key)
        if target_key not in out:
            out[target_key] = copy.deepcopy(value)

    warnings: list[str] = []
    transform: TransformFn | None = chosen["transform"]
    if callable(transform):
        transform(raw_input, out, warnings, {"apify_compatible": apify_compatible})

    return {
        "sourceActorId": source_actor_id,
        "actorId": chosen["target"],
        "restEndpoint": f"https://api.apify.com/v2/acts/{to_rest_actor_id(chosen['target'])}/run-sync-get-dataset-items",
        "matched": True,
        "platform": spec["platform"],
        "input": out,
        "warnings": warnings,
        "pricing": {**chosen["pricing"], "verifiedDate": PRICE_VERIFIED_DATE},
        "alternatives": [t for t in [spec["target"], *spec.get("alternatives", {})] if t != chosen["target"]],
    }


def estimate_savings(
    actor_id: str, monthly_rows: int | float, plan: str = "business", *, target: str | None = None
) -> dict[str, Any]:
    source_actor_id = normalize_actor_id(actor_id)
    spec = MIGRATION_MAP.get(source_actor_id)
    if isinstance(monthly_rows, bool) or not isinstance(monthly_rows, (int, float)) or monthly_rows < 0:
        raise ValueError("monthly_rows must be a non-negative number.")
    normalized_plan = "free" if str(plan).lower() == "free" else "business"

    if not spec:
        return {
            "matched": False,
            "sourceActorId": source_actor_id,
            "targetActorId": None,
            "plan": normalized_plan,
            "monthlyRows": monthly_rows,
            "currentMonthlyUsd": None,
            "targetMonthlyUsd": None,
            "monthlySavingsUsd": None,
            "annualSavingsUsd": None,
            "savingsPct": None,
            "verifiedDate": PRICE_VERIFIED_DATE,
        }

    chosen = _resolve_target(spec, target)
    pricing = chosen["pricing"]
    current_rate = pricing["currentFreePer1k"] if normalized_plan == "free" else pricing["currentBusinessPer1k"]
    target_rate = pricing["targetFreePer1k"] if normalized_plan == "free" else pricing["targetBusinessPer1k"]
    target_monthly = round((target_rate * monthly_rows) / 1000, 2)

    if current_rate is None:
        return {
            "matched": True,
            "sourceActorId": source_actor_id,
            "targetActorId": chosen["target"],
            "plan": normalized_plan,
            "monthlyRows": monthly_rows,
            "currentMonthlyUsd": None,
            "targetMonthlyUsd": target_monthly,
            "monthlySavingsUsd": None,
            "annualSavingsUsd": None,
            "savingsPct": None,
            "verifiedDate": PRICE_VERIFIED_DATE,
        }

    current_monthly = round((current_rate * monthly_rows) / 1000, 2)
    monthly_savings = round(current_monthly - target_monthly, 2)
    annual_savings = round(monthly_savings * 12, 2)
    savings_pct = round(((current_rate - target_rate) / current_rate) * 100, 1) if current_rate > 0 else 0.0

    return {
        "matched": True,
        "sourceActorId": source_actor_id,
        "targetActorId": chosen["target"],
        "plan": normalized_plan,
        "monthlyRows": monthly_rows,
        "currentMonthlyUsd": current_monthly,
        "targetMonthlyUsd": target_monthly,
        "monthlySavingsUsd": monthly_savings,
        "annualSavingsUsd": annual_savings,
        "savingsPct": savings_pct,
        "verifiedDate": PRICE_VERIFIED_DATE,
    }


def _run_field(run: Any, attribute: str, key: str) -> Any:
    """apify-client 3 returns a run object, apify-client 2 a dict."""
    return run[key] if isinstance(run, dict) else getattr(run, attribute)


def run_migrated(
    client: Any,
    actor_id: str,
    run_input: dict[str, Any] | None = None,
    *,
    max_total_charge_usd: Decimal = Decimal("0.5"),
    apify_compatible: bool = True,
    target: str | None = None,
) -> dict[str, Any]:
    job = migrate_job(actor_id, run_input, apify_compatible=apify_compatible, target=target)
    run = client.actor(job["actorId"]).call(
        run_input=job["input"],
        max_total_charge_usd=max_total_charge_usd,
    )
    dataset_id = _run_field(run, "default_dataset_id", "defaultDatasetId")
    items = client.dataset(dataset_id).list_items().items
    return {
        "actorId": job["actorId"],
        "status": _run_field(run, "status", "status"),
        "datasetId": dataset_id,
        "warnings": job["warnings"],
        "items": items,
    }


def _money(value: float) -> str:
    return f"${value:.2f}" if abs(round(value, 2) - value) < 1e-9 else f"${value:.3f}"


def _print_list() -> None:
    print(f"Supported Apify drop-in migrations (verified {PRICE_VERIFIED_DATE}, USD per 1k base results):\n")
    for source, spec in MIGRATION_MAP.items():
        p = spec["pricing"]
        cur = (
            f"{_money(p['currentFreePer1k'])} Free / {_money(p['currentBusinessPer1k'])} Bus"
            if p["currentFreePer1k"] is not None
            else "check Store"
        )
        tgt = f"{_money(p['targetFreePer1k'])} Free / {_money(p['targetBusinessPer1k'])} Bus"
        print(f"{spec['platform']:<16} {source} -> {spec['target']}")
        print(f"{'':<16} Current: {cur} | Drop-in: {tgt}")
        for alt_id, alt in spec.get("alternatives", {}).items():
            ap = alt["pricing"]
            print(f"{'':<16} Also: --target {alt_id} ({_money(ap['targetFreePer1k'])} Free / {_money(ap['targetBusinessPer1k'])} Bus)")


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    if not args or "--help" in args or "-h" in args:
        print(
            "\n".join(
                [
                    "Usage:",
                    "  python3 migrate.py <current-actor-id> '<input-json>' [--target deepmine/<actor>]",
                    "  python3 migrate.py --list",
                    "  python3 migrate.py --estimate <current-actor-id> <monthly-rows> [--plan free|business] [--target deepmine/<actor>]",
                    "  APIFY_TOKEN=... python3 migrate.py --run <current-actor-id> '<input-json>' [--max-charge 0.5] [--target deepmine/<actor>]",
                ]
            )
        )
        return 0

    target: str | None = None
    if "--target" in args:
        idx = args.index("--target")
        if idx + 1 >= len(args):
            print("--target needs a deepmine Actor ID.", file=sys.stderr)
            return 1
        target = args[idx + 1]
        args = args[:idx] + args[idx + 2 :]

    if args[0] == "--list":
        _print_list()
        return 0

    if args[0] == "--estimate":
        if len(args) < 3:
            print("Usage: python3 migrate.py --estimate <current-actor-id> <monthly-rows> [--plan free|business]", file=sys.stderr)
            return 1
        actor_id = args[1]
        rows = float(args[2])
        plan = args[args.index("--plan") + 1] if "--plan" in args and args.index("--plan") + 1 < len(args) else "business"
        try:
            est = estimate_savings(actor_id, int(rows) if rows.is_integer() else rows, plan, target=target)
        except ValueError as err:
            print(str(err), file=sys.stderr)
            return 1
        print(json.dumps(est, indent=2))
        return 0

    if args[0] == "--run":
        if len(args) < 2:
            print("Usage: APIFY_TOKEN=... python3 migrate.py --run <current-actor-id> '<input-json>'", file=sys.stderr)
            return 1
        token = os.environ.get("APIFY_TOKEN")
        if not token:
            print("Set APIFY_TOKEN in your environment to run against the Apify API.", file=sys.stderr)
            return 1
        actor_id = args[1]
        raw_json = args[2] if len(args) > 2 and not args[2].startswith("--") else "{}"
        charge = Decimal(args[args.index("--max-charge") + 1]) if "--max-charge" in args else Decimal("0.5")
        from apify_client import ApifyClient

        client = ApifyClient(token)
        result = run_migrated(client, actor_id, json.loads(raw_json), max_total_charge_usd=charge, target=target)
        print(f"{result['actorId']}: {result['status']}, {len(result['items'])} items")
        return 0

    actor_id = args[0]
    raw_json = args[1] if len(args) > 1 else "{}"
    try:
        job = migrate_job(actor_id, json.loads(raw_json), target=target)
    except ValueError as err:
        print(str(err), file=sys.stderr)
        return 1
    print(json.dumps(job, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
