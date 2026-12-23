/**
 * Kyro Learn: the rules every article follows, the plain-text format the Owner editor uses, and publish slots.
 * Used by the API (checking drafts before they can be approved) and the web Owner page (live checks, editing).
 * The built-in launch articles live in apps/web/src/seo/articles.js with the same shape; database articles add to them.
 *
 * Article rules (also enforced for the built-in ones by apps/web/test/articles.test.ts):
 * - it helps without Kyro: Kyro appears in exactly one `kyro` box, nowhere else in the text
 * - at least two https sources; a title ending "| Kyro Learn" (90 characters at most); a 110–165 character description
 * - it opens with a paragraph that answers the question
 */

export type Block =
  | ['h2' | 'h3' | 'p' | 'note', string]
  | ['ul' | 'ol', string[]]
  | ['steps', [string, string][]]
  | ['table', { cols: string[]; rows: string[][] }]
  | ['template', { title: string; text: string }]
  | ['kyro', { title: string; text: string; to: string; label: string }];

export interface ArticleContent {
  title: string;
  description: string;
  h1: string;
  summary: string;
  body: Block[];
  faq: [string, string][];
  sources: [string, string][];
  related: string[];
  docs: string[];
}
/** an article as the site shows it (database articles are turned into this shape) */
export interface LearnArticle extends ArticleContent {
  slug: string;
  topic: string;
  keyword: string;
  published: string; // YYYY-MM-DD
  updated: string;
}

export const LEARN_TOPICS = ['moderation', 'security', 'growth', 'building-bots', 'discord-updates'] as const;
export const SLUG_RE = /^[a-z0-9]+(?:-[a-z0-9]+)*$/;

export interface ProblemContext {
  /** slugs of other articles (related links must point at one of them) */
  articleSlugs?: string[];
  /** docs page slugs (docs links must be one of them) */
  docSlugs?: string[];
  /** internal paths that exist (Kyro box and inline links); skipped when not given */
  routes?: Set<string>;
}

/** what stops an article from being published (empty when it's ready) */
export function learnProblems(a: Partial<LearnArticle>, ctx: ProblemContext = {}): string[] {
  const out: string[] = [];
  const s = (v: unknown) => (typeof v === 'string' ? v.trim() : '');
  if (!SLUG_RE.test(s(a.slug)) || s(a.slug).length > 80) out.push('The address (slug) must be lowercase words joined by hyphens, 80 characters at most.');
  if (!LEARN_TOPICS.includes(a.topic as (typeof LEARN_TOPICS)[number])) out.push('Pick a topic.');
  if (s(a.keyword).length < 3) out.push('Add the main search phrase the article is for.');
  const title = s(a.title);
  if (!title.endsWith('| Kyro Learn') || title.length > 90) out.push('The title must end with “| Kyro Learn” and be 90 characters at most.');
  const d = s(a.description);
  if (d.length < 110 || d.length > 165) out.push(`The description should be 110–165 characters (it’s ${d.length}).`);
  if (s(a.h1).length < 10) out.push('Add a headline.');
  if (s(a.summary).length < 30) out.push('Add a one-line summary.');
  const body = Array.isArray(a.body) ? a.body : [];
  if (!body.length || body[0]![0] !== 'p') out.push('Start with a paragraph that answers the question.');
  const kyro = body.filter((b) => b[0] === 'kyro');
  if (kyro.length !== 1) out.push(`Use exactly one Kyro box (there ${kyro.length === 1 ? 'is' : 'are'} ${kyro.length}).`);
  const rest = JSON.stringify([body.filter((b) => b[0] !== 'kyro'), a.faq ?? [], a.summary ?? '', a.h1 ?? '']);
  if (/kyro/i.test(rest)) out.push('Kyro is mentioned outside the Kyro box. The article should help without it.');
  const words = learnText(a as LearnArticle).split(/\s+/).filter(Boolean).length;
  if (words < 300) out.push(`The article is short (${words} words). Aim for at least 300.`);
  const sources = Array.isArray(a.sources) ? a.sources : [];
  if (sources.length < 2 || !sources.every((x) => Array.isArray(x) && s(x[0]) && /^https:\/\/\S+$/.test(s(x[1])))) out.push('List at least two sources, each with a label and an https link.');
  if (ctx.articleSlugs) for (const r of a.related ?? []) if (!ctx.articleSlugs.includes(r) || r === a.slug) out.push(`Related article “${r}” doesn’t exist.`);
  if (ctx.docSlugs) for (const r of a.docs ?? []) if (!ctx.docSlugs.includes(r)) out.push(`Docs page “${r}” doesn’t exist.`);
  if (ctx.routes) {
    for (const k of kyro) if (!ctx.routes.has((k[1] as { to: string }).to)) out.push(`The Kyro box links to ${(k[1] as { to: string }).to}, which doesn’t exist.`);
    for (const m of JSON.stringify(body).matchAll(/\]\((\/[^)]*)\)/g)) if (!ctx.routes.has(m[1]!)) out.push(`The link to ${m[1]} doesn’t exist.`);
  }
  return out;
}

