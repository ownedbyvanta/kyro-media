// Tests for the Learn engine. Run: node --test learn/engine/test_learn.mjs
import assert from 'node:assert/strict';
import { cpSync, existsSync, mkdirSync, mkdtempSync, readFileSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { dirname, join } from 'node:path';
import { test } from 'node:test';
import { fileURLToPath } from 'node:url';

const HERE = dirname(fileURLToPath(import.meta.url));
const tmp = mkdtempSync(join(tmpdir(), 'learn-'));
process.env.LEARN_STATE = join(tmp, 'state');
process.env.LEARN_DRAFTS = join(tmp, 'drafts');
mkdirSync(process.env.LEARN_STATE);
// the real snapshot and examples, so checks run against the actual site
for (const f of ['site.json', 'examples.json']) cpSync(join(HERE, '..', 'state', f), join(process.env.LEARN_STATE, f));
const E = await import('./learn.mjs');
const { blocksToMarkdown, faqToText, sourcesToText } = await import('./vendor/learn.ts');
const EX = JSON.parse(readFileSync(join(process.env.LEARN_STATE, 'examples.json'), 'utf8'));

const reset = () => { for (const f of ['ideas.json', 'drafts.json', 'synced.json', 'trends.json', 'runs.json']) E.save(f, f === 'synced.json' ? {} : f === 'trends.json' ? { items: [] } : []); };
const sig = [{ source: 'reddit', url: 'https://www.reddit.com/r/discordapp/', note: 'asked weekly' }];
const idea = (o = {}) => ({ title: 'Discord slowmode explained', topic: 'moderation', keyword: 'discord slowmode settings', kind: 'how-to', angle: 'When slowmode helps and when it hurts', original: 'A table of slowmode values by channel type', signals: sig, scores: { demand: 4, fresh: 2, fit: 4, competition: 2 }, ...o });

/** a valid article in the engine's markdown format, built from a built-in article's body under a new address */
function md({ slug = 'discord-slowmode-settings', keyword = 'discord slowmode settings', h1 = 'Discord slowmode: which setting to use in each channel', extraBody = '', facts = '' } = {}) {
  const a = EX.find((x) => x.slug === 'discord-server-rules-template');
  return `slug: ${slug}\ntopic: moderation\nkeyword: ${keyword}\nidea: \ntitle: Discord slowmode settings for every channel | Kyro Learn\ndescription: ${'Which Discord slowmode value to pick for chat, media and support channels, and how to change it quickly on desktop or mobile.'}\nh1: ${h1}\nsummary: The right slowmode value for each kind of channel, and how to set it.\nrelated: how-to-stop-discord-raids\ndocs: getting-started\n\n=== body\n${blocksToMarkdown(a.body).replace(/\bkyro\b/gi, (m) => m)}${extraBody}\n\n=== faq\n${faqToText(a.faq)}\n\n=== sources\n${sourcesToText(a.sources)}\n\n=== facts\n${facts}\n`;
}

test('scores and overlap', () => {
  assert.equal(E.scoreOf({ demand: 5, fresh: 5, fit: 5, competition: 0 }), 100);
  assert.equal(E.scoreOf({ demand: 0, fresh: 0, fit: 0, competition: 5 }), 0);
  assert.ok(E.jaccard('how to stop discord raids', 'stop raids on a discord server') >= 0.5);
  assert.ok(E.jaccard('discord slowmode settings', 'discord ticket system') < 0.2);
});

test('ideas: validated, merged, and flagged when a page already covers them', async () => {
  reset();
  assert.equal((await E.addIdea({ title: 'x' })).ok, false);
  assert.equal((await E.addIdea(idea({ signals: [{ url: 'http://insecure' }] }))).ok, false);
  const a = await E.addIdea(idea());
  assert.equal(a.idea.status, 'new');
  assert.ok(a.idea.score > 55);
  const b = await E.addIdea(idea({ title: 'Slowmode again', keyword: 'Discord slowmode settings' }));
  assert.equal(b.merged, true);
  assert.equal(E.load('ideas.json', []).length, 1);
  const c = await E.addIdea(idea({ title: 'How to stop raids on Discord', keyword: 'how to stop discord raids' }));
  assert.equal(c.idea.status, 'covered');
  assert.match(c.idea.note, /how-to-stop-discord-raids/);
});

test('brief: writes only in the writing hours, within the weekly and backlog caps', async () => {
  reset();
  await E.addIdea(idea());
  const night = E.brief(new Date('2026-12-23T07:00:00Z')); // 02:00 Toronto
  assert.equal(night.mode, 'scout');
  assert.equal(night.write, 0);
  const noon = E.brief(new Date('2026-12-23T18:00:00Z')); // 13:00 Toronto
  assert.equal(noon.write, 1);
  assert.equal(noon.writeIdeas.length, 1);
  // three drafts this week: the weekly cap is reached
  E.save('drafts.json', [1, 2, 3].map((i) => ({ slug: `s${i}`, keyword: `k${i}`, title: `t${i}`, at: '2026-12-22T18:00:00Z' })));
  assert.equal(E.brief(new Date('2026-12-23T18:00:00Z')).write, 0);
  // six waiting drafts from earlier weeks: the backlog cap is reached
  E.save('drafts.json', [1, 2, 3, 4, 5, 6].map((i) => ({ slug: `s${i}`, keyword: `k${i}`, title: `t${i}`, at: '2026-12-10T18:00:00Z' })));
  const b = E.brief(new Date('2026-12-23T18:00:00Z'));
  assert.equal(b.write, 0);
  assert.match(b.warnings.join(' '), /waiting/);
  // once they're live, writing resumes
  E.markLive(['https://kyrohosting.xyz/learn/s1', '/learn/s2', 's3']);
  assert.equal(E.brief(new Date('2026-12-23T18:00:00Z')).write, 1);
  // paused stops writing
  E.save('settings.json', { paused: true });
  assert.equal(E.brief(new Date('2026-12-23T18:00:00Z')).write, 0);
  E.save('settings.json', {});
});

test('brief: an urgent, high-scoring idea takes the fast lane once a day', async () => {
  reset();
  const { idea: i } = await E.addIdea(idea({ title: 'Discord changes server boosts', keyword: 'discord boost changes', kind: 'discord-update', urgent: true, scores: { demand: 5, fresh: 5, fit: 4, competition: 1 } }));
  assert.deepEqual(E.brief(new Date('2026-12-23T07:00:00Z')).fastLane, [i.id]);
  E.save('drafts.json', [{ slug: 'x', keyword: 'y', title: 'z', at: '2026-12-23T06:00:00Z', fast: true }]);
  assert.deepEqual(E.brief(new Date('2026-12-23T07:00:00Z')).fastLane, []);
});

test('check: a good draft passes; the rules catch what they should', async () => {
  reset();
  const good = await E.build(md());
  assert.deepEqual(await E.check(good), []);

  const taken = await E.build(md({ slug: 'discord-server-rules-template', keyword: 'Discord server rules template' }));
  const p1 = await E.check(taken);
  assert.ok(p1.some((p) => p.includes('already an article')));
  assert.ok(p1.some((p) => p.includes('already the search phrase')));

  const close = await E.check(await E.build(md({ keyword: 'discord server rules template copy', h1: 'Discord server rules template you can copy' })));
  assert.ok(close.some((p) => p.startsWith('Too close to /learn/discord-server-rules-template')));

  const numbers = await E.check(await E.build(md({ extraBody: '\n\nAbout 4,200 servers saw 35% fewer raids, saving $12 a month.' })));
  for (const n of ['4,200', '35%', '$12']) assert.ok(numbers.some((p) => p.includes(`“${n}”`)), n);
  const src = (await E.build(md())).content.sources[0][1];
  const backed = await E.check(await E.build(md({ extraBody: '\n\nAbout 4,200 servers saw it.', facts: `About 4,200 servers saw it | ${src}` })));
  assert.deepEqual(backed, []);
  const wrongSource = await E.check(await E.build(md({ extraBody: '\n\nAbout 4,200 servers saw it.', facts: 'About 4,200 servers saw it | https://example.com/x' })));
  assert.ok(wrongSource.some((p) => p.includes('isn’t in the article’s sources')));

  const fluff = await E.check(await E.build(md({ extraBody: '\n\nIn our tests we tested every setting. Let’s delve in.' })));
  assert.ok(fluff.some((p) => p.includes('first-person')));
  assert.ok(fluff.some((p) => p.includes('“delve”')));

  const box = await E.build(md());
  box.content.body = box.content.body.map((b) => (b[0] === 'kyro' ? ['kyro', { ...b[1], text: 'Free for 3 servers, no limit worries.' }] : b));
  assert.ok((await E.check(box)).some((p) => p.includes('Kyro box')));
});

test('save: writes the file the Kyro API imports, records it, and revises in place', async () => {
  reset();
  const { idea: i } = await E.addIdea(idea());
  const d = await E.build(md());
  d.ideaId = i.id;
  const r = await E.saveDraft(d, new Date('2026-12-23T18:00:00Z'));
  assert.equal(r.ok, true);
  const out = JSON.parse(readFileSync(r.file, 'utf8'));
  assert.deepEqual(Object.keys(out).slice(0, 4), ['slug', 'topic', 'keyword', 'content']);
  assert.ok(out.idea.length <= 500 && out.idea.startsWith('Discord slowmode explained'));
  assert.equal(E.load('ideas.json', [])[0].status, 'drafted');
  assert.equal(E.load('drafts.json', []).length, 1);
  // the same keyword under another address is refused
  const twin = await E.build(md({ slug: 'slowmode-guide', h1: 'Something else entirely about channels' }));
  assert.ok((await E.saveDraft(twin)).problems.some((p) => p.includes('already wrote a draft')));
  // saving the same slug again revises it
  const again = await E.saveDraft(d, new Date('2026-12-24T18:00:00Z'));
  assert.equal(again.revised, true);
  assert.equal(E.load('drafts.json', []).length, 1);
  // a draft with problems is never written
  const bad = await E.build(md({ slug: 'bad-one', keyword: 'something new here', h1: 'A new headline for testing' }));
  bad.content.sources = [];
  assert.equal((await E.saveDraft(bad)).ok, false);
  assert.equal(existsSync(join(process.env.LEARN_DRAFTS, 'bad-one.json')), false);
});

test('sync: new files are written, untouched PC copies updated, edited ones left alone', async () => {
  reset();
  const d = await E.build(md());
  await E.saveDraft(d);
  const d2 = await E.build(md({ slug: 'discord-channel-permissions', keyword: 'discord channel permissions overview', h1: 'How Discord channel permissions stack up' }));
  await E.saveDraft(d2);
  // nothing on the PC yet
  let plan = E.syncPlan({ entries: [] });
  assert.deepEqual(plan.write, ['discord-channel-permissions.json', 'discord-slowmode-settings.json']);
  const out = join(tmp, 'outputs');
  const commits = E.syncPrepare(out, plan.write, { entries: [] });
  assert.ok(commits[0].devicePath.endsWith('\\apps\\web\\content\\learn\\drafts\\discord-channel-permissions.json'));
  assert.equal(commits[0].expectedMtimeMs, undefined);
  E.syncDone(plan.write);
  const listing = { entries: plan.write.map((name) => ({ name, type: 'file', mtimeMs: 111 })) };
  assert.deepEqual(E.syncPlan(listing), { write: [], stage: [], upToDate: 2 });

  // the engine revises one draft; the PC copy (CRLF, untouched) gets the update
  d.content.summary = 'A revised one-line summary of slowmode values.';
  await E.saveDraft(d);
  plan = E.syncPlan(listing);
  assert.deepEqual(plan.stage, ['discord-slowmode-settings.json']);
  const staged = join(tmp, 'staged');
  mkdirSync(staged);
  const pcOld = JSON.stringify({ old: true }, null, 2);
  // fake "what was synced": the old PC content, so the PC copy counts as untouched
  E.save('synced.json', { ...E.load('synced.json', {}), 'discord-slowmode-settings.json': { sha: (await import('node:crypto')).createHash('sha256').update(pcOld).digest('hex') } });
  writeFileSync(join(staged, 'discord-slowmode-settings.json'), pcOld.replace(/\n/g, '\r\n'));
  assert.deepEqual(E.syncCompare(staged).write, ['discord-slowmode-settings.json']);
  assert.equal(E.syncPrepare(out, ['discord-slowmode-settings'], listing)[0].expectedMtimeMs, 111);

  // but a copy the owner edited is left alone
  writeFileSync(join(staged, 'discord-slowmode-settings.json'), '{"edited": "by hand"}');
  assert.deepEqual(E.syncCompare(staged).edited, ['discord-slowmode-settings.json']);
});

test('trends: one-way feed, sourced, deduplicated, 30 days', () => {
  reset();
  assert.equal(E.addTrend({ title: 'No source' }).ok, false);
  E.addTrend({ title: 'Discord tests new onboarding', source: 'https://discord.com/blog/x' }, new Date('2026-11-01T00:00:00Z'));
  E.addTrend({ title: 'Raid wave on gaming servers', source: 'https://www.reddit.com/r/discordapp/x' }, new Date('2026-12-23T00:00:00Z'));
  E.addTrend({ title: 'raid wave on gaming servers', source: 'https://www.reddit.com/r/discordapp/y' }, new Date('2026-12-23T01:00:00Z'));
  const t = E.load('trends.json', {});
  assert.equal(t.items.length, 1);
  assert.equal(t.items[0].source, 'https://www.reddit.com/r/discordapp/y');
});

test('weekly refresh: oldest unchecked live articles, at most 3, recorded once checked', () => {
  reset();
  E.save('refresh.json', []);
  E.save('site.json', { ...E.load('site.json', {}), live: [] }); // earlier tests marked some slugs live
  const mon = new Date('2026-12-28T18:00:00Z'); // Monday 13:00 Toronto
  const b = E.brief(mon);
  assert.equal(b.weeklyRefresh, true);
  assert.equal(b.refreshDue.length, 3);
  assert.equal(E.recordRefresh('Bad Slug', 'x').ok, false);
  for (const s of b.refreshDue) E.recordRefresh(s, 'up to date', mon);
  const next = E.brief(mon).refreshDue;
  assert.equal(next.length, 2, 'five built-in articles: two left');
  assert.ok(next.every((s) => !b.refreshDue.includes(s)));
  E.recordRefresh(next[0], 'Discord renamed Safety Setup; step 1 needs the new menu name', mon);
  assert.equal(E.load('refresh.json', []).at(-1).update, true);
  assert.equal(E.brief(new Date('2026-12-23T18:00:00Z')).refreshDue.length, 0, 'only on Mondays');
});

test('brief: unwritten Discord-update ideas go stale after three weeks', async () => {
  reset();
  await E.addIdea(idea({ title: 'Old Discord change', keyword: 'discord old change', kind: 'discord-update' }), new Date('2026-11-01T00:00:00Z'));
  await E.addIdea(idea(), new Date('2026-11-01T00:00:00Z'));
  const b = E.brief(new Date('2026-12-23T18:00:00Z'));
  assert.deepEqual(b.topIdeas.map((i) => i.kind), ['how-to'], 'evergreen ideas stay');
  assert.equal(E.load('ideas.json', []).find((i) => i.kind === 'discord-update').status, 'stale');
});
