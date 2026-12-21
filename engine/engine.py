"""
The content engine's brain. Pure Python over the JSON state in ../state, so every decision is
deterministic, testable and replayable. Claude (in the scheduled run) does the creative writing and
the Buffer calls; this file decides WHAT to do and keeps the books.

    python3 engine.py brief                      # today's creative brief (allocation, what worked, series, experiments)
    python3 engine.py queue  buffer.json         # what to schedule now (reads a Buffer posts dump)
    python3 engine.py metrics sent.json          # store per-post metrics from a Buffer "sent" dump
    python3 engine.py weekly                     # weekly report data (per platform)
    python3 engine.py add  scripts/<id>.json     # register a new video in the library
    python3 engine.py set  <id> <field> <json>   # update a library item (status, post ids, qa...)
    python3 engine.py import-legacy buffer.json  # adopt posts that existed before the engine
"""
from __future__ import annotations
import json
import math
import os
import sys
from collections import defaultdict
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STATE = os.path.join(ROOT, 'state')
CATALOG = os.path.join(ROOT, 'engine', 'catalog')
CHANNELS = {'tiktok': '6b1e1c12ce80d47a49964413', 'instagram': '6b1e1fb7ce80d47a499662e3'}
PLATFORM_OF = {v: k for k, v in CHANNELS.items()}


# secrets that may arrive with the dashboard's settings but must never land in state/ (git) or the dashboard data
SECRET_KEYS = ('kyroStatsKey',)


def strip_secrets(data):
    return {k: v for k, v in data.items() if k not in SECRET_KEYS} if isinstance(data, dict) else data


def load(name, default=None):
    p = os.path.join(STATE, name)
    if not os.path.exists(p):
        return default
    return strip_secrets(json.load(open(p)))


def save(name, data):
    data = strip_secrets(data)
    p = os.path.join(STATE, name)
    tmp = p + '.tmp'
    json.dump(data, open(tmp, 'w'), indent=1, ensure_ascii=False)
    os.replace(tmp, p)


def now_utc():
    return datetime.now(timezone.utc)


def parse(ts: str | None):
    return datetime.fromisoformat(ts.replace('Z', '+00:00')) if ts else None


def posts_of(dump) -> list[dict]:
    """Accepts what a run can easily save: a list_posts result (edges/node), the file Claude saves
    for a large tool result ([{"type": "text", "text": "<json>"}]), a plain list of posts, or a
    compact list of {id, channelId, status, dueAt, createdAt, assetId} written by hand."""
    if isinstance(dump, list) and dump and isinstance(dump[0], dict) and dump[0].get('type') == 'text' and 'text' in dump[0]:
        dump = json.loads(dump[0]['text'])
    if isinstance(dump, dict) and 'edges' in dump:
        dump = [e['node'] for e in dump['edges']]
    elif isinstance(dump, list) and dump and isinstance(dump[0], dict) and 'edges' in dump[0]:
        # a saved file: [{edges, pageInfo}, {rateLimit}]
        dump = [e['node'] for page in dump for e in page.get('edges', [])]
    elif isinstance(dump, dict) and 'posts' in dump:
        dump = dump['posts']
    out = []
    for p in dump or []:
        if 'assets' not in p and p.get('assetId'):
            p = {**p, 'assets': [{'id': p['assetId']}]}
        out.append(p)
    return out


# ---------------------------------------------------------------- scoring
def metric(post: dict, kind: str) -> float | None:
    for m in post.get('metrics') or []:
        if m.get('type') == kind:
            return float(m.get('value') or 0)
    return None


def score_post(m: dict, duration: float | None) -> dict:
    """normalized signals; views alone never decide"""
    views = max(1.0, m.get('views') or 0)
    eng = (m.get('reactions') or 0) + 2 * (m.get('comments') or 0) + 3 * (m.get('shares') or 0) + 3 * (m.get('saves') or 0)
    out = {
        'views': m.get('views') or 0,
        'engagementPerView': round(eng / views, 4),
        'sharesPerView': round((m.get('shares') or 0) / views, 4),
        'savesPerView': round((m.get('saves') or 0) / views, 4) if m.get('saves') is not None else None,
        'watchShare': round(min(1.5, (m.get('averageTimeWatched') or 0) / duration), 3) if duration else None,
    }
    # composite: retention and sharing matter most; views count, but logarithmically
    out['score'] = round(
        0.35 * min(1.5, out['watchShare'] or 0) + 0.25 * min(1, out['engagementPerView'] * 10) + 0.2 * min(1, out['sharesPerView'] * 50) + 0.2 * min(1, math.log10(views) / 4),
        4,
    )
    return out


