#!/usr/bin/env node
/**
 * apify-drop-in-migrator (Node.js ESM)
 *
 * Translate legacy Apify Actor IDs and input JSON payloads into drop-in
 * Preternix (deepmine/*) Actors across Instagram, Google Maps, TikTok,
 * Facebook/Meta, YouTube, and LinkedIn.
 *
 * Verified Store list prices: December 11, 2026 (USD per 1,000 results, base tier).
 */

import { pathToFileURL } from 'node:url';

export const PRICE_VERIFIED_DATE = '2026-12-11';

function toStringArray(value) {
  if (Array.isArray(value)) {
    return value
      .map((item) => {
        if (typeof item === 'string') return item.trim();
        if (item && typeof item === 'object' && typeof item.url === 'string') {
          return item.url.trim();
        }
        return '';
      })
      .filter(Boolean);
  }
  if (typeof value === 'string' && value.trim()) {
    return [value.trim()];
  }
  return [];
}

function toRequestObjects(value) {
  if (!Array.isArray(value)) {
    if (typeof value === 'string' && value.trim()) return [{ url: value.trim() }];
    return [];
  }
  return value
    .map((item) => {
      if (typeof item === 'string' && item.trim()) return { url: item.trim() };
      if (item && typeof item === 'object' && typeof item.url === 'string' && item.url.trim()) {
        return { ...item, url: item.url.trim() };
      }
      return null;
    })
    .filter(Boolean);
}

const GMAPS_AREA_KEYS = ['locationQuery', 'city', 'county', 'state', 'postalCode', 'countryCode'];

// True when allPlacesNoSearchAction is the whole job but no area is named, which the Actor refuses.
function gmapsSweepNeedsArea(src) {
  if (!src.allPlacesNoSearchAction) return false;
  const jobKeys = ['searchStringsArray', 'categoryFilterWords', 'placeIds', 'startUrls'];
  if (jobKeys.some((key) => toStringArray(src[key]).length > 0)) return false;
  if (GMAPS_AREA_KEYS.some((key) => typeof src[key] === 'string' && src[key].trim())) return false;
  const geo = src.customGeolocation;
  if (geo && typeof geo === 'object' && !Array.isArray(geo)) return false;
  return toStringArray(src.locations).length === 0;
}

function mergeUniqueStrings(existing, incoming) {
  const seen = new Set();
  const out = [];
  for (const item of [...toStringArray(existing), ...toStringArray(incoming)]) {
    if (!seen.has(item)) {
      seen.add(item);
      out.push(item);
    }
  }
  return out;
}

const TIKTOK_SCRAPER_RENAMES = {
  postURLs: 'startUrls',
  resultsPerPage: 'resultsPerInput',
  profileScrapeSections: 'profileSections',
  oldestPostDateUnified: 'postedAfter',
  newestPostDate: 'postedBefore',
  leastDiggs: 'minLikes',
  mostDiggs: 'maxLikes',
  videoSearchSorting: 'sortOrder',
  videoSearchDateFilter: 'datePosted',
  shouldDownloadSubtitles: 'includeSubtitles',
};