/** plain text of an article (word counts, search) */
export function learnText(a: Pick<LearnArticle, 'h1' | 'summary' | 'body' | 'faq'>): string {
  const strip = (x: string) => x.replace(/\*\*|`/g, '').replace(/\[([^\]]+)\]\([^)]+\)/g, '$1');
  const out: string[] = [a.h1 ?? '', a.summary ?? ''];
  for (const [t, v] of a.body ?? []) {
    if (typeof v === 'string') out.push(v);
    else if (Array.isArray(v)) out.push(...v.map((x) => (Array.isArray(x) ? x.join(' ') : x)));
    else if (t === 'table') out.push((v as { cols: string[] }).cols.join(' '), ...(v as { rows: string[][] }).rows.map((r) => r.join(' ')));
    else out.push((v as { title?: string }).title ?? '', (v as { text?: string }).text ?? '');
  }
  for (const [q, ans] of a.faq ?? []) out.push(q, ans);
  return out.map(strip).join('\n');
}

// ---------------------------------------------------------------- the editor's text format
// Paragraphs are separated by a blank line. ## and ### are headings, "- " lines a bullet list, "1. " lines a numbered
// list, "> " a note. Fenced blocks:
//   :::steps            one step per line: Title | text
//   :::table            pipe rows, the first is the header:  | a | b |
//   :::template Title   the template text, as is
//   :::kyro Title | /path | Button label     then the box text
// each closed by a line with just :::

const FENCE_END = ':::';
export function blocksToMarkdown(body: Block[]): string {
  return body
    .map((b) => {
      switch (b[0]) {
        case 'h2': return `## ${b[1]}`;
        case 'h3': return `### ${b[1]}`;
        case 'p': return b[1];
        case 'note': return `> ${b[1]}`;
        case 'ul': return b[1].map((x) => `- ${x}`).join('\n');
        case 'ol': return b[1].map((x, i) => `${i + 1}. ${x}`).join('\n');
        case 'steps': return [':::steps', ...b[1].map(([h, p]) => `${h} | ${p}`), FENCE_END].join('\n');
        case 'table': return [':::table', `| ${b[1].cols.join(' | ')} |`, ...b[1].rows.map((r) => `| ${r.join(' | ')} |`), FENCE_END].join('\n');
        case 'template': return [`:::template ${b[1].title}`, b[1].text, FENCE_END].join('\n');
        case 'kyro': return [`:::kyro ${b[1].title} | ${b[1].to} | ${b[1].label}`, b[1].text, FENCE_END].join('\n');
      }
    })
    .join('\n\n');
}