# ---------------------------------------------------------------- library
def library():
    return load('library.json', {'items': {}})


def add_item(script_path: str):
    s = json.load(open(script_path))
    lib = library()
    it = lib['items'].get(s['id'], {})
    it.update({
        'id': s['id'], 'title': s.get('title'), 'foundation': s.get('foundation'), 'format': s.get('format'), 'series': s.get('series'),
        'episode': s.get('episode'), 'parent': s.get('parent'), 'topic': s.get('topic'), 'hook': s.get('hook'), 'characters': list(s.get('cast', {}).keys()),
        'envs': sorted({sc.get('env', 'brand') for sc in s.get('scenes', [])}), 'mood': s.get('mood'), 'claims': s.get('claims', []),
        'captions': s.get('captions', {}), 'script': os.path.relpath(script_path, ROOT), 'createdAt': it.get('createdAt') or now_utc().isoformat(),
        'status': it.get('status', 'scripted'), 'posts': it.get('posts', {}), 'metrics': it.get('metrics', {}), 'cost': {'usd': 0, 'note': 'rendered locally; no paid APIs'},
    })
    lib['items'][s['id']] = it
    save('library.json', lib)
    return it


def set_field(item_id: str, field: str, value):
    lib = library()
    it = lib['items'][item_id]
    cur = it
    parts = field.split('.')
    for p in parts[:-1]:
        cur = cur.setdefault(p, {})
    cur[parts[-1]] = value
    it['updatedAt'] = now_utc().isoformat()
    save('library.json', lib)
    return it


def import_legacy(dump):
    """posts made before the engine (the December ads): adopt them so the queue and metrics know them"""
    lib = library()
    known = {pid for it in lib['items'].values() for p in it.get('posts', {}).values() for pid in [p.get('id')] if pid}
    by_asset = defaultdict(list)
    for p in posts_of(dump):
        if p['id'] in known:
            continue
        asset = (p.get('assets') or [{}])[0].get('id') or p['id']
        by_asset[asset].append(p)
    added = 0
    for asset, posts in by_asset.items():
        iid = f'legacy-{asset[-8:]}'
        it = lib['items'].setdefault(iid, {'id': iid, 'title': (posts[0].get('text') or '').split('\n')[0][:90], 'foundation': 'legacy', 'format': 'legacy',
                                           'createdAt': posts[0].get('createdAt'), 'status': 'uploaded', 'posts': {}, 'metrics': {}, 'legacy': True})
        for p in posts:
            plat = PLATFORM_OF.get(p['channelId'], p.get('channelService'))
            it['posts'][plat] = {'id': p['id'], 'status': p['status'], 'dueAt': p.get('dueAt'), 'assetId': asset}
        added += 1
    save('library.json', lib)
    return added


