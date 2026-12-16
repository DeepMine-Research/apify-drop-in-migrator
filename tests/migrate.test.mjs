import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import { execFileSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';

import {
  DROP_IN,
  MIGRATION_MAP,
  PRICE_VERIFIED_DATE,
  estimateSavings,
  migrateJob,
  normalizeActorId,
  toRestActorId,
} from '../migrate.mjs';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const REPO_ROOT = path.resolve(__dirname, '..');

test('catalog covers all 36 legacy Actors with verified Dec 13 2026 date', () => {
  assert.equal(PRICE_VERIFIED_DATE, '2026-12-13');
  assert.equal(Object.keys(MIGRATION_MAP).length, 36);
  assert.equal(Object.keys(DROP_IN).length, 36);

  for (const [source, spec] of Object.entries(MIGRATION_MAP)) {
    assert.ok(source.includes('/'), `${source} should use owner/name format`);
    assert.ok(spec.target.startsWith('deepmine/'), `${spec.target} should target deepmine/*`);
    assert.ok(spec.pricing.targetFreePer1k > 0);
    assert.ok(spec.pricing.targetBusinessPer1k > 0);
    assert.ok(spec.pricing.targetBusinessPer1k <= spec.pricing.targetFreePer1k);
    for (const [altId, alt] of Object.entries(spec.alternatives ?? {})) {
      assert.ok(altId.startsWith('deepmine/'), `${altId} should target deepmine/*`);
      assert.notEqual(altId, spec.target);
      assert.ok(alt.pricing.targetFreePer1k > 0 && alt.pricing.targetBusinessPer1k > 0);
      assert.ok(alt.pricing.targetBusinessPer1k <= alt.pricing.targetFreePer1k);
    }
  }
});

test('normalizeActorId handles slash, tilde, URLs, and casing', () => {
  assert.equal(normalizeActorId('compass/crawler-google-places'), 'compass/crawler-google-places');
  assert.equal(normalizeActorId('compass~crawler-google-places'), 'compass/crawler-google-places');
  assert.equal(normalizeActorId('https://apify.com/Apify/Instagram-Reel-Scraper/'), 'apify/instagram-reel-scraper');
  assert.equal(toRestActorId('deepmine/google-maps-scraper'), 'deepmine~google-maps-scraper');
});

test('Instagram Reels migrates cleanly with verified $2.60 / $1.00 pricing', () => {
  const original = {
    username: ['natgeo', 'nasa'],
    resultsLimit: 25,
    includeDownloadedVideo: true,
    includeSharesCount: true,
    skipTrialReels: false,
  };
  const snapshot = structuredClone(original);

  const result = migrateJob('apify/instagram-reel-scraper', original);
  assert.deepEqual(original, snapshot, 'caller input must not be mutated');
  assert.equal(result.matched, true);
  assert.equal(result.actorId, 'deepmine/instagram-reels-scraper');
  assert.equal(
    result.restEndpoint,
    'https://api.apify.com/v2/acts/deepmine~instagram-reels-scraper/run-sync-get-dataset-items',
  );
  assert.deepEqual(result.input, {
    profiles: ['natgeo', 'nasa'],
    maxReelsPerProfile: 25,
    includeVideoUrl: true,
    includeSharesCount: true,
    skipTrialReels: false,
  });
  assert.equal(result.pricing.currentFreePer1k, 2.6);
  assert.equal(result.pricing.currentBusinessPer1k, 1.0);
  assert.equal(result.pricing.targetFreePer1k, 0.69);
  assert.equal(result.pricing.targetBusinessPer1k, 0.39);
  assert.equal(result.warnings.length, 1);
});

test('Instagram Profile, Search, Scraper, Hashtag, Comments, and Reel Transcripts translate cleanly', () => {
  const profile = migrateJob('apify/instagram-profile-scraper', {
    usernames: 'natgeo',
    resultsLimit: 10,
    includeAboutSection: true,
  });
  assert.equal(profile.actorId, 'deepmine/instagram-profile-scraper');
  assert.deepEqual(profile.input, {
    usernames: ['natgeo'],
    maxResults: 10,
    includeDetails: true,
    includeContactDetails: true,
  });

  const search = migrateJob('apify/instagram-search-scraper', {
    search: 'coffee',
    searchType: 'user',
    searchLimit: 30,
    enhanceUserSearchWithFacebookPage: true,
  });
  assert.equal(search.actorId, 'deepmine/instagram-scraper');
  assert.equal(search.input.resultsType, 'details');
  assert.equal(search.input.searchType, 'user');
  assert.equal('enhanceUserSearchWithFacebookPage' in search.input, false);

  const general = migrateJob('apify/instagram-scraper', {
    directUrls: ['https://www.instagram.com/natgeo/'],
    resultsType: 'posts',
    resultsLimit: 20,
  });
  assert.equal(general.actorId, 'deepmine/instagram-scraper');
  assert.equal(general.input.resultsType, 'posts');

  const hashtag = migrateJob('apify/instagram-hashtag-scraper', { hashtags: ['coffee'], resultsLimit: 30 });
  assert.equal(hashtag.actorId, 'deepmine/instagram-hashtag-scraper');
  assert.deepEqual(hashtag.input.hashtags, ['coffee']);

  const comments = migrateJob('apify/instagram-comment-scraper', {
    directUrls: ['https://www.instagram.com/p/C123456/'],
    resultsLimit: 50,
  });
  assert.equal(comments.actorId, 'deepmine/instagram-comments-scraper');

  const transcript = migrateJob('steadyfetch/instagram-reel-transcript-scraper', {
    reelUrls: ['https://www.instagram.com/reel/ABC123/'],
    resultsLimit: 5,
  });
  assert.equal(transcript.actorId, 'deepmine/instagram-reel-transcript-scraper');
  assert.deepEqual(transcript.input.profiles, ['https://www.instagram.com/reel/ABC123/']);
  assert.equal(transcript.input.includeTranscript, true);
  assert.equal(transcript.input.maxReelsPerProfile, 5);
});

test('Google Maps Compass and Contact Details translate cleanly', () => {
  const compass = migrateJob('compass/crawler-google-places', {
    searchStringsArray: ['dentist'],
    locationQuery: 'Austin, TX, USA',
    maxCrawledPlacesPerSearch: 200,
    placeMinimumStars: 'four',
    website: 'withWebsite',
    skipClosedPlaces: true,
    maxLeadsEnrichmentDepartments: 3,
  });
  assert.equal(compass.actorId, 'deepmine/google-maps-scraper');
  assert.equal(compass.input.scrapeContacts, true);
  assert.equal('maxLeadsEnrichmentDepartments' in compass.input, false);
  assert.equal(compass.input.locationQuery, 'Austin, TX, USA');

  const contacts = migrateJob('lukaskrivka/google-maps-with-contact-details', {
    searchStringsArray: ['plumber'],
    locationQuery: 'Denver, CO',
    maxCrawledPlacesPerSearch: 100,
  });
  assert.equal(contacts.actorId, 'deepmine/google-maps-scraper');
  assert.equal(contacts.input.scrapeContacts, true);
});

test('Google Maps allPlacesNoSearchAction passes through as an area sweep', () => {
  const sweep = { allPlacesNoSearchAction: 'all_places_no_search_ocr' };
  // deepmine/google-maps-scraper runs allPlacesNoSearchAction as an area sweep, so it passes through.
  const swept = migrateJob('compass/crawler-google-places', { ...sweep, locationQuery: 'Austin, TX' });
  assert.equal(swept.input.allPlacesNoSearchAction, 'all_places_no_search_ocr');
  assert.deepEqual(swept.warnings, []);
  for (const area of [
    { city: 'Austin', state: 'TX' },
    { countryCode: 'us' },
    { customGeolocation: { type: 'Point', coordinates: [-97.74, 30.27] } },
    { searchStringsArray: ['cafe'] },
    { startUrls: [{ url: 'https://www.google.com/maps/search/cafe' }] },
  ]) {
    assert.deepEqual(migrateJob('compass/crawler-google-places', { ...sweep, ...area }).warnings, [], JSON.stringify(area));
  }

  // Without an area or anything to search, the Actor stops the run, so the translator says why.
  const bare = migrateJob('compass/crawler-google-places', { ...sweep, locationQuery: '  ' });
  assert.equal(bare.warnings.length, 1);
  assert.match(bare.warnings[0], /every place in an area/);
  assert.doesNotMatch(bare.warnings[0], /not supported/);
  assert.deepEqual(migrateJob('compass/crawler-google-places', { allPlacesNoSearchAction: '' }).warnings, []);
});

test('TikTok Scraper and TikTok Profile Scraper translate Clockworks keys', () => {
  const allInOne = migrateJob('clockworks/tiktok-scraper', {
    hashtags: ['booktok'],
    postURLs: ['https://www.tiktok.com/@zachking/video/123'],
    resultsPerPage: 50,
    profileScrapeSections: ['videos'],
    oldestPostDateUnified: '30 days',
    leastDiggs: 1000,
    shouldDownloadSubtitles: true,
  });
  assert.equal(allInOne.actorId, 'deepmine/tiktok-scraper');
  assert.deepEqual(allInOne.input, {
    hashtags: ['booktok'],
    startUrls: ['https://www.tiktok.com/@zachking/video/123'],
    resultsPerInput: 50,
    profileSections: ['videos'],
    postedAfter: '30 days',
    minLikes: 1000,
    includeSubtitles: true,
    outputFormat: 'clockworks',
  });

  const profile = migrateJob('clockworks/tiktok-profile-scraper', {
    profiles: ['zachking'],
    resultsPerPage: 40,
    oldestPostDateUnified: '2026-10-01',
  });
  assert.equal(profile.actorId, 'deepmine/tiktok-profile-videos');
  assert.deepEqual(profile.input, {
    profiles: ['zachking'],
    maxVideosPerProfile: 40,
    postedAfter: '2026-10-01',
  });
});

test('TikTok Scraper defaults outputFormat to clockworks only for omitted format with Clockworks keys', () => {
  const migrateTikTok = (input) => migrateJob('clockworks/tiktok-scraper', input).input;

  // Published BookTok example.
  assert.deepEqual(
    migrateTikTok({ hashtags: ['booktok'], resultsPerPage: 50, oldestPostDateUnified: '7 days', leastDiggs: 1000 }),
    { hashtags: ['booktok'], resultsPerInput: 50, postedAfter: '7 days', minLikes: 1000, outputFormat: 'clockworks' },
  );

  // Date-less Clockworks input.
  assert.deepEqual(migrateTikTok({ hashtags: ['booktok'], resultsPerPage: 30, leastDiggs: 500 }), {
    hashtags: ['booktok'],
    resultsPerInput: 30,
    minLikes: 500,
    outputFormat: 'clockworks',
  });

  // Explicit choices, including invalid ones, pass through untouched.
  for (const outputFormat of ['native', 'auto', 'clockworks', 'invalid', null]) {
    assert.deepEqual(migrateTikTok({ hashtags: ['booktok'], resultsPerPage: 50, outputFormat }), {
      hashtags: ['booktok'],
      resultsPerInput: 50,
      outputFormat,
    });
  }

  // Pure native payloads stay native.
  const native = { hashtags: ['booktok'], resultsPerInput: 50, postedAfter: '7 days', minLikes: 1000 };
  assert.deepEqual(migrateTikTok(native), native);
  assert.deepEqual(migrateTikTok({}), {});

  // Mixed Clockworks and native limits keep current rename precedence.
  assert.deepEqual(migrateTikTok({ hashtags: ['booktok'], resultsPerPage: 20, resultsPerInput: 5, maxItems: 100 }), {
    hashtags: ['booktok'],
    resultsPerInput: 20,
    maxItems: 100,
    outputFormat: 'clockworks',
  });

  // The caller's input object is not mutated.
  const original = { hashtags: ['booktok'], resultsPerPage: 50 };
  migrateJob('clockworks/tiktok-scraper', original);
  assert.deepEqual(original, { hashtags: ['booktok'], resultsPerPage: 50 });

  // TikTok Profile Scraper mapping is unaffected.
  assert.deepEqual(
    migrateJob('clockworks/tiktok-profile-scraper', { profiles: ['zachking'], resultsPerPage: 40 }).input,
    { profiles: ['zachking'], maxVideosPerProfile: 40 },
  );
});

test('Facebook Posts, Pages, Comments, Groups, Reels, and Meta Ad Library translate cleanly', () => {
  const posts = migrateJob('apify/facebook-posts-scraper', {
    startUrls: [{ url: 'https://www.facebook.com/NASA' }],
    resultsLimit: 40,
    onlyPostsNewerThan: '2026-11-01',
    captionText: true,
  });
  assert.equal(posts.actorId, 'deepmine/facebook-posts-scraper');
  assert.equal(posts.input.apifyCompatible, true);

  const postsNative = migrateJob(
    'apify/facebook-posts-scraper',
    { startUrls: [{ url: 'https://www.facebook.com/NASA' }] },
    { apifyCompatible: false },
  );
  assert.equal('apifyCompatible' in postsNative.input, false);

  const pages = migrateJob('apify/facebook-pages-scraper', {
    urls: [{ url: 'https://www.facebook.com/NASA' }],
  });
  assert.equal(pages.actorId, 'deepmine/facebook-pages-scraper');
  assert.deepEqual(pages.input.startUrls, [{ url: 'https://www.facebook.com/NASA' }]);

  assert.equal(migrateJob('apify/facebook-comments-scraper', { resultsLimit: 50 }).actorId, 'deepmine/facebook-comments-scraper');
  assert.equal(migrateJob('apify/facebook-groups-scraper', { resultsLimit: 50 }).actorId, 'deepmine/facebook-groups-scraper');
  assert.equal(migrateJob('apify/facebook-reels-scraper', { resultsLimit: 50 }).actorId, 'deepmine/facebook-reels-scraper');

  const apifyAds = migrateJob('apify/facebook-ads-scraper', {
    startUrls: ['https://www.facebook.com/ads/library/?q=coffee'],
    resultsLimit: 100,
    isDetailsPerAd: true,
  });
  assert.equal(apifyAds.actorId, 'deepmine/meta-ad-library');
  assert.deepEqual(apifyAds.input.startUrls, [{ url: 'https://www.facebook.com/ads/library/?q=coffee' }]);
  assert.equal(apifyAds.input.maxAdsPerQuery, 100);
  assert.equal(apifyAds.input.includeAdDetails, true);

  const curiousAds = migrateJob('curious_coder/facebook-ads-library-scraper', {
    urls: [{ url: 'https://www.facebook.com/ads/library/?q=protein' }],
    count: 200,
  });
  assert.equal(curiousAds.actorId, 'deepmine/meta-ad-library');
  assert.deepEqual(curiousAds.input.startUrls, [{ url: 'https://www.facebook.com/ads/library/?q=protein' }]);
  assert.equal(curiousAds.input.maxAdsPerQuery, 200);
});

test('YouTube Scraper and Transcript Scrapers translate cleanly', () => {
  const yt = migrateJob('streamers/youtube-scraper', {
    searchQueries: ['n8n workflow'],
    maxResults: 20,
    downloadSubtitles: true,
    subtitlesLanguage: 'en',
  });
  assert.equal(yt.actorId, 'deepmine/youtube-scraper');
  assert.equal(yt.input.subtitlesMode, 'ALWAYS_SUBTITLES');
  assert.equal('downloadSubtitles' in yt.input, false);

  // deepmine/youtube-scraper accepts subtitlesMode NONE or ALWAYS_SUBTITLES (default NONE).
  const migrateYouTube = (input) => migrateJob('streamers/youtube-scraper', input).input;
  assert.deepEqual(migrateYouTube({ searchQueries: ['n8n'], downloadSubtitles: false }), { searchQueries: ['n8n'] });
  assert.deepEqual(migrateYouTube({ searchQueries: ['n8n'] }), { searchQueries: ['n8n'] });
  assert.deepEqual(migrateYouTube({ downloadSubtitles: true, subtitlesMode: 'NONE' }), { subtitlesMode: 'NONE' });
  assert.deepEqual(migrateYouTube({ downloadSubtitles: false, subtitlesMode: 'ALWAYS_SUBTITLES' }), {
    subtitlesMode: 'ALWAYS_SUBTITLES',
  });

  const pinto = migrateJob('pintostudio/youtube-transcript-scraper', {
    videoUrl: 'https://www.youtube.com/watch?v=dQw4w9WgXcQ',
    language: 'en',
  });
  assert.equal(pinto.actorId, 'deepmine/youtube-transcript-scraper');
  assert.deepEqual(pinto.input.urls, ['https://www.youtube.com/watch?v=dQw4w9WgXcQ']);
  assert.deepEqual(pinto.input.languages, ['en']);

  const starvibe = migrateJob('starvibe/youtube-video-transcript', {
    youtube_url: 'https://www.youtube.com/watch?v=abc123',
    startUrls: [{ url: 'https://www.youtube.com/watch?v=xyz789' }],
  });
  assert.equal(starvibe.actorId, 'deepmine/youtube-transcript-scraper');
  assert.deepEqual(starvibe.input.urls, [
    'https://www.youtube.com/watch?v=abc123',
    'https://www.youtube.com/watch?v=xyz789',
  ]);
});

test('LinkedIn Posts, Profiles, and Jobs translate cleanly and strip cookies', () => {
  const harvestPosts = migrateJob('harvestapi/linkedin-post-search', {
    searchQueries: ['b2b sales'],
    maxPosts: 25,
    postedLimit: 'week',
    scrapeComments: true,
    scrapeReactions: true,
    li_at: 'FAKE_SESSION_COOKIE',
  });
  assert.equal(harvestPosts.actorId, 'deepmine/linkedin-post-search');
  assert.equal(harvestPosts.input.includeComments, true);
  assert.equal('li_at' in harvestPosts.input, false);
  assert.equal('scrapeReactions' in harvestPosts.input, false);
  assert.equal(harvestPosts.warnings.length, 2);

  const apiMaestro = migrateJob('apimaestro/linkedin-posts-search-scraper-no-cookies', {
    keyword: 'AI agents',
    total_posts: 30,
    date_filter: 'week',
    sort_type: 'date',
  });
  assert.equal(apiMaestro.actorId, 'deepmine/linkedin-post-search');
  assert.deepEqual(apiMaestro.input, {
    searchQueries: ['AI agents'],
    maxPosts: 30,
    postedLimit: 'week',
    sortBy: 'date',
  });

  const profile = migrateJob('harvestapi/linkedin-profile-scraper', {
    queries: ['https://www.linkedin.com/in/example'],
  });
  assert.equal(profile.actorId, 'deepmine/linkedin-profile-scraper');
  assert.deepEqual(profile.input.profileUrls, ['https://www.linkedin.com/in/example']);

  const jobsCurious = migrateJob('curious_coder/linkedin-jobs-scraper', {
    urls: [{ url: 'https://www.linkedin.com/jobs/search/?keywords=backend' }],
    count: 50,
    scrapeCompany: true,
  });
  assert.equal(jobsCurious.actorId, 'deepmine/linkedin-jobs-search');
  assert.deepEqual(jobsCurious.input, {
    searchUrls: ['https://www.linkedin.com/jobs/search/?keywords=backend'],
    maxResults: 50,
    includeCompanyDetails: true,
  });

  const jobsBebity = migrateJob('bebity/linkedin-jobs-scraper', {
    title: 'Staff Engineer',
    location: 'United States',
    rows: 100,
    publishedAt: 'r604800',
  });
  assert.equal(jobsBebity.actorId, 'deepmine/linkedin-jobs-search');
  assert.deepEqual(jobsBebity.input, {
    keywords: 'Staff Engineer',
    location: 'United States',
    maxResults: 100,
    postedWithin: 'r604800',
  });
});

test('unknown Actor passes through without throwing', () => {
  const unknown = migrateJob('other/custom-actor', { foo: 'bar' });
  assert.equal(unknown.matched, false);
  assert.equal(unknown.actorId, 'other/custom-actor');
  assert.deepEqual(unknown.input, { foo: 'bar' });
  assert.equal(unknown.warnings.length, 1);
});

test('estimateSavings computes accurate Business and Free savings', () => {
  const reels = estimateSavings('apify/instagram-reel-scraper', 100_000, 'business');
  assert.equal(reels.currentMonthlyUsd, 100);
  assert.equal(reels.targetMonthlyUsd, 39);
  assert.equal(reels.monthlySavingsUsd, 61);
  assert.equal(reels.annualSavingsUsd, 732);
  assert.equal(reels.savingsPct, 61);

  const maps = estimateSavings('compass/crawler-google-places', 1_000_000, 'business');
  assert.equal(maps.currentMonthlyUsd, 1500);
  assert.equal(maps.targetMonthlyUsd, 50);
  assert.equal(maps.monthlySavingsUsd, 1450);

  const jobs = estimateSavings('curious_coder/linkedin-jobs-scraper', 100_000, 'business');
  assert.equal(jobs.matched, true);
  assert.equal(jobs.currentMonthlyUsd, 100);
  assert.equal(jobs.targetMonthlyUsd, 4.9);
  assert.equal(jobs.monthlySavingsUsd, 95.1);

  // Kai's base rate is within a cent of ours: the estimate must show the small real gap, never a big one.
  const kai = estimateSavings('kaix/linkedin-jobs-scraper', 100_000, 'business');
  assert.equal(kai.currentMonthlyUsd, 5);
  assert.equal(kai.targetMonthlyUsd, 4.9);
  assert.ok(kai.monthlySavingsUsd > 0 && kai.monthlySavingsUsd < 0.2);
  assert.ok(kai.savingsPct > 0 && kai.savingsPct < 3);

  const fbAlt = estimateSavings('apify/facebook-posts-scraper', 100_000, 'business', { target: 'deepmine/facebook-scraper' });
  assert.equal(fbAlt.targetActorId, 'deepmine/facebook-scraper');
  assert.equal(fbAlt.currentMonthlyUsd, 200);
  assert.equal(fbAlt.targetMonthlyUsd, 69);
});

test('hot-swap mappings for Kai, API Dojo, Valig, Trudax and Automation Lab pass input through', () => {
  const cases = [
    ['kaix/google-maps-places-scraper', 'deepmine/google-maps-scraper', { query: 'dentist', location: 'Austin, TX', maxResults: 10, includeContacts: true }],
    ['apidojo/tiktok-scraper', 'deepmine/tiktok-scraper', { keywords: ['street food'], maxItems: 20, sortType: 'RELEVANCE' }],
    ['apidojo/tiktok-profile-scraper', 'deepmine/tiktok-scraper', { usernames: ['nasa'], maxPostsPerProfile: 10, until: '2026-12-01' }],
    ['valig/linkedin-jobs-scraper', 'deepmine/linkedin-jobs-search', { keywords: 'data engineer', location: 'United States', limit: 50 }],
    ['kaix/linkedin-jobs-scraper', 'deepmine/linkedin-jobs-search', { queries: ['data engineer'], maxJobs: 50, fetchDetails: true }],
    ['automation-lab/reddit-scraper', 'deepmine/reddit-scraper', { urls: ['https://www.reddit.com/r/technology/'], timeFilter: 'week', maxPostsPerSource: 10 }],
  ];
  for (const [source, target, input] of cases) {
    const job = migrateJob(source, input);
    assert.equal(job.matched, true, source);
    assert.equal(job.actorId, target, source);
    assert.deepEqual(job.input, input, `${source} input should pass through unchanged`);
    assert.equal(job.pricing.verifiedDate, '2026-12-13');
  }

  const reddit = migrateJob('trudax/reddit-scraper-lite', { searches: ['crm software'], maxItems: 20, sessionToken: 'secret' });
  assert.deepEqual(reddit.input, { searches: ['crm software'], maxItems: 20 });
  assert.equal(reddit.warnings.length, 1);
  assert.match(reddit.warnings[0], /sessionToken/);

  const yt = migrateJob('apidojo/youtube-scraper', {
    startUrls: ['https://www.youtube.com/@TED', { url: 'https://www.youtube.com/watch?v=abc' }],
    keywords: ['pixel art'],
    maxItems: 40,
  });
  assert.equal(yt.actorId, 'deepmine/youtube-scraper');
  assert.deepEqual(yt.input.startUrls, [{ url: 'https://www.youtube.com/@TED' }, { url: 'https://www.youtube.com/watch?v=abc' }]);
  assert.deepEqual(yt.input.keywords, ['pixel art']);

  const igDojo = migrateJob('apidojo/instagram-scraper', { startUrls: ['https://www.instagram.com/nasa/reels/'], maxItems: 20 });
  assert.equal(igDojo.actorId, 'deepmine/instagram-reels-search');
  assert.equal(igDojo.warnings.length, 1);
  assert.ok(igDojo.pricing.targetFreePer1k > igDojo.pricing.currentFreePer1k, 'API Dojo lists lower; pricing must show it');
});

test('target option selects a listed alternative drop-in and rejects unknown ones', () => {
  const search = migrateJob('clockworks/tiktok-scraper', { searchQueries: ['street food'], resultsPerPage: 20 }, { target: 'deepmine/tiktok-search-api' });
  assert.equal(search.actorId, 'deepmine/tiktok-search-api');
  assert.deepEqual(search.input, { searchQueries: ['street food'], resultsPerPage: 20 });
  assert.equal(search.pricing.currentBusinessPer1k, 1.7);
  assert.equal(search.pricing.targetBusinessPer1k, 0.17);
  assert.deepEqual(search.alternatives, ['deepmine/tiktok-scraper']);

  const fb = migrateJob('apify/facebook-posts-scraper', { startUrls: [{ url: 'https://www.facebook.com/nasa' }] }, { target: 'deepmine~facebook-scraper' });
  assert.equal(fb.actorId, 'deepmine/facebook-scraper');
  assert.equal(fb.input.apifyCompatible, true);

  const reels = migrateJob('apify/instagram-reel-scraper', { username: ['nasa'], resultsLimit: 12 }, { target: 'deepmine/instagram-reels-search' });
  assert.deepEqual(reels.input, { username: ['nasa'], resultsLimit: 12 });

  const same = migrateJob('clockworks/tiktok-scraper', { hashtags: ['booktok'], resultsPerPage: 5 }, { target: 'deepmine/tiktok-scraper' });
  assert.equal(same.actorId, 'deepmine/tiktok-scraper');
  assert.equal(same.input.outputFormat, 'clockworks');

  assert.throws(() => migrateJob('clockworks/tiktok-scraper', {}, { target: 'deepmine/nope' }), /not a listed drop-in/);
  assert.throws(() => estimateSavings('compass/crawler-google-places', 10, 'business', { target: 'deepmine/tiktok-scraper' }), /not a listed drop-in/);

  const cli = execFileSync(
    process.execPath,
    [path.join(REPO_ROOT, 'migrate.mjs'), 'apidojo/tiktok-scraper', '{"keywords":["podcast"]}', '--target', 'deepmine/tiktok-search-api'],
    { encoding: 'utf8' },
  );
  assert.equal(JSON.parse(cli).actorId, 'deepmine/tiktok-search-api');
});

test('CLI outputs valid JSON for translation and savings estimate', () => {
  const out = execFileSync(
    process.execPath,
    [
      path.join(REPO_ROOT, 'migrate.mjs'),
      'clockworks/tiktok-scraper',
      '{"hashtags":["ai"],"resultsPerPage":20}',
    ],
    { encoding: 'utf8' },
  );
  const parsed = JSON.parse(out);
  assert.equal(parsed.actorId, 'deepmine/tiktok-scraper');
  assert.equal(parsed.input.resultsPerInput, 20);

  const estOut = execFileSync(
    process.execPath,
    [path.join(REPO_ROOT, 'migrate.mjs'), '--estimate', 'pintostudio/youtube-transcript-scraper', '100000'],
    { encoding: 'utf8' },
  );
  const est = JSON.parse(estOut);
  assert.equal(est.monthlySavingsUsd, 971);
});

test('all 5 n8n workflow JSON templates are valid, capped, token-free, and target deepmine/*', () => {
  const templatesDir = path.join(REPO_ROOT, 'n8n-templates');
  const expected = {
    'google-maps-b2b-lead-enricher.json': 'deepmine~google-maps-scraper',
    'instagram-reels-competitor-monitor.json': 'deepmine~instagram-reels-scraper',
    'meta-ad-library-spy.json': 'deepmine~meta-ad-library',
    'youtube-transcript-ai-pipeline.json': 'deepmine~youtube-transcript-scraper',
    'tiktok-viral-trend-tracker.json': 'deepmine~tiktok-scraper',
  };

  for (const [filename, expectedSlug] of Object.entries(expected)) {
    const raw = fs.readFileSync(path.join(templatesDir, filename), 'utf8');
    assert.ok(!raw.includes('\u2014'), `${filename} must not contain em dashes`);
    assert.ok(!/apify_api_[A-Za-z0-9]{10,}/.test(raw), `${filename} must not contain hardcoded Apify tokens`);
    assert.ok(!/sk-[A-Za-z0-9_-]{12,}/.test(raw), `${filename} must not contain hardcoded API keys`);
    assert.ok(!/xox[baprs]-[A-Za-z0-9-]+/.test(raw), `${filename} must not contain hardcoded Slack tokens`);

    const wf = JSON.parse(raw);
    assert.ok(Array.isArray(wf.nodes) && wf.nodes.length >= 10, `${filename} should have workflow nodes`);
    const nodeNames = new Set(wf.nodes.map((n) => n.name));
    assert.equal(nodeNames.size, wf.nodes.length, `${filename} node names must be unique`);

    const startNode = wf.nodes.find((n) => n.name === 'Start Actor');
    assert.ok(startNode, `${filename} missing Start Actor node`);
    assert.ok(
      startNode.parameters.url.includes(`/acts/${expectedSlug}/runs`),
      `${filename} Start Actor URL must reference ${expectedSlug}`,
    );
    assert.ok(
      startNode.parameters.url.includes('maxTotalChargeUsd='),
      `${filename} Start Actor URL must include maxTotalChargeUsd`,
    );
    assert.doesNotThrow(() => JSON.parse(startNode.parameters.jsonBody), `${filename} Start Actor jsonBody must parse`);

    for (const [fromNode, conn] of Object.entries(wf.connections)) {
      assert.ok(nodeNames.has(fromNode), `${filename} connection source ${fromNode} not found`);
      for (const branch of conn.main ?? []) {
        for (const edge of branch) {
          assert.ok(nodeNames.has(edge.node), `${filename} connection target ${edge.node} not found`);
        }
      }
    }
  }
});