const cells = (line: string) => line.trim().replace(/^\|/, '').replace(/\|$/, '').split('|').map((c) => c.trim());
export function markdownToBlocks(text: string): Block[] {
  const lines = text.replace(/\r/g, '').split('\n');
  const out: Block[] = [];
  let i = 0;
  while (i < lines.length) {
    const line = lines[i]!;
    if (!line.trim()) { i++; continue; }
    const fence = /^:::(steps|table|template|kyro)\s*(.*)$/.exec(line.trim());
    if (fence) {
      const inner: string[] = [];
      i++;
      while (i < lines.length && lines[i]!.trim() !== FENCE_END) inner.push(lines[i++]!);
      i++; // the closing :::
      const [, kind, arg] = fence;
      if (kind === 'steps') out.push(['steps', inner.filter((l) => l.trim()).map((l) => { const at = l.indexOf('|'); return [l.slice(0, at).trim(), l.slice(at + 1).trim()] as [string, string]; })]);
      else if (kind === 'table') { const rows = inner.filter((l) => l.trim()).map(cells); out.push(['table', { cols: rows[0] ?? [], rows: rows.slice(1) }]); }
      else if (kind === 'template') out.push(['template', { title: arg!.trim(), text: inner.join('\n') }]);
      else { const [title = '', to = '', label = ''] = arg!.split('|').map((x) => x.trim()); out.push(['kyro', { title, to, label, text: inner.join('\n').trim() }]); }
      continue;
    }
    if (line.startsWith('### ')) { out.push(['h3', line.slice(4).trim()]); i++; continue; }
    if (line.startsWith('## ')) { out.push(['h2', line.slice(3).trim()]); i++; continue; }
    if (line.startsWith('> ')) { out.push(['note', line.slice(2).trim()]); i++; continue; }
    if (/^- /.test(line)) { const items: string[] = []; while (i < lines.length && /^- /.test(lines[i]!)) items.push(lines[i++]!.slice(2).trim()); out.push(['ul', items]); continue; }
    if (/^\d+\. /.test(line)) { const items: string[] = []; while (i < lines.length && /^\d+\. /.test(lines[i]!)) items.push(lines[i++]!.replace(/^\d+\. /, '').trim()); out.push(['ol', items]); continue; }
    const para: string[] = [];
    while (i < lines.length && lines[i]!.trim() && !/^(#{2,3} |> |- |\d+\. |:::)/.test(lines[i]!)) para.push(lines[i++]!.trim());
    out.push(['p', para.join(' ')]);
  }
  return out;
}

/** FAQ as "Q: …" / "A: …" lines */
export const faqToText = (faq: [string, string][]) => faq.map(([q, a]) => `Q: ${q}\nA: ${a}`).join('\n\n');
export function textToFaq(text: string): [string, string][] {
  const out: [string, string][] = [];
  let q: string | null = null;
  for (const raw of text.replace(/\r/g, '').split('\n')) {
    const line = raw.trim();
    if (/^Q:/i.test(line)) q = line.slice(2).trim();
    else if (/^A:/i.test(line) && q) { out.push([q, line.slice(2).trim()]); q = null; }
  }
  return out;
}
/** sources as "label | https://…" lines */
export const sourcesToText = (s: [string, string][]) => s.map(([l, u]) => `${l} | ${u}`).join('\n');
export const textToSources = (text: string): [string, string][] =>
  text.split('\n').map((l) => l.trim()).filter(Boolean).map((l) => { const at = l.lastIndexOf('|'); return at < 0 ? [l, ''] : [l.slice(0, at).trim(), l.slice(at + 1).trim()]; });

// ---------------------------------------------------------------- publish slots
/** Tue, Thu, Sat at 10:00 in Toronto: when approved articles go live */
export const SLOT_ZONE = 'America/Toronto';
export const SLOT_DAYS = [2, 4, 6];
export const SLOT_HOUR = 10;

function zoneOffsetMs(t: number, tz: string) {
  const p = Object.fromEntries(new Intl.DateTimeFormat('en-US', { timeZone: tz, hourCycle: 'h23', year: 'numeric', month: 'numeric', day: 'numeric', hour: 'numeric', minute: 'numeric', second: 'numeric' }).formatToParts(new Date(t)).filter((x) => x.type !== 'literal').map((x) => [x.type, Number(x.value)]));
  return Date.UTC(p.year!, p.month! - 1, p.day!, p.hour! % 24, p.minute!, p.second!) - Math.floor(t / 1000) * 1000;
}
/** the instant a wall-clock time happens in a zone (10:00 is never in a DST gap, so no gap handling is needed) */
function wallToUtc(y: number, mo: number, d: number, h: number, tz: string) {
  const guess = Date.UTC(y, mo - 1, d, h);
  return guess - zoneOffsetMs(guess - zoneOffsetMs(guess, tz), tz);
}
/** the first slot after `from` that isn't already taken by another article (taken: slot instants, ms) */
export function nextPublishSlot(from: number, taken: number[] = []): number {
  const busy = new Set(taken.map((t) => Math.round(t / 60_000)));
  const local = new Date(from + zoneOffsetMs(from, SLOT_ZONE));
  for (let i = 0; i < 400; i++) {
    const day = new Date(Date.UTC(local.getUTCFullYear(), local.getUTCMonth(), local.getUTCDate() + i));
    if (!SLOT_DAYS.includes(day.getUTCDay())) continue;
    const at = wallToUtc(day.getUTCFullYear(), day.getUTCMonth() + 1, day.getUTCDate(), SLOT_HOUR, SLOT_ZONE);
    if (at > from && !busy.has(Math.round(at / 60_000))) return at;
  }
  throw new Error('No free publish slot in the next year');
}