# ---------------------------------------------------------------- queue
def queue_plan(dump, settings=None, at: datetime | None = None) -> dict:
    """Decide which drafts to schedule, never exceeding the scheduled cap or 2/day per platform.
    Pairs a video's TikTok and Instagram drafts into the same slot when it can."""
    settings = settings or load('settings.json')
    at = at or now_utc()
    tz = ZoneInfo(settings.get('timezone', 'America/Toronto'))
    posts = posts_of(dump)
    lib = library()
    if settings.get('paused'):
        return {'paused': True, 'actions': []}
    scheduled = [p for p in posts if p['status'] in ('scheduled', 'sending')]
    # platforms on hold (e.g. TikTok during an appeal): their drafts stay drafts and are never scheduled
    hold = set(settings.get('scheduleHold') or [])
    drafts = [p for p in posts if p['status'] == 'draft' and PLATFORM_OF.get(p['channelId']) not in hold]
    cap = settings.get('scheduledCap', 10)
    free = cap - len(scheduled)
    per_day = settings.get('videosPerDay', 2)
    times = [tuple(map(int, t.split(':'))) for t in settings.get('times', ['12:00', '18:00'])][:per_day]
    taken = defaultdict(list)  # (platform, local date) -> [local datetimes]
    for p in scheduled:
        d = parse(p['dueAt']).astimezone(tz)
        taken[(PLATFORM_OF.get(p['channelId']), d.date())].append(d)
    # which video does each draft belong to? (library post ids, else the shared media asset)
    owner = {}
    for it in lib['items'].values():
        for plat, info in it.get('posts', {}).items():
            if info.get('id'):
                owner[info['id']] = it['id']
    groups = defaultdict(dict)
    order = {}
    for p in drafts:
        vid = owner.get(p['id']) or 'asset:' + ((p.get('assets') or [{}])[0].get('id') or p['id'])
        groups[vid][PLATFORM_OF.get(p['channelId'])] = p
        order[vid] = min(order.get(vid, '9'), p.get('createdAt') or '9')

    def priority(vid):
        it = lib['items'].get(vid, {})
        # engine videos that passed QA first, then oldest drafts
        qa = it.get('qa') or {}
        passed = qa.get('pass') if isinstance(qa, dict) else str(qa).lower() == 'pass'
        return (0 if passed else 1 if vid in lib['items'] else 2, order[vid])

    queue = sorted(groups, key=priority)
    actions = []
    day = at.astimezone(tz).date()
    horizon = 14
    for offset in range(horizon):
        if free <= 0 or not queue:
            break
        d = day + timedelta(days=offset)
        for hh, mm in times:
            if free <= 0 or not queue:
                break
            slot = datetime(d.year, d.month, d.day, hh, mm, tzinfo=tz)
            if slot <= at + timedelta(minutes=20):
                continue
            # a video goes to every platform it has a draft for, if that platform has room that day and near that time
            for vid in list(queue):
                g = groups[vid]
                plats = [pl for pl in g if len(taken[(pl, d)]) < per_day and all(abs((slot - x).total_seconds()) > 5400 for x in taken[(pl, d)])]
                if not plats:
                    continue
                if len(g) > free:
                    continue  # only start a video when every platform it's going to fits under the cap
                for pl in plats[:free]:
                    actions.append({'action': 'schedule', 'postId': g[pl]['id'], 'platform': pl, 'video': vid, 'dueAt': slot.isoformat(), 'local': slot.strftime('%a %b %d %H:%M')})
                    taken[(pl, d)].append(slot)
                    free -= 1
                    del g[pl]
                if not g:
                    queue.remove(vid)
                break
    draft_posts_left = sum(len(g) for g in groups.values()) - len(actions) + sum(1 for a in actions if False)
    return {
        'paused': False,
        'onHold': sorted(hold),
        'scheduledNow': len(scheduled),
        'cap': cap,
        'actions': actions,
        'draftsLeftAfter': len(drafts) - len(actions),
        'draftTarget': settings.get('draftTarget', 12),
        'needMoreDrafts': len(drafts) - len(actions) < settings.get('draftTarget', 12),
    }


# ---------------------------------------------------------------- metrics
def ingest_metrics(dump):
    lib = library()
    by_post = {}
    for it in lib['items'].values():
        for plat, info in it.get('posts', {}).items():
            if info.get('id'):
                by_post[info['id']] = (it, plat)
    hist = load('metrics.json', {'snapshots': []})
    n = 0
    for p in posts_of(dump):
        hit = by_post.get(p['id'])
        if not hit or not p.get('metrics'):
            continue
        it, plat = hit
        m = {x['type']: x.get('value') for x in p['metrics']}
        dur = None
        for a in p.get('assets') or []:
            if a.get('video', {}).get('durationMs'):
                dur = a['video']['durationMs'] / 1000
        sc = score_post(m, dur)
        it.setdefault('metrics', {})[plat] = {**m, **sc, 'updatedAt': p.get('metricsUpdatedAt'), 'sentAt': p.get('sentAt')}
        it['posts'][plat]['status'] = p['status']
        it['status'] = 'published'
        hist['snapshots'].append({'at': now_utc().isoformat(), 'video': it['id'], 'platform': plat, **m})
        n += 1
    hist['snapshots'] = hist['snapshots'][-5000:]
    save('library.json', lib)
    save('metrics.json', hist)
    return n


