#!/usr/bin/env node
/**
 * Kyro Learn article engine: the code half. Claude does the research and writing (learn/RUNBOOK.md); this file keeps
 * the engine's memory and enforces the rules, so a run can't skip them.
 *
 *   node learn/engine/learn.mjs brief [--now ISO] [--write]   what this run should do
 *   ... idea add '<json>' | idea set <id> <status> [note] | idea list
 *   ... trend add '<json>'                                     one-way feed for the kyro-media ad engine
 *   ... refresh <slug> <finding>                               record a weekly re-check ("up to date" or what changed)
 *   ... build <work.md>                                        markdown draft → draft JSON (printed)
 *   ... check <work.md|draft.json>                             every rule; exit 1 with the problems
 *   ... save <work.md|draft.json>                              check, then write learn/drafts/<slug>.json
 *   ... live <slug|url>...                                     record articles seen on the live site
 *   ... snapshot <kyro checkout root>                          refresh the site snapshot and the vendored checks
 *   ... snapshot-from <staged seo dir> <staged learn.ts>       the same, from files staged off the owner's PC
 *   ... sync plan <pc-listing.json> | sync compare <staged dir> | sync prepare <out dir> <slug>... | sync done <slug>...
 *   ... log '<json>' | status
 *
 * The engine never talks to the live site and never publishes: drafts are files that reach Kyro with a deploy, and
 * only the owner's approval in the Owner portal puts an article live.
 */
