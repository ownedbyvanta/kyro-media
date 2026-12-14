"""Style 7: flat isometric infographic. Hook: a number that hurts ('your server has 7 bots. it needs 1').
Visual: seven little bot cubes on a server platform merge into one. Topic: every module in one bot (consolidation)."""
import math
from core import *

V = 'bf_emma'
MODS = [('tickets', '#f97316'), ('levels', '#a855f7'), ('welcome', '#22c55e'), ('giveaways', '#ec4899'),
        ('moderation', '#ef4444'), ('birthdays', '#eab308'), ('economy', '#14b8a6')]
tl = Timeline()
tl.wait(0.1)
tl.say("Your server has seven bots.", V, 1.05, gap=0.2); tl.mark('list')
L = tl.say("Tickets. Levels. Welcome. Giveaways. Moderation. Birthdays. Economy.", V, 1.12, gap=0.2)
WORD_T = [a for _, a, _ in L['words']]
tl.mark('pain')
tl.say("Seven dashboards. Seven names in your member list.", V, 1.08, gap=0.25); tl.mark('merge'); tl.sfx('riser', at=tl.t - 0.6, gain=0.6)
tl.wait(0.9); tl.mark('one'); tl.sfx('impact', gain=0.6); tl.sfx('ding')
tl.say("Or one bot, with all of it built in.", V, 1.05, gap=0.2); tl.mark('yours')
tl.say("Your name on it. Free to start.", V, 1.05, gap=0.2); tl.mark('cta'); tl.sfx('logo', at=tl.t + 0.2)
tl.say("Kyro hosting dot X Y Z.", V, 1.0, gap=0.2)
DUR = tl.t + 1.5; M = tl.marks
for i in range(7): tl.sfx('pop', at=WORD_T[i], gain=0.7)

CX, CY, S = 540, 880, 1.0
C30, S30 = math.cos(math.pi / 6), 0.5
def iso(x, y, z): return CX + (x - y) * C30 * S, CY + (x + y) * S30 * S - z * S

def shade(col, k): r, g, b = hexrgb(col); return (r * k, g * k, b * k)

def cube(c, x, y, z, s, col, face=True, label=None):
    pts = lambda P: [iso(*p) for p in P]
    top = pts([(x - s, y - s, z + 2 * s), (x + s, y - s, z + 2 * s), (x + s, y + s, z + 2 * s), (x - s, y + s, z + 2 * s)])
    left = pts([(x - s, y + s, z), (x + s, y + s, z), (x + s, y + s, z + 2 * s), (x - s, y + s, z + 2 * s)])
    right = pts([(x + s, y - s, z), (x + s, y + s, z), (x + s, y + s, z + 2 * s), (x + s, y - s, z + 2 * s)])
    for P, k in ((left, 0.78), (right, 0.62), (top, 1.0)):
        c.move_to(*P[0]); [c.line_to(*p) for p in P[1:]]; c.close_path(); c.set_source_rgb(*shade(col, k)); c.fill()
    if face:  # two eyes on the left face
        for ex in (-0.45, 0.45):
            px, py = iso(x + ex * s, y + s, z + 1.2 * s); c.set_source_rgb(1, 1, 1); c.arc(px, py, s * 0.16, 0, 7); c.fill()
    if label:
        px, py = iso(x, y, z + 2 * s); font(c, 34); w = tw(c, label) + 30
        c.set_source_rgba(*hexrgb('#0f172a'), 0.9); rrect(c, px - w / 2, py - 92, w, 50, 25); c.fill()
        text(c, label, px, py - 56, 34, '#ffffff')

def platform(c, t):
    s = 360
    P = [iso(-s, -s, 0), iso(s, -s, 0), iso(s, s, 0), iso(-s, s, 0)]
    for dz, k in ((-40, 0.55),):
        Q = [iso(-s, s, dz), iso(s, s, dz), iso(s, s, 0), iso(-s, s, 0)]; c.move_to(*Q[0]); [c.line_to(*q) for q in Q[1:]]; c.close_path(); c.set_source_rgb(*shade('#334155', 0.8)); c.fill()
        Q = [iso(s, -s, dz), iso(s, s, dz), iso(s, s, 0), iso(s, -s, 0)]; c.move_to(*Q[0]); [c.line_to(*q) for q in Q[1:]]; c.close_path(); c.set_source_rgb(*shade('#334155', 0.65)); c.fill()
    c.move_to(*P[0]); [c.line_to(*p) for p in P[1:]]; c.close_path(); c.set_source_rgb(*hexrgb('#475569')); c.fill()
    c.set_source_rgba(1, 1, 1, 0.08); c.set_line_width(2)
    for i in range(-3, 4):
        a, b = iso(i * 100, -s, 0), iso(i * 100, s, 0); c.move_to(*a); c.line_to(*b); c.stroke()
        a, b = iso(-s, i * 100, 0), iso(s, i * 100, 0); c.move_to(*a); c.line_to(*b); c.stroke()
    px, py = iso(s, s, 0)
    text(c, 'YOUR SERVER', px, py + 80, 36, '#64748b')