# ---------------------------------------------------------------- creative brief
def brief(at: datetime | None = None) -> dict:
    at = at or now_utc()
    settings = load('settings.json')
    lib = library()
    strategy = load('strategy.json', {'series': {}, 'lessons': [], 'retired': []})
    formats = json.load(open(os.path.join(CATALOG, 'formats.json')))
    items = [it for it in lib['items'].values() if not it.get('legacy')]
    recent = sorted(items, key=lambda x: x.get('createdAt') or '', reverse=True)
    # foundation mix over the last 14 days vs the target
    cutoff = (at - timedelta(days=14)).isoformat()
    made = defaultdict(int)
    for it in items:
        if (it.get('createdAt') or '') >= cutoff:
            made[it.get('foundation')] += 1
    total = sum(made.values()) + settings['videosPerDay']
    alloc = settings['allocation']
    plan = []
    counts = dict(made)
    for _ in range(settings['videosPerDay']):
        f = max(alloc, key=lambda k: alloc[k] / 100 * total - counts.get(k, 0))
        counts[f] = counts.get(f, 0) + 1
        plan.append(f)
    # what worked in the last 7 days, per platform, judged at least 48 h after posting
    scored = []
    for it in lib['items'].values():
        for plat, m in (it.get('metrics') or {}).items():
            sent = parse(m.get('sentAt'))
            if sent and timedelta(hours=48) <= at - sent <= timedelta(days=9):
                scored.append({'video': it['id'], 'platform': plat, 'title': it.get('title'), 'format': it.get('format'), 'series': it.get('series'),
                               'hook': it.get('hook'), 'score': m.get('score'), 'views': m.get('views'), 'watchShare': m.get('watchShare'), 'engagementPerView': m.get('engagementPerView')})
    scored.sort(key=lambda x: x['score'] or 0, reverse=True)
    used_recent = [(it.get('format'), it.get('topic')) for it in recent[:6]]
    used_formats_30 = {it.get('format') for it in items if (it.get('createdAt') or '') >= (at - timedelta(days=30)).isoformat()}
    untried = [k for k in formats if k not in used_formats_30]
    # series health: keep going while it holds up, retire after 4+ episodes trending down
    series = []
    for name, s in strategy.get('series', {}).items():
        eps = [it for it in items if it.get('series') == name]
        sc = [max((m.get('score') or 0) for m in (e.get('metrics') or {}).values()) if e.get('metrics') else None for e in sorted(eps, key=lambda e: e.get('createdAt') or '')]
        sc = [x for x in sc if x is not None]
        trend = 'unknown' if len(sc) < 2 else ('down' if sc[-1] < sc[0] * 0.8 else 'up' if sc[-1] > sc[0] * 1.2 else 'flat')
        series.append({'name': name, 'premise': s.get('premise'), 'episodes': len(eps), 'trend': trend, 'retire': len(eps) >= 4 and trend == 'down', 'nextIdeas': s.get('nextIdeas', [])})
    return {
        'date': at.astimezone(ZoneInfo(settings['timezone'])).date().isoformat(),
        'make': plan,
        'allocationTarget': alloc,
        'last14Days': dict(made),
        'topLast7Days': scored[:6],
        'bottomLast7Days': scored[-3:] if len(scored) > 3 else [],
        'dataNote': 'little data yet: treat results as directional' if len(scored) < 10 else '',
        'avoidRepeating': used_recent,
        'formatsNotTriedIn30Days': untried,
        'series': series,
        'lessons': strategy.get('lessons', [])[-12:],
        'retired': strategy.get('retired', []),
        'lengthRange': [settings['minLength'], settings['maxLength']],
        # creative rotation: never repeat the last styles/hooks; list every studio style that exists
        'recentStyles': [it.get('style') for it in sorted(items, key=lambda x: x.get('createdAt') or '', reverse=True) if it.get('style')][:6],
        'recentHooks': [it.get('hookType') for it in sorted(items, key=lambda x: x.get('createdAt') or '', reverse=True) if it.get('hookType')][:6],
        'recentTopics': [it.get('topic') for it in sorted(items, key=lambda x: x.get('createdAt') or '', reverse=True) if it.get('topic')][:8],
        # creative rules every new video follows (hook first, trend check, voice): read these before writing
        'readFirst': ['engine/studio/PLAYBOOK.md', 'engine/studio/HOOKS.md', 'engine/studio/TRENDS.md', 'engine/studio/ELEVENLABS.md'],
        'sayEarly': 'on screen within the first 5 s, worked into the hook: Kyro is a free, no-code Discord bot maker (facts kyro_free, kyro_no_code); both captions mention free',
        'voiceGate': 'run python3 engine/voice.py check before any ElevenLabs generation; if download is false use Kokoro and spend no credits',
        'trendCheck': 'calendar for the next 7 days plus one web search for films, games or big updates out this week; pick one theme or none (see TRENDS.md)',
        'studioStyles': sorted(f[2:-3] for f in os.listdir(os.path.join(os.path.dirname(CATALOG), 'studio')) if f.startswith('s_') and f.endswith('.py')),
    }