export const MIGRATION_MAP = Object.freeze({
  // --- Instagram ---
  'apify/instagram-scraper': {
    platform: 'Instagram',
    target: 'deepmine/instagram-scraper',
    pricing: { currentFreePer1k: 2.7, currentBusinessPer1k: 1.5, targetFreePer1k: 1.15, targetBusinessPer1k: 0.69 },
    renames: {},
  },
  'apify/instagram-profile-scraper': {
    platform: 'Instagram',
    target: 'deepmine/instagram-profile-scraper',
    pricing: { currentFreePer1k: 2.6, currentBusinessPer1k: 1.6, targetFreePer1k: 1.09, targetBusinessPer1k: 0.49 },
    renames: { resultsLimit: 'maxResults' },
    transform(src, out) {
      if (src.includeAboutSection === true) {
        delete out.includeAboutSection;
        out.includeDetails = true;
        out.includeContactDetails = true;
      } else if ('includeAboutSection' in out) {
        delete out.includeAboutSection;
      }
      if ('usernames' in out) {
        out.usernames = toStringArray(out.usernames);
      }
    },
  },
  'apify/instagram-reel-scraper': {
    platform: 'Instagram',
    target: 'deepmine/instagram-reels-scraper',
    pricing: { currentFreePer1k: 2.6, currentBusinessPer1k: 1.0, targetFreePer1k: 0.69, targetBusinessPer1k: 0.39 },
    renames: {
      resultsLimit: 'maxReelsPerProfile',
      includeDownloadedVideo: 'includeVideoUrl',
    },
    transform(src, out, warnings) {
      if ('username' in out || 'usernames' in out || 'directUrls' in out) {
        const merged = mergeUniqueStrings(
          out.profiles,
          [
            ...toStringArray(out.username),
            ...toStringArray(out.usernames),
            ...toStringArray(out.directUrls),
          ],
        );
        delete out.username;
        delete out.usernames;
        delete out.directUrls;
        if (merged.length) out.profiles = merged;
      }
      if (src.includeSharesCount === true) {
        warnings.push(
          'includeSharesCount is accepted at $0 extra charge; public runs do not expose logged-in share counts.',
        );
      }
    },
  },
  'apify/instagram-search-scraper': {
    platform: 'Instagram',
    target: 'deepmine/instagram-search-scraper',
    pricing: { currentFreePer1k: 2.7, currentBusinessPer1k: 1.5, targetFreePer1k: 0.59, targetBusinessPer1k: 0.35 },
    renames: { enhanceUserSearchWithFacebookPage: 'enhancedDetails' },
  },
  'apify/instagram-hashtag-scraper': {
    platform: 'Instagram',
    target: 'deepmine/instagram-hashtag-scraper',
    pricing: { currentFreePer1k: 2.6, currentBusinessPer1k: 1.9, targetFreePer1k: 0.49, targetBusinessPer1k: 0.29 },
    renames: {},
  },
  'apify/instagram-comment-scraper': {
    platform: 'Instagram',
    target: 'deepmine/instagram-comments-scraper',
    pricing: { currentFreePer1k: 2.6, currentBusinessPer1k: 1.9, targetFreePer1k: 0.25, targetBusinessPer1k: 0.15 },
    renames: {},
  },
  'steadyfetch/instagram-reel-transcript-scraper': {
    platform: 'Instagram',
    target: 'deepmine/instagram-reel-transcript-scraper',
    pricing: { currentFreePer1k: 15.0, currentBusinessPer1k: 10.0, targetFreePer1k: 0.75, targetBusinessPer1k: 0.5 },
    renames: { resultsLimit: 'maxReelsPerProfile' },
    transform(src, out) {
      if ('urls' in out || 'reelUrls' in out || 'username' in out) {
        const merged = mergeUniqueStrings(out.profiles, [
          ...toStringArray(out.urls),
          ...toStringArray(out.reelUrls),
          ...toStringArray(out.username),
        ]);
        delete out.urls;
        delete out.reelUrls;
        delete out.username;
        if (merged.length) out.profiles = merged;
      }
      if (!('includeTranscript' in out)) {
        out.includeTranscript = true;
      }
    },
  },

  // --- Google Maps ---
  'compass/crawler-google-places': {
    platform: 'Google Maps',
    target: 'deepmine/google-maps-scraper',
    pricing: { currentFreePer1k: 4.0, currentBusinessPer1k: 1.5, targetFreePer1k: 0.09, targetBusinessPer1k: 0.05 },
    renames: {},
    transform(src, out, warnings) {
      if ('maxLeadsEnrichmentDepartments' in out || 'scrapeContacts' in src) {
        out.scrapeContacts = src.scrapeContacts !== false;
        delete out.maxLeadsEnrichmentDepartments;
      }
      if (gmapsSweepNeedsArea(src)) {
        warnings.push(
          'allPlacesNoSearchAction sweeps every place in an area: add locationQuery, city, state, postalCode, ' +
            'countryCode or customGeolocation, or the run stops without charging.',
        );
      }
    },
  },
  'lukaskrivka/google-maps-with-contact-details': {
    platform: 'Google Maps',
    target: 'deepmine/google-maps-scraper',
    pricing: { currentFreePer1k: 5.0, currentBusinessPer1k: 2.1, targetFreePer1k: 0.09, targetBusinessPer1k: 0.05 },
    renames: {},
    transform(src, out) {
      if (!('scrapeContacts' in out)) {
        out.scrapeContacts = true;
      }
    },
  },

  // --- TikTok ---
  'clockworks/tiktok-scraper': {
    platform: 'TikTok',
    target: 'deepmine/tiktok-scraper',
    pricing: { currentFreePer1k: 3.7, currentBusinessPer1k: 1.7, targetFreePer1k: 0.28, targetBusinessPer1k: 0.19 },
    renames: TIKTOK_SCRAPER_RENAMES,
    transform(src, out) {
      if (!('outputFormat' in src) && Object.keys(TIKTOK_SCRAPER_RENAMES).some((key) => key in src)) {
        out.outputFormat = 'clockworks';
      }
    },
  },
  'clockworks/tiktok-profile-scraper': {
    platform: 'TikTok',
    target: 'deepmine/tiktok-profile-videos',
    pricing: { currentFreePer1k: 3.0, currentBusinessPer1k: 1.0, targetFreePer1k: 0.22, targetBusinessPer1k: 0.14 },
    renames: {
      resultsPerPage: 'maxVideosPerProfile',
      profileScrapeSections: 'profileSections',
      oldestPostDateUnified: 'postedAfter',
      newestPostDate: 'postedBefore',
      leastDiggs: 'minLikes',
      mostDiggs: 'maxLikes',
    },
  },

  // --- Facebook & Meta Ad Library ---
  'apify/facebook-posts-scraper': {
    platform: 'Facebook',
    target: 'deepmine/facebook-posts-scraper',
    pricing: { currentFreePer1k: 5.0, currentBusinessPer1k: 2.0, targetFreePer1k: 0.89, targetBusinessPer1k: 0.49 },
    renames: {},
    transform(src, out, _warnings, options) {
      if (options.apifyCompatible !== false && !('apifyCompatible' in out)) {
        out.apifyCompatible = true;
      }
    },
  },
  'apify/facebook-pages-scraper': {
    platform: 'Facebook',
    target: 'deepmine/facebook-pages-scraper',
    pricing: { currentFreePer1k: 12.0, currentBusinessPer1k: 5.4, targetFreePer1k: 0.99, targetBusinessPer1k: 0.65 },
    renames: { urls: 'startUrls' },
  },
  'apify/facebook-comments-scraper': {
    platform: 'Facebook',
    target: 'deepmine/facebook-comments-scraper',
    pricing: { currentFreePer1k: 2.5, currentBusinessPer1k: 1.4, targetFreePer1k: 0.29, targetBusinessPer1k: 0.19 },
    renames: {},
  },
  'apify/facebook-groups-scraper': {
    platform: 'Facebook',
    target: 'deepmine/facebook-groups-scraper',
    pricing: { currentFreePer1k: 5.0, currentBusinessPer1k: 2.6, targetFreePer1k: 0.49, targetBusinessPer1k: 0.22 },
    renames: {},
  },
  'apify/facebook-reels-scraper': {
    platform: 'Facebook',
    target: 'deepmine/facebook-reels-scraper',
    pricing: { currentFreePer1k: 5.0, currentBusinessPer1k: 3.16, targetFreePer1k: 1.39, targetBusinessPer1k: 0.79 },
    renames: {},
  },
  'apify/facebook-ads-scraper': {
    platform: 'Meta Ad Library',
    target: 'deepmine/meta-ad-library',
    pricing: { currentFreePer1k: 5.8, currentBusinessPer1k: 3.4, targetFreePer1k: 0.14, targetBusinessPer1k: 0.1 },
    renames: {
      urls: 'startUrls',
      resultsLimit: 'maxAdsPerQuery',
      isDetailsPerAd: 'includeAdDetails',
    },
    transform(_src, out) {
      if ('startUrls' in out) {
        out.startUrls = toRequestObjects(out.startUrls);
      }
    },
  },
  'curious_coder/facebook-ads-library-scraper': {
    platform: 'Meta Ad Library',
    target: 'deepmine/meta-ad-library',
    pricing: { currentFreePer1k: 0.75, currentBusinessPer1k: 0.75, targetFreePer1k: 0.14, targetBusinessPer1k: 0.1 },
    renames: {
      urls: 'startUrls',
      count: 'maxAdsPerQuery',
      limitPerSource: 'maxAdsPerQuery',
      scrapeAdDetails: 'includeAdDetails',
    },
    transform(_src, out) {
      if ('startUrls' in out) {
        out.startUrls = toRequestObjects(out.startUrls);
      }
    },
  },

  // --- YouTube ---
  'streamers/youtube-scraper': {
    platform: 'YouTube',
    target: 'deepmine/youtube-scraper',
    pricing: { currentFreePer1k: 4.0, currentBusinessPer1k: 2.4, targetFreePer1k: 0.29, targetBusinessPer1k: 0.19 },
    renames: {},
    transform(src, out) {
      if ('downloadSubtitles' in out) {
        const wantSubs = Boolean(src.downloadSubtitles);
        delete out.downloadSubtitles;
        if (wantSubs && !('subtitlesMode' in out)) {
          out.subtitlesMode = 'ALWAYS_SUBTITLES';
        }
      }
    },
  },
  'pintostudio/youtube-transcript-scraper': {
    platform: 'YouTube',
    target: 'deepmine/youtube-transcript-scraper',
    pricing: { currentFreePer1k: 10.0, currentBusinessPer1k: 10.0, targetFreePer1k: 0.49, targetBusinessPer1k: 0.29 },
    renames: {},
    transform(_src, out) {
      const merged = mergeUniqueStrings(out.urls, [
        ...toStringArray(out.videoUrl),
        ...toStringArray(out.videoUrls),
        ...toStringArray(out.startUrls),
      ]);
      delete out.videoUrl;
      delete out.videoUrls;
      delete out.startUrls;
      if (merged.length) out.urls = merged;
      if (typeof out.language === 'string' && out.language.trim()) {
        out.languages = mergeUniqueStrings(out.languages, [out.language.trim()]);
        delete out.language;
      }
    },
  },
  'starvibe/youtube-video-transcript': {
    platform: 'YouTube',
    target: 'deepmine/youtube-transcript-scraper',
    pricing: { currentFreePer1k: 5.0, currentBusinessPer1k: 5.0, targetFreePer1k: 0.49, targetBusinessPer1k: 0.29 },
    renames: {},
    transform(_src, out) {
      const merged = mergeUniqueStrings(out.urls, [
        ...toStringArray(out.youtube_url),
        ...toStringArray(out.videoUrl),
        ...toStringArray(out.videoUrls),
        ...toStringArray(out.startUrls),
      ]);
      delete out.youtube_url;
      delete out.videoUrl;
      delete out.videoUrls;
      delete out.startUrls;
      if (merged.length) out.urls = merged;
      if (typeof out.language === 'string' && out.language.trim()) {
        out.languages = mergeUniqueStrings(out.languages, [out.language.trim()]);
        delete out.language;
      }
    },
  },

  // --- LinkedIn ---
  'harvestapi/linkedin-post-search': {
    platform: 'LinkedIn',
    target: 'deepmine/linkedin-post-search',
    pricing: { currentFreePer1k: 2.0, currentBusinessPer1k: 1.5, targetFreePer1k: 0.59, targetBusinessPer1k: 0.29 },
    renames: {
      scrapeComments: 'includeComments',
    },
    transform(src, out, warnings) {
      for (const secretKey of ['cookie', 'cookies', 'li_at']) {
        if (secretKey in out) {
          delete out[secretKey];
          warnings.push(`Removed ${secretKey}: deepmine/linkedin-post-search reads public posts without cookies or login.`);
        }
      }
      if (src.scrapeReactions === true) {
        delete out.scrapeReactions;
        warnings.push(
          'Removed scrapeReactions: reaction totals and reactionsByType are returned automatically without login; individual reactor lists require sign-in.',
        );
      } else if ('scrapeReactions' in out) {
        delete out.scrapeReactions;
      }
    },
  },
  'apimaestro/linkedin-posts-search-scraper-no-cookies': {
    platform: 'LinkedIn',
    target: 'deepmine/linkedin-post-search',
    pricing: { currentFreePer1k: 5.0, currentBusinessPer1k: 5.0, targetFreePer1k: 0.59, targetBusinessPer1k: 0.29 },
    renames: {
      total_posts: 'maxPosts',
      date_filter: 'postedLimit',
      sort_type: 'sortBy',
    },
    transform(_src, out) {
      if ('keyword' in out || 'keywords' in out) {
        const merged = mergeUniqueStrings(out.searchQueries, [
          ...toStringArray(out.keyword),
          ...toStringArray(out.keywords),
        ]);
        delete out.keyword;
        delete out.keywords;
        if (merged.length) out.searchQueries = merged;
      }
    },
  },
  'harvestapi/linkedin-profile-scraper': {
    platform: 'LinkedIn',
    target: 'deepmine/linkedin-profile-scraper',
    pricing: { currentFreePer1k: 4.0, currentBusinessPer1k: 3.2, targetFreePer1k: 1.49, targetBusinessPer1k: 0.99 },
    renames: {
      queries: 'profileUrls',
      urls: 'profileUrls',
    },
    transform(_src, out) {
      if ('profileUrls' in out) {
        out.profileUrls = toStringArray(out.profileUrls);
      }
    },
  },
  'curious_coder/linkedin-jobs-scraper': {
    platform: 'LinkedIn',
    target: 'deepmine/linkedin-jobs-search',
    pricing: { currentFreePer1k: null, currentBusinessPer1k: null, targetFreePer1k: 0.35, targetBusinessPer1k: 0.19 },
    renames: {
      urls: 'searchUrls',
      count: 'maxResults',
      scrapeCompany: 'includeCompanyDetails',
    },
    transform(_src, out) {
      if ('searchUrls' in out) {
        out.searchUrls = toStringArray(out.searchUrls);
      }
    },
  },
  'bebity/linkedin-jobs-scraper': {
    platform: 'LinkedIn',
    target: 'deepmine/linkedin-jobs-search',
    pricing: { currentFreePer1k: null, currentBusinessPer1k: null, targetFreePer1k: 0.35, targetBusinessPer1k: 0.19 },
    renames: {
      title: 'keywords',
      rows: 'maxResults',
      publishedAt: 'postedWithin',
    },
  },
});