SPOTS = [(-220, -200), (0, -240), (220, -200), (-250, 40), (250, 40), (-90, 230), (130, 230)]

def member_list(c, t, n, merged):
    x, y = 70, 300
    c.set_source_rgba(*hexrgb('#0f172a'), 0.9); rrect(c, x, y, 940, 120, 26); c.fill()
    text(c, f'BOTS — {n}', x + 40, y + 76, 42, '#94a3b8', align='left')
    for i in range(n):
        col = '#38bdf8' if merged else MODS[i][1]
        c.set_source_rgb(*hexrgb(col)); c.arc(x + 330 + i * 86, y + 60, 32, 0, 7); c.fill()
    if merged: text(c, 'CRUMBS', x + 400, y + 76, 42, '#ffffff', align='left')

def draw(c, t):
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *hexrgb('#e0f2fe')); g.add_color_stop_rgb(1, *hexrgb('#f8fafc')); c.set_source(g); c.paint()
    platform(c, t)
    merged = t >= M['one']
    if not merged:
        mk = ease_in(prog(t, M['merge'], 0.9))
        shown = 0
        for i, (name, col) in enumerate(MODS):
            appear = 0.25 + i * 0.12
            if t < appear: continue
            shown += 1
            k = back(prog(t, appear, 0.35)); x, y = SPOTS[i]
            x, y = lerp(x, 0, mk), lerp(y, 0, mk)
            hop = math.sin(prog(t, WORD_T[i], 0.45) * math.pi) * 140 if WORD_T[i] <= t < WORD_T[i] + 0.45 else 0
            z = 30 * abs(math.sin(t * 4 + i)) * (1 - mk) + hop + 260 * math.sin(mk * math.pi) * 0.6
            cube(c, x, y, z, 38 * k * (1 - 0.3 * mk), col, label=name if mk < 0.2 and k > 0.9 else None)
        member_list(c, t, max(shown, 1), False)
    else:
        k = elastic(prog(t, M['one'], 0.9))
        cube(c, 0, 0, 10 * abs(math.sin(t * 3)), 95 * k, '#38bdf8', label='CRUMBS' if k > 0.8 else None)
        if prog(t, M['one'], 1.0) < 1:
            for i in range(16):
                a = i / 16 * 6.283; r = 100 + 500 * ease_out(prog(t, M['one'], 1.0)); px, py = iso(0, 0, 100)
                c.set_source_rgba(*hexrgb(MODS[i % 7][1]), 1 - prog(t, M['one'], 1.0)); c.arc(px + math.cos(a) * r, py + math.sin(a) * r * 0.6, 14, 0, 7); c.fill()
        member_list(c, t, 1, True)
        if t >= M['yours']:  # the modules orbit the one bot
            for i, (name, col) in enumerate(MODS):
                a = i / 7 * 6.283 + t * 0.6; px, py = iso(0, 0, 120)
                x, y = px + math.cos(a) * 380, py + math.sin(a) * 160 + 60
                kk = back(prog(t, M['yours'] + i * 0.08, 0.3)); font(c, 30); w = tw(c, name) + 28
                c.save(); c.translate(x, y); c.scale(kk, kk)
                c.set_source_rgb(*hexrgb(col)); rrect(c, -w / 2, -30, w, 46, 23); c.fill(); text(c, name, 0, 2, 30, '#ffffff'); c.restore()
    # headline (hook) at the top
    if t < M['merge']:
        n = 7
        text(c, f'your server has {n} bots.', W / 2, 220, 74, '#0f172a')
    elif t < M['cta']:
        text(c, 'it needs one.', W / 2, 220, 84, '#0284c7')
    else:
        text(c, 'one bot. yours.', W / 2, 200, 84, '#0f172a')
        k = back(prog(t, M['cta'], 0.5)); c.save(); c.translate(W / 2, 1400); c.scale(k, k)
        text(c, 'kyrohosting.xyz', 0, 0, 96, '#0284c7'); text(c, 'free plan · $5 credit on sign-up', 0, 70, 38, '#334155', bold=False); c.restore()
    if t < M['cta']:
        captions(c, tl, t, y=1500, size=64, color='#0f172a', hi='#0284c7', stroke='#ffffff', per=3)

AUDIO = mixdown(tl, DUR, music('pluck', DUR, bpm=118), 0.5)
if __name__ == '__main__':
    import sys
    render(draw, DUR, sys.argv[1], AUDIO)
    print(round(DUR, 2))