# ---------------------------------------------------------------- weekly
def weekly(at: datetime | None = None) -> dict:
    at = at or now_utc()
    lib = library()
    rows = []
    for it in lib['items'].values():
        for plat, m in (it.get('metrics') or {}).items():
            sent = parse(m.get('sentAt'))
            if sent and at - sent <= timedelta(days=7):
                rows.append({'platform': plat, 'foundation': it.get('foundation'), 'format': it.get('format'), 'series': it.get('series'), 'mood': it.get('mood'),
                             'characters': ','.join(sorted(it.get('characters') or [])), 'title': it.get('title'), 'hook': it.get('hook'), **{k: m.get(k) for k in ('views', 'score', 'watchShare', 'engagementPerView', 'sharesPerView', 'savesPerView')}})

    def group(key):
        g = defaultdict(list)
        for r in rows:
            g[(r['platform'], r.get(key))].append(r)
        return sorted(({'platform': k[0], key: k[1], 'videos': len(v), 'avgScore': round(sum(x['score'] or 0 for x in v) / len(v), 4),
                        'avgViews': round(sum(x['views'] or 0 for x in v) / len(v), 1)} for k, v in g.items()), key=lambda x: (x['platform'], -x['avgScore']))

    return {'videos': len(rows), 'byFormat': group('format'), 'byFoundation': group('foundation'), 'bySeries': group('series'), 'byCharacters': group('characters'),
            'byMood': group('mood'), 'best': sorted(rows, key=lambda r: -(r['score'] or 0))[:5], 'worst': sorted(rows, key=lambda r: r['score'] or 0)[:5],
            'signups': signups_vs_views(rows)}


def signups_vs_views(rows: list[dict]) -> dict | None:
    """Kyro's real signups by source (state/signups.json, fetched in the weekly run) next to each platform's views."""
    path = os.path.join(STATE, 'signups.json')
    if not os.path.exists(path):
        return None
    data = json.load(open(path))
    week = {s['source']: s for s in (data.get('sources') or {}).get('d7', [])}
    out = []
    for plat in sorted({r['platform'] for r in rows} | {'tiktok', 'instagram'}):
        views = sum(r['views'] or 0 for r in rows if r['platform'] == plat)
        s = week.get(plat, {})
        n = s.get('signups', 0)
        out.append({'platform': plat, 'views7': views, 'signups7': n, 'madeBot7': s.get('made_bot', 0), 'paid7': s.get('paid', 0),
                    'signupsPer1kViews': round(n * 1000 / views, 2) if views else None})
    return {'fetchedAt': data.get('generatedAt'), 'totals': data.get('totals'), 'byPlatform': out,
            'otherSources7': [s for k, s in week.items() if k not in ('tiktok', 'instagram')]}


if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'brief':
        print(json.dumps(brief(), indent=1))
    elif cmd == 'queue':
        print(json.dumps(queue_plan(json.load(open(sys.argv[2]))), indent=1))
    elif cmd == 'metrics':
        print(json.dumps({'updated': ingest_metrics(json.load(open(sys.argv[2])))}))
    elif cmd == 'weekly':
        print(json.dumps(weekly(), indent=1))
    elif cmd == 'add':
        print(json.dumps(add_item(sys.argv[2]), indent=1))
    elif cmd == 'set':
        print(json.dumps(set_field(sys.argv[2], sys.argv[3], json.loads(sys.argv[4])))[:500])
    elif cmd == 'import-legacy':
        print(json.dumps({'adopted': import_legacy(json.load(open(sys.argv[2])))}))
