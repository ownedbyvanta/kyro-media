"""
Builds dashboard/data.json from the engine state and the latest Buffer snapshot (state/buffer.json).

    python3 build_dashboard.py
"""
from __future__ import annotations
import json
import os
from datetime import datetime, timedelta, timezone

import engine

ROOT = engine.ROOT


def main():
    lib = engine.library()
    settings = engine.load('settings.json')
    buffer = engine.posts_of(engine.load('buffer.json', []))
    runs = engine.load('runs.json', [])
    facts = engine.load('facts.json', {})
    strategy = engine.load('strategy.json', {'series': {}, 'lessons': []})
    requests = engine.load('requests.json', [])
    now = datetime.now(timezone.utc)
    today = now.date().isoformat()
    title_of = {}
    items = []
    for it in sorted(lib['items'].values(), key=lambda x: x.get('createdAt') or '', reverse=True):
        script_text = ''
        if it.get('script') and os.path.exists(os.path.join(ROOT, it['script'])):
            src = open(os.path.join(ROOT, it['script'])).read()
            if it['script'].endswith('.py'):  # studio style: spoken lines are the tl.say(...) calls
                import re
                script_text = '\n'.join(re.findall(r'tl\.say\("([^"]+)"', src)) or '(text-only video, no voice)'
            else:
              s = json.loads(src)
              script_text = '\n'.join(f"[{sc.get('env')}] " + ' / '.join(f"{b.get('who', '')}: {b.get('line') or '(' + (b.get('overlay') or {}).get('type', '') + ')'}" for b in sc.get('beats', [])) for sc in s.get('scenes', []))
        for p in (it.get('posts') or {}).values():
            if p.get('id'):
                title_of[p['id']] = it.get('title')
        items.append({**{k: it.get(k) for k in ('id', 'title', 'foundation', 'format', 'series', 'episode', 'hook', 'concept', 'status', 'createdAt', 'posts', 'metrics', 'qa', 'claims', 'captions', 'mediaFile', 'thumbFile', 'style', 'hookType', 'music', 'length')}, 'scriptText': script_text})
    for p in buffer:
        title_of.setdefault(p['id'], (p.get('text') or '').split('\n')[0][:80])
    view = lambda p: {'id': p['id'], 'platform': engine.PLATFORM_OF.get(p['channelId'], p.get('channelService')), 'dueAt': p.get('dueAt'), 'createdAt': p.get('createdAt'), 'title': title_of.get(p['id']), 'error': p.get('error')}
    scheduled = sorted((view(p) for p in buffer if p['status'] in ('scheduled', 'sending')), key=lambda x: x['dueAt'] or '')
    drafts = [view(p) for p in buffer if p['status'] == 'draft']
    errors = [view(p) for p in buffer if p['status'] == 'error']
    week_ago = (now - timedelta(days=7)).isoformat()
    views7 = eng_num = 0
    for it in lib['items'].values():
        for m in (it.get('metrics') or {}).values():
            if (m.get('sentAt') or '') >= week_ago:
                views7 += m.get('views') or 0
                eng_num += (m.get('reactions') or 0) + (m.get('comments') or 0) + (m.get('shares') or 0) + (m.get('saves') or 0)
    wk = engine.weekly(now)
    br = engine.brief(now)
    reports = []
    rdir = os.path.join(engine.STATE, 'reports')
    for f in sorted(os.listdir(rdir), reverse=True)[:12] if os.path.isdir(rdir) else []:
        reports.append({'week': f.replace('.md', ''), 'text': open(os.path.join(rdir, f)).read()})
    data = {
        'generatedAt': now.isoformat(),
        'settings': settings,
        'overview': {
            'madeToday': sum(1 for it in lib['items'].values() if (it.get('createdAt') or '').startswith(today) and not it.get('legacy')),
            'uploadedToday': sum(1 for it in lib['items'].values() if (it.get('uploadedAt') or '').startswith(today)),
            'scheduled': len(scheduled), 'cap': settings.get('scheduledCap', 10), 'drafts': len(drafts),
            'views7': views7, 'engagement7': (eng_num / views7) if views7 else None, 'libraryCount': len(lib['items']),
            'failures7': sum(1 for r in runs if not r.get('ok') and (r.get('at') or '') >= week_ago) + len(errors),
        },
        'queue': {'scheduled': scheduled, 'drafts': drafts, 'errors': errors, 'cap': settings.get('scheduledCap', 10)},
        'library': items,
        'intelligence': {'byFormat': wk['byFormat'], 'best': wk['best'], 'series': br['series'], 'mix': br['last14Days'], 'lessons': strategy.get('lessons', [])[-20:],
                         'reports': reports, 'dataNote': br['dataNote']},
        'facts': [{'id': k, **v} for k, v in facts.items()],
        'runs': list(reversed(runs[-30:])),
        'failures': [r for r in reversed(runs[-50:]) if not r.get('ok')][:10],
        'requests': list(reversed(requests[-20:])),
    }
    out = os.path.join(ROOT, 'dashboard', 'data.json')
    json.dump(data, open(out + '.tmp', 'w'), ensure_ascii=False)
    os.replace(out + '.tmp', out)
    print(json.dumps({'library': len(items), 'scheduled': len(scheduled), 'drafts': len(drafts)}))


if __name__ == '__main__':
    main()
