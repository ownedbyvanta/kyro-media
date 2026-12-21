"""Tests for the queue planner and scoring, using the same shapes Buffer returns (no network)."""
import json, os, shutil, tempfile
from datetime import datetime, timezone
import engine

TT, IG = engine.CHANNELS['tiktok'], engine.CHANNELS['instagram']

def post(pid, ch, status, due=None, asset='a', created='2026-12-13T05:00:00Z'):
    return {'id': pid, 'channelId': ch, 'status': status, 'dueAt': due, 'createdAt': created, 'assets': [{'id': asset, 'video': {'durationMs': 20000}}]}

def account(scheduled_days, drafts, sched_hour_utc=0):
    """real-account shape: each video = one TikTok + one Instagram post sharing a media asset"""
    ps = []
    for i, d in enumerate(scheduled_days):
        due = f'2026-12-{d:02d}T{sched_hour_utc:02d}:00:00Z'
        ps += [post(f's{i}t', TT, 'scheduled', due, f'sa{i}'), post(f's{i}i', IG, 'scheduled', due, f'sa{i}')]
    for i in range(drafts):
        ps += [post(f'd{i}t', TT, 'draft', None, f'da{i}', f'2026-12-13T05:{i:02d}:00Z'), post(f'd{i}i', IG, 'draft', None, f'da{i}', f'2026-12-13T05:{i:02d}:00Z')]
    return ps

SETTINGS = {'paused': False, 'timezone': 'America/Toronto', 'times': ['12:00', '18:00'], 'videosPerDay': 2, 'draftTarget': 12, 'scheduledCap': 10}
NOW = datetime(2026, 12, 13, 23, 30, tzinfo=timezone.utc)  # 6:30 PM Toronto

def setup():
    d = tempfile.mkdtemp()
    os.makedirs(os.path.join(d, 'state'))
    json.dump({'items': {}}, open(os.path.join(d, 'state', 'library.json'), 'w'))
    engine.STATE = os.path.join(d, 'state')
    return d

def test_full_queue_does_nothing():
    setup()
    r = engine.queue_plan(account([14, 15, 16, 17, 18], 9), SETTINGS, NOW)
    assert r['actions'] == [], r

def test_frees_up_and_pairs_platforms_without_exceeding_caps():
    setup()
    # Dec 14 (7 PM) published: 8 scheduled remain, 2 slots free
    r = engine.queue_plan(account([15, 16, 17, 18], 9), SETTINGS, NOW)
    a = r['actions']
    assert len(a) == 2, a
    assert {x['platform'] for x in a} == {'tiktok', 'instagram'}
    assert a[0]['dueAt'] == a[1]['dueAt'], 'a video goes to both platforms in the same slot'
    assert a[0]['video'] == a[1]['video']
    assert a[0]['local'].startswith('Mon Dec 14 12:00'), a[0]['local']

def test_never_more_than_two_a_day_per_platform():
    setup()
    r = engine.queue_plan(account([], 9), SETTINGS, NOW)
    per = {}
    for x in r['actions']:
        k = (x['platform'], x['dueAt'][:10])
        per[k] = per.get(k, 0) + 1
    assert len(r['actions']) == 10, len(r['actions'])
    assert max(per.values()) <= 2, per
    # two days of two slots (12:00, 18:00), plus one more slot
    assert sorted({x['local'] for x in r['actions']})[0].startswith('Mon Dec 14 12:00')

def test_does_not_split_a_pair_just_because_the_cap_is_nearly_full():
    setup()
    # 9 scheduled (4 pairs + one lone TikTok on a different day): 1 slot left, both platforms have room on Dec 14
    ps = account([15, 16, 17, 18], 9) + [post('x', TT, 'scheduled', '2026-12-20T00:00:00Z', 'zz')]
    r = engine.queue_plan(ps, SETTINGS, NOW)
    assert r['actions'] == [], r['actions']

def test_platforms_are_independent_when_one_is_full_that_day():
    setup()
    # 8 scheduled; TikTok already has 2 on Dec 14 (extra posts at 12:00 and 7 PM), Instagram has none that day
    ps = account([15, 16, 17], 9) + [post('t1', TT, 'scheduled', '2026-12-14T17:00:00Z', 'q1'), post('t2', TT, 'scheduled', '2026-12-15T00:00:00Z', 'q2')]
    r = engine.queue_plan(ps, SETTINGS, NOW)
    got = [(x['platform'], x['local'][:16]) for x in r['actions']]
    assert got == [('instagram', 'Mon Dec 14 12:00'), ('tiktok', 'Tue Dec 15 12:00')], got

def test_paused_does_nothing():
    setup()
    r = engine.queue_plan(account([], 3), {**SETTINGS, 'paused': True}, NOW)
    assert r['paused'] and not r['actions']

def test_skips_slots_too_soon_and_next_to_existing_posts():
    setup()
    # 18:00 today is in 30 min -> fine; 12:00 today already passed
    early = datetime(2026, 12, 13, 22, 30, tzinfo=timezone.utc)  # 5:30 PM (6 PM is 30 min away)
    r = engine.queue_plan(account([], 1), SETTINGS, early)
    assert r['actions'][0]['local'].startswith('Sun Dec 13 18:00'), r['actions'][0]['local']
    late = datetime(2026, 12, 13, 22, 45 + 0, tzinfo=timezone.utc)
    # an existing 7 PM post blocks 18:00 (within 90 min) but not 12:00 next day
    r = engine.queue_plan(account([14], 1, sched_hour_utc=0), SETTINGS, NOW)
    assert r['actions'][0]['local'].startswith('Mon Dec 14 12:00')

def test_scoring_prefers_retention_and_sharing_over_raw_views():
    a = engine.score_post({'views': 50000, 'reactions': 20, 'comments': 0, 'shares': 0, 'averageTimeWatched': 2}, 30)
    b = engine.score_post({'views': 5000, 'reactions': 300, 'comments': 40, 'shares': 120, 'averageTimeWatched': 18}, 30)
    assert b['score'] > a['score'], (a, b)

def test_held_platform_is_never_scheduled():
    setup()
    held = dict(SETTINGS, scheduleHold=['tiktok'])
    r = engine.queue_plan(account([15, 16], 4), held, NOW)
    a = r['actions']
    assert a, r
    assert all(x['platform'] == 'instagram' for x in a), a
    assert r['onHold'] == ['tiktok'], r


if __name__ == '__main__':
    n = 0
    for k, f in list(globals().items()):
        if k.startswith('test_'):
            f(); n += 1; print('ok', k)
    print(n, 'passed')