export const DROP_IN = Object.freeze(
  Object.fromEntries(Object.entries(MIGRATION_MAP).map(([src, cfg]) => [src, cfg.target])),
);

export function normalizeActorId(actorId) {
  if (typeof actorId !== 'string') return '';
  let clean = actorId.trim();
  clean = clean.replace(/^https?:\/\/(?:www\.)?apify\.com\//i, '');
  clean = clean.replace(/\/+$/, '');
  if (clean.includes('~') && !clean.includes('/')) {
    clean = clean.replace('~', '/');
  }
  return clean.toLowerCase();
}

export function toRestActorId(actorId) {
  return normalizeActorId(actorId).replace('/', '~');
}

export function migrateJob(actorId, input = {}, options = {}) {
  const sourceActorId = normalizeActorId(actorId);
  const spec = MIGRATION_MAP[sourceActorId];
  const rawInput = input && typeof input === 'object' && !Array.isArray(input) ? input : {};

  if (!spec) {
    return {
      sourceActorId,
      actorId: sourceActorId,
      restEndpoint: sourceActorId
        ? `https://api.apify.com/v2/acts/${toRestActorId(sourceActorId)}/run-sync-get-dataset-items`
        : null,
      matched: false,
      platform: null,
      input: structuredClone(rawInput),
      warnings: [`No drop-in mapping found for "${sourceActorId}". Returning input unchanged.`],
      pricing: null,
    };
  }

  const out = {};
  const renames = spec.renames ?? {};
  for (const [key, value] of Object.entries(rawInput)) {
    const targetKey = renames[key] ?? key;
    if (!(targetKey in out)) {
      out[targetKey] = structuredClone(value);
    }
  }

  const warnings = [];
  if (typeof spec.transform === 'function') {
    spec.transform(rawInput, out, warnings, options);
  }

  return {
    sourceActorId,
    actorId: spec.target,
    restEndpoint: `https://api.apify.com/v2/acts/${toRestActorId(spec.target)}/run-sync-get-dataset-items`,
    matched: true,
    platform: spec.platform,
    input: out,
    warnings,
    pricing: { ...spec.pricing, verifiedDate: PRICE_VERIFIED_DATE },
  };
}

export function estimateSavings(actorId, monthlyRows, plan = 'business') {
  const sourceActorId = normalizeActorId(actorId);
  const spec = MIGRATION_MAP[sourceActorId];
  const rows = Number(monthlyRows);
  if (!Number.isFinite(rows) || rows < 0) {
    throw new RangeError('monthlyRows must be a non-negative finite number.');
  }
  const normalizedPlan = String(plan).toLowerCase() === 'free' ? 'free' : 'business';

  if (!spec) {
    return {
      matched: false,
      sourceActorId,
      targetActorId: null,
      plan: normalizedPlan,
      monthlyRows: rows,
      currentMonthlyUsd: null,
      targetMonthlyUsd: null,
      monthlySavingsUsd: null,
      annualSavingsUsd: null,
      savingsPct: null,
      verifiedDate: PRICE_VERIFIED_DATE,
    };
  }

  const currentRate = normalizedPlan === 'free' ? spec.pricing.currentFreePer1k : spec.pricing.currentBusinessPer1k;
  const targetRate = normalizedPlan === 'free' ? spec.pricing.targetFreePer1k : spec.pricing.targetBusinessPer1k;
  const targetMonthlyUsd = Number(((targetRate * rows) / 1000).toFixed(2));

  if (currentRate === null || currentRate === undefined) {
    return {
      matched: true,
      sourceActorId,
      targetActorId: spec.target,
      plan: normalizedPlan,
      monthlyRows: rows,
      currentMonthlyUsd: null,
      targetMonthlyUsd,
      monthlySavingsUsd: null,
      annualSavingsUsd: null,
      savingsPct: null,
      verifiedDate: PRICE_VERIFIED_DATE,
    };
  }

  const currentMonthlyUsd = Number(((currentRate * rows) / 1000).toFixed(2));
  const monthlySavingsUsd = Number((currentMonthlyUsd - targetMonthlyUsd).toFixed(2));
  const annualSavingsUsd = Number((monthlySavingsUsd * 12).toFixed(2));
  const savingsPct = currentRate > 0 ? Number((((currentRate - targetRate) / currentRate) * 100).toFixed(1)) : 0;

  return {
    matched: true,
    sourceActorId,
    targetActorId: spec.target,
    plan: normalizedPlan,
    monthlyRows: rows,
    currentMonthlyUsd,
    targetMonthlyUsd,
    monthlySavingsUsd,
    annualSavingsUsd,
    savingsPct,
    verifiedDate: PRICE_VERIFIED_DATE,
  };
}

export async function runMigrated(client, actorId, input = {}, { maxTotalChargeUsd = 0.5, ...migrateOptions } = {}) {
  const job = migrateJob(actorId, input, migrateOptions);
  const run = await client.actor(job.actorId).call(job.input, { maxTotalChargeUsd });
  const { items } = await client.dataset(run.defaultDatasetId).listItems();
  return {
    actorId: job.actorId,
    status: run.status,
    datasetId: run.defaultDatasetId,
    warnings: job.warnings,
    items,
  };
}

function printList() {
  console.log(`Supported Apify drop-in migrations (verified ${PRICE_VERIFIED_DATE}, USD per 1k base results):\n`);
  for (const [source, spec] of Object.entries(MIGRATION_MAP)) {
    const cur =
      spec.pricing.currentFreePer1k !== null
        ? `$${spec.pricing.currentFreePer1k.toFixed(2)} Free / $${spec.pricing.currentBusinessPer1k.toFixed(2)} Bus`
        : 'check Store';
    const tgt = `$${spec.pricing.targetFreePer1k.toFixed(2)} Free / $${spec.pricing.targetBusinessPer1k.toFixed(2)} Bus`;
    console.log(`${spec.platform.padEnd(16)} ${source} -> ${spec.target}`);
    console.log(`${''.padEnd(16)} Current: ${cur} | Drop-in: ${tgt}`);
  }
}

async function runCli(argv) {
  if (!argv.length || argv.includes('--help') || argv.includes('-h')) {
    console.log(
      [
        'Usage:',
        '  node migrate.mjs <current-actor-id> \'<input-json>\'',
        '  node migrate.mjs --list',
        '  node migrate.mjs --estimate <current-actor-id> <monthly-rows> [--plan free|business]',
        '  APIFY_TOKEN=... node migrate.mjs --run <current-actor-id> \'<input-json>\' [--max-charge 0.5]',
      ].join('\n'),
    );
    return 0;
  }

  if (argv[0] === '--list') {
    printList();
    return 0;
  }

  if (argv[0] === '--estimate') {
    const actorId = argv[1];
    const rows = Number(argv[2]);
    const planIdx = argv.indexOf('--plan');
    const plan = planIdx !== -1 ? argv[planIdx + 1] : 'business';
    if (!actorId || !Number.isFinite(rows)) {
      console.error('Usage: node migrate.mjs --estimate <current-actor-id> <monthly-rows> [--plan free|business]');
      return 1;
    }
    console.log(JSON.stringify(estimateSavings(actorId, rows, plan), null, 2));
    return 0;
  }

  if (argv[0] === '--run') {
    const actorId = argv[1];
    const rawJson = argv[2] ?? '{}';
    const chargeIdx = argv.indexOf('--max-charge');
    const maxTotalChargeUsd = chargeIdx !== -1 ? Number(argv[chargeIdx + 1]) : 0.5;
    if (!actorId) {
      console.error('Usage: APIFY_TOKEN=... node migrate.mjs --run <current-actor-id> \'<input-json>\'');
      return 1;
    }
    if (!process.env.APIFY_TOKEN) {
      console.error('Set APIFY_TOKEN in your environment to run against the Apify API.');
      return 1;
    }
    const { ApifyClient } = await import('apify-client');
    const client = new ApifyClient({ token: process.env.APIFY_TOKEN });
    const result = await runMigrated(client, actorId, JSON.parse(rawJson), { maxTotalChargeUsd });
    console.log(`${result.actorId}: ${result.status}, ${result.items.length} items`);
    return 0;
  }

  const [actorId, rawJson = '{}'] = argv;
  const parsed = JSON.parse(rawJson);
  console.log(JSON.stringify(migrateJob(actorId, parsed), null, 2));
  return 0;
}

if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  runCli(process.argv.slice(2))
    .then((code) => {
      process.exitCode = code;
    })
    .catch((err) => {
      console.error(err.message);
      process.exitCode = 1;
    });
}