import { createHash } from 'node:crypto';
import { copyFileSync, existsSync, mkdirSync, mkdtempSync, readFileSync, readdirSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { basename, dirname, join, resolve } from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';

const HERE = dirname(fileURLToPath(import.meta.url));
const ROOT = resolve(HERE, '..');
export const paths = {
  state: process.env.LEARN_STATE ?? join(ROOT, 'state'),
  drafts: process.env.LEARN_DRAFTS ?? join(ROOT, 'drafts'),
  vendor: process.env.LEARN_VENDOR ?? join(HERE, 'vendor'),
};

// ---------------------------------------------------------------- state
const file = (name) => join(paths.state, name);
export function load(name, fallback) {
  try { return JSON.parse(readFileSync(file(name), 'utf8')); } catch { return structuredClone(fallback); }
}
export function save(name, value) {
  mkdirSync(paths.state, { recursive: true });
  writeFileSync(file(name), JSON.stringify(value, null, 2) + '\n');
}
const DEFAULT_SETTINGS = {
  paused: false,
  timezone: 'America/Toronto',
  writeHours: [12, 13, 14, 15],
  weeklyDrafts: 3,
  perRun: 1,
  backlogCap: 6,
  minScore: 55,
  fastLaneScore: 80,
  pcDraftsDir: 'C:\\Users\\LitJo\\OneDrive\\Desktop\\FantoCodes\\BiggerProjects\\Kyro\\apps\\web\\content\\learn\\drafts',
};
export const settings = () => ({ ...DEFAULT_SETTINGS, ...load('settings.json', {}) });
const sha = (s) => createHash('sha256').update(s.replace(/\r/g, '')).digest('hex');
const today = (now = new Date()) => now.toISOString().slice(0, 10);
const DAY = 86_400_000;

async function rules() {
  return import(pathToFileURL(join(paths.vendor, 'learn.ts')).href);
}

// ---------------------------------------------------------------- overlap
const STOP = new Set('a an and are as at be best by can discord do does for from get guide how i in is it its make my of on or server servers should the to use vs what when which why with you your'.split(' '));
export const tokens = (s) => new Set(String(s).toLowerCase().replace(/\|.*$/, '').match(/[a-z0-9]+/g)?.filter((w) => !STOP.has(w) && w.length > 1).map((w) => w.replace(/s$/, '')) ?? []);
export function jaccard(a, b) {
  const A = tokens(a), B = tokens(b);
  if (!A.size || !B.size) return 0;
  let n = 0;
  for (const w of A) if (B.has(w)) n++;
  return n / (A.size + B.size - n);
}
/** everything that already exists or is on its way: the site's articles plus every draft the engine saved */
function known() {
  const site = load('site.json', { articles: [], docs: [], routes: [], live: [] });
  const ledger = load('drafts.json', []);
  return [
    ...site.articles.map((a) => ({ slug: a.slug, keyword: a.keyword, title: a.h1 ?? a.title, from: 'site' })),
    ...ledger.map((d) => ({ slug: d.slug, keyword: d.keyword, title: d.title, from: 'engine' })),
  ];
}
export function overlapOf(keyword, title, exceptSlug) {
  let best = null;
  for (const k of known()) {
    if (k.slug === exceptSlug) continue;
    const score = Math.max(jaccard(keyword, k.keyword), jaccard(title, k.title));
    if (!best || score > best.score) best = { slug: k.slug, score: Math.round(score * 100) / 100, from: k.from };
  }
  return best;
}

// ---------------------------------------------------------------- ideas
const KINDS = ['how-to', 'discord-update', 'template', 'kyro-data', 'comparison'];
const clamp = (n) => Math.max(0, Math.min(5, Number(n) || 0));
export function scoreOf(s = {}) {
  return Math.round((clamp(s.demand) * 0.35 + clamp(s.fresh) * 0.2 + clamp(s.fit) * 0.3 + (5 - clamp(s.competition)) * 0.15) * 20);
}
export async function addIdea(input, now = new Date()) {
  const { LEARN_TOPICS } = await rules();
  const errors = [];
  for (const k of ['title', 'topic', 'keyword', 'kind', 'angle', 'original']) if (!String(input[k] ?? '').trim()) errors.push(`missing ${k}`);
  if (input.topic && !LEARN_TOPICS.includes(input.topic)) errors.push(`topic must be one of ${LEARN_TOPICS.join(', ')}`);
  if (input.kind && !KINDS.includes(input.kind)) errors.push(`kind must be one of ${KINDS.join(', ')}`);
  const signals = Array.isArray(input.signals) ? input.signals : [];
  if (!signals.length || !signals.every((s) => /^https:\/\/\S+$/.test(s?.url ?? ''))) errors.push('at least one signal, each with an https url you opened');
  if (errors.length) return { ok: false, errors };

  const ideas = load('ideas.json', []);
  const key = [...tokens(input.keyword)].sort().join('-');
  const dupe = ideas.find((i) => i.key === key || jaccard(i.keyword, input.keyword) >= 0.6);
  if (dupe) {
    dupe.signals = [...dupe.signals, ...signals].slice(-8);
    dupe.seen = now.toISOString();
    save('ideas.json', ideas);
    return { ok: true, merged: true, idea: dupe };
  }
  const overlap = overlapOf(input.keyword, input.title);
  const idea = {
    id: `i-${today(now).replace(/-/g, '')}-${ideas.length + 1}`,
    key, title: input.title.trim(), topic: input.topic, keyword: input.keyword.trim(), kind: input.kind,
    angle: input.angle.trim(), original: input.original.trim(), signals,
    scores: { demand: clamp(input.scores?.demand), fresh: clamp(input.scores?.fresh), fit: clamp(input.scores?.fit), competition: clamp(input.scores?.competition) },
    urgent: Boolean(input.urgent),
    at: now.toISOString(), status: 'new',
  };
  idea.score = scoreOf(idea.scores);
  if (overlap && overlap.score >= 0.5) {
    idea.status = 'covered';
    idea.note = `Overlaps /learn/${overlap.slug} (${overlap.from}). Suggest an update to that page instead.`;
  }
  ideas.push(idea);
  save('ideas.json', ideas);
  return { ok: true, idea };
}
export function setIdea(id, status, note) {
  const ideas = load('ideas.json', []);
  const i = ideas.find((x) => x.id === id);
  if (!i) return { ok: false, errors: [`no idea ${id}`] };
  if (!['new', 'drafted', 'rejected', 'covered', 'stale'].includes(status)) return { ok: false, errors: ['bad status'] };
  i.status = status;
  if (note) i.note = note;
  save('ideas.json', ideas);
  return { ok: true, idea: i };
}

// ---------------------------------------------------------------- trends (one way, to kyro-media)
export function addTrend(input, now = new Date()) {
  if (!String(input.title ?? '').trim() || !/^https:\/\/\S+$/.test(input.source ?? '')) return { ok: false, errors: ['title and an https source are required'] };
  const trends = load('trends.json', { note: 'Written by the Learn scout. Read-only for kyro-media: timely Discord topics, each with the page it came from.', items: [] });
  const cutoff = now.getTime() - 30 * DAY;
  trends.items = trends.items.filter((t) => Date.parse(t.at) >= cutoff && t.title.toLowerCase() !== input.title.trim().toLowerCase());
  trends.items.unshift({ at: now.toISOString(), title: input.title.trim(), note: String(input.note ?? '').trim(), topic: input.topic ?? null, source: input.source });
  trends.items = trends.items.slice(0, 60);
  save('trends.json', trends);
  return { ok: true, count: trends.items.length };
}

// ---------------------------------------------------------------- brief
function localHour(now, tz) {
  return Number(new Intl.DateTimeFormat('en-CA', { timeZone: tz, hour: 'numeric', hourCycle: 'h23' }).format(now));
}
export function brief(now = new Date(), forceWrite = false) {
  const s = settings();
  const ledger = load('drafts.json', []);
  const ideas = load('ideas.json', []);
  const site = load('site.json', { generatedAt: null, articles: [], live: [] });
  const t = now.getTime();
  const last7 = ledger.filter((d) => t - Date.parse(d.at) < 7 * DAY);
  // waiting for the owner: saved in the last 30 days and not seen live yet
  const backlog = ledger.filter((d) => !d.liveAt && t - Date.parse(d.at) < 30 * DAY).length;
  // news goes stale: an unwritten Discord-update idea older than three weeks is dropped
  let staled = 0;
  for (const i of ideas) if (i.status === 'new' && i.kind === 'discord-update' && t - Date.parse(i.at) > 21 * DAY) { i.status = 'stale'; staled++; }
  if (staled) save('ideas.json', ideas);
  const open = ideas.filter((i) => i.status === 'new').sort((a, b) => b.score - a.score);
  const writeRun = forceWrite || s.writeHours.includes(localHour(now, s.timezone));
  const fastToday = ledger.some((d) => d.fast && t - Date.parse(d.at) < DAY);
  const fastLane = s.paused || fastToday || backlog > s.backlogCap ? [] : open.filter((i) => i.urgent && i.score >= s.fastLaneScore).slice(0, 1).map((i) => i.id);
  let write = 0;
  if (!s.paused && writeRun) write = Math.max(0, Math.min(s.perRun, s.weeklyDrafts - last7.filter((d) => !d.fast).length, s.backlogCap - backlog));
  const ready = open.filter((i) => i.score >= s.minScore && !fastLane.includes(i.id));
  write = Math.min(write, ready.length);
  const warnings = [];
  if (!site.generatedAt) warnings.push('No site snapshot: run `snapshot` before writing.');
  else if (t - Date.parse(site.generatedAt) > 14 * DAY) warnings.push(`The site snapshot is ${Math.round((t - Date.parse(site.generatedAt)) / DAY)} days old; the PC sync run refreshes it when the laptop is online.`);
  if (backlog >= s.backlogCap) warnings.push(`${backlog} drafts are waiting for review or a deploy, so no new drafts until some go live.`);
  const weeklyRefresh = writeRun && new Intl.DateTimeFormat('en-CA', { timeZone: s.timezone, weekday: 'short' }).format(now) === 'Mon';
  return {
    now: now.toISOString(), localHour: localHour(now, s.timezone), paused: s.paused,
    mode: writeRun ? 'scout+write' : 'scout',
    write, writeIdeas: ready.slice(0, write).map((i) => i.id), fastLane,
    backlog, savedLast7: last7.length, weeklyDrafts: s.weeklyDrafts,
    topIdeas: open.slice(0, 6).map((i) => ({ id: i.id, score: i.score, title: i.title, kind: i.kind, urgent: i.urgent })),
    weeklyRefresh, refreshDue: weeklyRefresh ? refreshDue(now) : [],
    warnings,
  };
}

// ---------------------------------------------------------------- weekly refresh of live articles
/** live articles not checked against their sources in the last 28 days, oldest first (at most 3) */
export function refreshDue(now = new Date()) {
  const site = load('site.json', { articles: [], live: [] });
  const log = load('refresh.json', []);
  const last = (slug) => Math.max(0, ...log.filter((r) => r.slug === slug).map((r) => Date.parse(r.checkedAt)));
  return [...site.articles.map((a) => a.slug), ...(site.live ?? [])]
    .map((slug) => ({ slug, at: last(slug) }))
    .filter((x) => now.getTime() - x.at > 28 * DAY)
    .sort((a, b) => a.at - b.at)
    .slice(0, 3)
    .map((x) => x.slug);
}
export function recordRefresh(slug, finding, now = new Date()) {
  if (!/^[a-z0-9-]+$/.test(slug ?? '') || !String(finding ?? '').trim()) return { ok: false, errors: ['slug and a finding ("up to date" or what changed) are required'] };
  const log = load('refresh.json', []);
  log.push({ slug, checkedAt: now.toISOString(), finding: String(finding).trim(), update: !/^up to date\b/i.test(String(finding).trim()) });
  save('refresh.json', log.slice(-500));
  return { ok: true };
}

// ---------------------------------------------------------------- drafts: build, check, save
export async function build(md) {
  const { markdownToBlocks, textToFaq, textToSources } = await rules();
  const text = md.replace(/\r/g, '');
  const parts = {};
  let cur = 'meta';
  for (const line of text.split('\n')) {
    const m = line.match(/^===\s*(body|faq|sources|facts)\s*$/i);
    if (m) { cur = m[1].toLowerCase(); continue; }
    (parts[cur] ??= []).push(line);
  }
  const meta = {};
  for (const line of parts.meta ?? []) {
    const m = line.match(/^([a-z0-9]+):\s*(.*)$/i);
    if (m) meta[m[1].toLowerCase()] = m[2].trim();
  }
  const list = (v) => (v ?? '').split(',').map((x) => x.trim()).filter(Boolean);
  const facts = (parts.facts ?? []).map((l) => l.trim()).filter(Boolean).map((l) => {
    const i = l.lastIndexOf('|');
    return i < 0 ? { claim: l, source: '' } : { claim: l.slice(0, i).trim(), source: l.slice(i + 1).trim() };
  });
  return {
    slug: meta.slug ?? '', topic: meta.topic ?? '', keyword: meta.keyword ?? '', ideaId: meta.idea ?? '',
    content: {
      title: meta.title ?? '', description: meta.description ?? '', h1: meta.h1 ?? '', summary: meta.summary ?? '',
      body: markdownToBlocks((parts.body ?? []).join('\n').trim()),
      faq: textToFaq((parts.faq ?? []).join('\n')),
      sources: textToSources((parts.sources ?? []).join('\n')),
      related: list(meta.related), docs: list(meta.docs),
    },
    facts,
  };
}
async function readDraft(path) {
  const raw = readFileSync(path, 'utf8');
  return path.endsWith('.md') ? build(raw) : JSON.parse(raw);
}

const CLICHES = ['delve', "in today's", 'fast-paced', 'game-changer', 'game changer', 'unlock the power', 'unleash', 'look no further', 'in conclusion', 'navigating the', 'elevate your', 'seamless', 'ever-evolving', 'buckle up'];
const FIRST_PERSON_TESTS = /\b(we|i)\s+(tested|tried|ran|measured|benchmarked|experimented)\b|\bin our (tests?|experience|testing)\b|\bour team found\b/i;
// numbers a reader could take as a fact: prices, percentages, and anything 100 or above that isn't a year
const NUMBER_RE = /\$\s?\d[\d,.]*|\d[\d,.]*\s?%|\b\d{1,3}(?:,\d{3})+\b|\b\d{3,}\b/g;
const BLOCK_TYPES = new Set(['h2', 'h3', 'p', 'note', 'ul', 'ol', 'steps', 'table', 'template', 'kyro']);

export async function check(d) {
  const { learnProblems, learnText } = await rules();
  const site = load('site.json', { articles: [], docs: [], routes: [], live: [] });
  const ledger = load('drafts.json', []);
  const c = d.content ?? {};
  const article = { ...c, slug: d.slug, topic: d.topic, keyword: d.keyword };
  const liveSlugs = [...site.articles.map((a) => a.slug), ...(site.live ?? [])];
  const problems = learnProblems(article, {
    articleSlugs: liveSlugs,
    docSlugs: site.docs.map((x) => x.slug),
    routes: new Set([...site.routes, ...(site.live ?? []).map((s) => `/learn/${s}`)]),
  });
  const body = Array.isArray(c.body) ? c.body : [];
  for (const b of body) if (!Array.isArray(b) || !BLOCK_TYPES.has(b[0])) problems.push(`Unknown block ${JSON.stringify(b).slice(0, 60)}.`);

  // the address and search phrase must be free
  const kw = String(d.keyword ?? '').toLowerCase().trim();
  for (const a of site.articles) {
    if (a.slug === d.slug) problems.push(`/learn/${d.slug} is already an article on the site.`);
    if (a.keyword.toLowerCase() === kw) problems.push(`“${d.keyword}” is already the search phrase of /learn/${a.slug}.`);
  }
  for (const x of ledger) if (x.slug !== d.slug && x.keyword.toLowerCase() === kw) problems.push(`The engine already wrote a draft for “${d.keyword}” (/learn/${x.slug}).`);
  const ov = overlapOf(d.keyword, c.h1 ?? c.title ?? '', d.slug);
  if (ov && ov.score >= 0.6) problems.push(`Too close to /learn/${ov.slug} (overlap ${ov.score}). Make it an update to that page instead, or pick a different angle.`);

  const text = learnText(article);
  const lower = text.toLowerCase();
  for (const p of CLICHES) if (lower.includes(p)) problems.push(`Cut the filler phrase “${p}”.`);
  if (FIRST_PERSON_TESTS.test(text)) problems.push('No first-person testing claims (“we tested…”). The articles don’t claim experiments nobody ran.');

  // every price, percentage or big number needs a fact with a source the article lists
  const sourceUrls = new Set((c.sources ?? []).map((s) => s?.[1]));
  const facts = Array.isArray(d.facts) ? d.facts : [];
  for (const f of facts) if (!sourceUrls.has(f.source)) problems.push(`The fact “${String(f.claim).slice(0, 60)}” cites ${f.source || 'nothing'}, which isn’t in the article’s sources.`);
  const templates = body.filter((b) => b[0] === 'template').map((b) => b[1]?.text ?? '').join('\n');
  const factText = facts.map((f) => String(f.claim)).join('\n').replace(/\s/g, '');
  const seen = new Set();
  for (const m of text.matchAll(NUMBER_RE)) {
    const n = m[0].trim();
    if (/^(19|20)\d\d$/.test(n) || seen.has(n) || templates.includes(n)) continue;
    seen.add(n);
    if (!factText.includes(n.replace(/\s/g, ''))) problems.push(`“${n}” needs a fact line (=== facts: claim | source url) so the reviewer can check it.`);
  }
  // the Kyro box sells nothing it can't prove: no numbers, prices or limits
  for (const b of body.filter((x) => x[0] === 'kyro')) {
    const t = `${b[1]?.title ?? ''} ${b[1]?.text ?? ''}`;
    if (/\d|\$|limit/i.test(t)) problems.push('Keep numbers, prices and limits out of the Kyro box.');
  }
  const nonKyro = (c.sources ?? []).filter((s) => !/kyrohosting\.xyz/i.test(s?.[1] ?? ''));
  if (nonKyro.length < 2) problems.push('At least two sources must be outside Kyro.');
  if (new Set((c.sources ?? []).map((s) => s?.[1])).size !== (c.sources ?? []).length) problems.push('A source is listed twice.');
  if (!(c.related ?? []).length) problems.push('Link at least one related article (the hub needs the internal links).');
  return [...new Set(problems)];
}

export async function saveDraft(d, now = new Date(), { fast = false } = {}) {
  const problems = await check(d);
  if (problems.length) return { ok: false, problems };
  const ideas = load('ideas.json', []);
  const idea = ideas.find((i) => i.id === d.ideaId);
  const factNote = (d.facts ?? []).map((f) => `${f.claim} (${f.source})`).join('; ');
  const ideaNote = [idea ? `${idea.title}. ${idea.original}` : '', factNote ? `Check these: ${factNote}` : ''].filter(Boolean).join(' ').slice(0, 500);
  const out = { slug: d.slug, topic: d.topic, keyword: d.keyword, content: d.content, ...(ideaNote ? { idea: ideaNote } : {}), facts: d.facts ?? [], engine: { ideaId: d.ideaId || null, savedAt: now.toISOString() } };
  const json = JSON.stringify(out, null, 2) + '\n';
  mkdirSync(paths.drafts, { recursive: true });
  writeFileSync(join(paths.drafts, `${d.slug}.json`), json);
  const ledger = load('drafts.json', []);
  const prev = ledger.find((x) => x.slug === d.slug);
  const entry = { slug: d.slug, keyword: d.keyword, title: d.content.h1, topic: d.topic, ideaId: d.ideaId || null, at: prev?.at ?? now.toISOString(), revisedAt: prev ? now.toISOString() : undefined, sha: sha(json), fast: prev?.fast ?? fast, liveAt: prev?.liveAt };
  if (prev) Object.assign(prev, entry); else ledger.push(entry);
  save('drafts.json', ledger);
  if (idea) { idea.status = 'drafted'; idea.slug = d.slug; save('ideas.json', ideas); }
  return { ok: true, file: join(paths.drafts, `${d.slug}.json`), revised: Boolean(prev) };
}

// ---------------------------------------------------------------- live site, snapshot
export function markLive(items, now = new Date()) {
  const slugs = items.map((x) => String(x).replace(/^https?:\/\/[^/]+/, '').replace(/^\/?learn\//, '').replace(/\/$/, '')).filter((s) => /^[a-z0-9-]+$/.test(s));
  const site = load('site.json', { articles: [], docs: [], routes: [], live: [] });
  const ledger = load('drafts.json', []);
  site.live = [...new Set([...(site.live ?? []), ...slugs.filter((s) => !site.articles.some((a) => a.slug === s))])];
  for (const d of ledger) if (slugs.includes(d.slug) && !d.liveAt) d.liveAt = now.toISOString();
  save('site.json', site);
  save('drafts.json', ledger);
  return { ok: true, live: site.live.length, engineLive: ledger.filter((d) => d.liveAt).length };
}

export async function snapshot(kyroRoot, now = new Date()) {
  const seo = join(kyroRoot, 'apps', 'web', 'src', 'seo');
  const { ARTICLES } = await import(pathToFileURL(join(seo, 'articles.js')).href);
  const { DOCS, LANDING, TOOLS, landingPath, toolPath } = await import(pathToFileURL(join(seo, 'data.js')).href);
  mkdirSync(paths.vendor, { recursive: true });
  const rulesSrc = join(kyroRoot, 'packages', 'shared', 'src', 'learn.ts');
  writeFileSync(join(paths.vendor, 'learn.ts'), readFileSync(rulesSrc, 'utf8').replace(/\r/g, ''));
  const prev = load('site.json', { live: [] });
  const site = {
    generatedAt: now.toISOString(),
    note: 'The Kyro site as the engine knows it: built-in articles, docs and every internal route. Refreshed from the owner’s PC by the sync run; `live` lists database articles seen on the live site.',
    articles: ARTICLES.map((a) => ({ slug: a.slug, keyword: a.keyword, title: a.title, h1: a.h1, topic: a.topic })),
    docs: DOCS.map(([slug, title]) => ({ slug, title })),
    routes: [...new Set(['/', '/learn', '/learn/about', '/pricing', '/commands', '/tools', '/features', '/bots', '/docs', '/changelog',
      ...LANDING.map(landingPath), ...DOCS.map(([s]) => `/docs/${s}`), ...TOOLS.map(toolPath), ...ARTICLES.map((a) => `/learn/${a.slug}`)])].sort(),
    landing: LANDING.map((l) => ({ path: landingPath(l), title: l.title })),
    live: (prev.live ?? []).filter((s) => !ARTICLES.some((a) => a.slug === s)),
  };
  save('site.json', site);
  // the built-in articles are the house style; the writer reads them
  save('examples.json', ARTICLES);
  return { ok: true, articles: site.articles.length, docs: site.docs.length, routes: site.routes.length };
}

/** the same, from files staged off the owner's PC: the seo folder's .js files and packages/shared/src/learn.ts */
export async function snapshotFrom(seoDir, rulesFile, now = new Date()) {
  const root = mkdtempSync(join(tmpdir(), 'kyro-'));
  const seo = join(root, 'apps', 'web', 'src', 'seo');
  mkdirSync(seo, { recursive: true });
  mkdirSync(join(root, 'packages', 'shared', 'src'), { recursive: true });
  writeFileSync(join(root, 'apps', 'web', 'package.json'), '{"type":"module"}\n');
  for (const f of readdirSync(seoDir).filter((x) => x.endsWith('.js'))) writeFileSync(join(seo, f), readFileSync(join(seoDir, f), 'utf8').replace(/\r/g, ''));
  copyFileSync(rulesFile, join(root, 'packages', 'shared', 'src', 'learn.ts'));
  return snapshot(root, now);
}

// ---------------------------------------------------------------- PC sync
const draftFiles = () => (existsSync(paths.drafts) ? readdirSync(paths.drafts).filter((f) => f.endsWith('.json')).sort() : []);
const repoSha = (f) => sha(readFileSync(join(paths.drafts, f), 'utf8'));
/** listing: the device_list_dir result for the PC drafts folder */
export function syncPlan(listing) {
  const synced = load('synced.json', {});
  const onPc = new Map((listing.entries ?? []).filter((e) => e.type === 'file').map((e) => [e.name, e]));
  const write = [], stage = [];
  for (const f of draftFiles()) {
    if (!onPc.has(f)) write.push(f);
    else if (synced[f]?.sha !== repoSha(f)) stage.push(f);
  }
  return { write, stage, upToDate: draftFiles().length - write.length - stage.length };
}
/** stagedDir holds the PC copies of the `stage` files */
export function syncCompare(stagedDir) {
  const synced = load('synced.json', {});
  const out = { write: [], same: [], edited: [] };
  for (const f of draftFiles()) {
    const p = join(stagedDir, f);
    if (!existsSync(p)) continue;
    const pc = sha(readFileSync(p, 'utf8'));
    if (pc === repoSha(f)) { out.same.push(f); synced[f] = { sha: pc, at: new Date().toISOString() }; }
    else if (synced[f] && pc === synced[f].sha) out.write.push(f);
    else out.edited.push(f);
  }
  save('synced.json', synced);
  return out;
}
/** copy files to the outputs folder and print device_commit_files entries */
export function syncPrepare(outDir, names, listing = { entries: [] }) {
  const s = settings();
  const mtimes = new Map((listing.entries ?? []).map((e) => [e.name, e.mtimeMs]));
  mkdirSync(outDir, { recursive: true });
  return names.map((n) => {
    const f = n.endsWith('.json') ? n : `${n}.json`;
    copyFileSync(join(paths.drafts, f), join(outDir, f));
    const entry = { stagedPath: join(outDir, f), devicePath: `${s.pcDraftsDir}\\${f}` };
    if (mtimes.has(f)) entry.expectedMtimeMs = mtimes.get(f);
    return entry;
  });
}
export function syncDone(names, now = new Date()) {
  const synced = load('synced.json', {});
  for (const n of names) {
    const f = n.endsWith('.json') ? n : `${n}.json`;
    if (existsSync(join(paths.drafts, f))) synced[f] = { sha: repoSha(f), at: now.toISOString() };
  }
  save('synced.json', synced);
  return { ok: true, synced: Object.keys(synced).length };
}

// ---------------------------------------------------------------- log, status
export function logRun(entry, now = new Date()) {
  const runs = load('runs.json', []);
  runs.push({ at: now.toISOString(), ...entry });
  save('runs.json', runs.slice(-300));
  return { ok: true };
}
export function status() {
  const ledger = load('drafts.json', []);
  const ideas = load('ideas.json', []);
  const synced = load('synced.json', {});
  const runs = load('runs.json', []);
  const count = (st) => ideas.filter((i) => i.status === st).length;
  return {
    ideas: { new: count('new'), drafted: count('drafted'), covered: count('covered'), rejected: count('rejected'), stale: count('stale') },
    drafts: ledger.length, live: ledger.filter((d) => d.liveAt).length,
    notOnPc: draftFiles().filter((f) => !synced[f]).map((f) => basename(f, '.json')),
    lastRun: runs.at(-1) ?? null,
  };
}

// ---------------------------------------------------------------- CLI
const print = (x) => console.log(JSON.stringify(x, null, 2));
async function main(argv) {
  const [cmd, sub, ...rest] = argv;
  const flag = (name) => { const i = argv.indexOf(name); return i < 0 ? undefined : argv[i + 1]; };
  const now = flag('--now') ? new Date(flag('--now')) : new Date();
  const json = (s) => JSON.parse(s);
  switch (cmd) {
    case 'brief': return print(brief(now, argv.includes('--write')));
    case 'idea':
      if (sub === 'add') return print(await addIdea(json(rest[0]), now));
      if (sub === 'set') return print(setIdea(rest[0], rest[1], rest.slice(2).join(' ')));
      if (sub === 'list') return print(load('ideas.json', []).filter((i) => argv.includes('--all') || i.status === 'new').sort((a, b) => b.score - a.score));
      break;
    case 'trend': if (sub === 'add') return print(addTrend(json(rest[0]), now)); break;
    case 'refresh': return print(recordRefresh(sub, rest.join(' '), now));
    case 'build': return print(await build(readFileSync(sub, 'utf8')));
    case 'check': { const p = await check(await readDraft(sub)); print({ ok: !p.length, problems: p }); process.exitCode = p.length ? 1 : 0; return; }
    case 'save': { const r = await saveDraft(await readDraft(sub), now, { fast: argv.includes('--fast') }); print(r); process.exitCode = r.ok ? 0 : 1; return; }
    case 'live': return print(markLive([sub, ...rest].filter((x) => x && !x.startsWith('--')), now));
    case 'snapshot': return print(await snapshot(resolve(sub), now));
    case 'snapshot-from': return print(await snapshotFrom(resolve(sub), resolve(rest[0]), now));
    case 'sync': {
      const listing = flag('--listing') ? json(readFileSync(flag('--listing'), 'utf8')) : undefined;
      if (sub === 'plan') return print(syncPlan(json(readFileSync(rest[0], 'utf8'))));
      if (sub === 'compare') return print(syncCompare(rest[0]));
      if (sub === 'prepare') return print(syncPrepare(rest[0], rest.slice(1).filter((x) => !x.startsWith('--') && x !== flag('--listing')), listing));
      if (sub === 'done') return print(syncDone(rest, now));
      break;
    }
    case 'log': return print(logRun(json(sub), now));
    case 'status': return print(status());
  }
  console.error('usage: see the top of learn/engine/learn.mjs');
  process.exitCode = 2;
}
if (import.meta.url === pathToFileURL(process.argv[1] ?? '').href) await main(process.argv.slice(2));
