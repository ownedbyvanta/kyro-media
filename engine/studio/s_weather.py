"""Style 12: TV weather broadcast (Bot News Network ep. 2). Hook: news parody, 'winter has hit your server'.
Visual: big channel map with animated weather, presenter, ticker. Topic: levels, streaks and giveaways for a quiet chat."""
import math, random
from core import *

V = 'af_nova'
tl = Timeline()
tl.wait(0.1)
tl.say("Winter has officially hit your Discord server.", V, 1.1, gap=0.15); tl.mark('general')
tl.say("General is frozen solid. Last message: lol. From Tuesday.", V, 1.1, gap=0.2); tl.mark('memes')
tl.say("Over in memes, heavy reposts.", V, 1.1, gap=0.2); tl.mark('voice')
tl.say("And in voice chat, one guy. Nobody knows why.", V, 1.1, gap=0.3); tl.mark('front'); tl.sfx('riser', at=tl.t - .4, gain=.5)
tl.say("But here comes a warm front!", V, 1.12, gap=0.1); tl.mark('mods')
L = tl.say("Levels, streaks, and giveaways, all from your own bot.", V, 1.08, gap=0.2); tl.mark('sun'); tl.sfx('ding')
tl.say("Outlook: reasons to say good morning.", V, 1.08, gap=0.25); tl.mark('cta'); tl.sfx('logo', at=tl.t + .2)
tl.say("Make yours free. Kyro hosting dot X Y Z. Back to you, Jay.", V, 1.08, gap=0.2)
DUR = tl.t + 1.4; M = tl.marks
MT = [L['words'][i][1] for i in (0, 1, 3)]
for a in MT: tl.sfx('pop', at=a, gain=.7)
rng = random.Random(3)
SNOW = [(rng.random() * W, rng.random() * 1000, rng.uniform(4, 10), rng.uniform(120, 300)) for _ in range(90)]

# regions of the "server map": name, centre, outline points
def blob(cx, cy, rx, ry, seed):
    r = random.Random(seed); return [(cx + math.cos(a / 14 * 6.283) * rx * r.uniform(.86, 1.08), cy + math.sin(a / 14 * 6.283) * ry * r.uniform(.86, 1.08)) for a in range(14)]
REG = {'general': (400, 560, blob(400, 560, 320, 190, 1)), 'memes': (735, 830, blob(735, 830, 235, 165, 2)), 'voice': (290, 925, blob(290, 925, 220, 165, 5))}
LAB = {'general': '#general', 'memes': '#memes', 'voice': 'voice chat'}

def smooth(c, P):
    n = len(P); mid = lambda a, b: ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
    c.move_to(*mid(P[-1], P[0]))
    for i in range(n):
        p, q = P[i], mid(P[i], P[(i + 1) % n]); x0, y0 = c.get_current_point()
        c.curve_to(x0 + (p[0] - x0) * .66, y0 + (p[1] - y0) * .66, q[0] + (p[0] - q[0]) * .66, q[1] + (p[1] - q[1]) * .66, *q)
    c.close_path()

def cloud(c, x, y, s, col='#e2e8f0'):
    c.set_source_rgb(*hexrgb(col))
    for dx, dy, r in ((-52, 8, 36), (-12, -18, 50), (42, 2, 40)): c.arc(x + dx * s, y + dy * s, r * s, 0, 7); c.fill()
    rrect(c, x - 86 * s, y + 4 * s, 168 * s, 40 * s, 20 * s); c.fill()

def flake(c, x, y, r, t):
    c.set_source_rgb(1, 1, 1); c.set_line_width(r * .16); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(6):
        a = i * math.pi / 3 + t * .5; ex, ey = x + math.cos(a) * r, y + math.sin(a) * r; c.move_to(x, y); c.line_to(ex, ey); c.stroke()
        for d in (-.5, .5): c.move_to(x + math.cos(a) * r * .6, y + math.sin(a) * r * .6); c.line_to(x + math.cos(a) * r * .6 + math.cos(a + d) * r * .32, y + math.sin(a) * r * .6 + math.sin(a + d) * r * .32); c.stroke()

def sun(c, x, y, r, t):
    c.set_source_rgb(*hexrgb('#fbbf24')); c.set_line_width(r * .2); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(10): a = i * .6283 + t * .7; c.move_to(x + math.cos(a) * r * 1.3, y + math.sin(a) * r * 1.3); c.line_to(x + math.cos(a) * r * 1.65, y + math.sin(a) * r * 1.65); c.stroke()
    c.arc(x, y, r, 0, 7); c.fill()

def chip(c, x, y, s, k, bg, fg='#ffffff', size=48):
    if k <= 0: return
    font(c, size); w = tw(c, s) + 48; c.save(); c.translate(x, y); c.scale(k, k)
    c.set_source_rgb(*hexrgb(bg)); rrect(c, -w / 2, -size * .95, w, size * 1.5, 18); c.fill(); text(c, s, 0, size * .18, size, fg); c.restore()

def presenter(c, x, y, t, px, py):
    """flat presenter pointing at (px, py); y is the waist line"""
    talk = tl.talk(t); bob = math.sin(t * 2.4) * 5
    c.save(); c.translate(0, bob)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    sx, sy = x - 100, y - 220; d = math.hypot(px - sx, py - sy); r = min(1, 270 / d); hx, hy = sx + (px - sx) * r, sy + (py - sy) * r
    c.set_source_rgb(*hexrgb('#be123c')); c.set_line_width(66); c.move_to(sx + 10, sy + 14); c.line_to(hx, hy); c.stroke()
    c.set_source_rgb(*hexrgb('#c98a5e')); c.arc(hx, hy, 34, 0, 7); c.fill()
    c.set_line_width(17); c.move_to(hx, hy); c.line_to(hx + (px - sx) / d * 62, hy + (py - sy) / d * 62); c.stroke()
    c.set_source_rgb(*hexrgb('#3b1d12')); rrect(c, x - 106, y - 500, 212, 260, 100); c.fill()  # hair behind
    c.set_source_rgb(*hexrgb('#e11d48')); rrect(c, x - 142, y - 262, 284, 420, 86); c.fill()
    c.set_source_rgb(*hexrgb('#c98a5e')); c.rectangle(x - 28, y - 310, 56, 70); c.fill()
    c.set_source_rgb(*hexrgb('#ffffff')); c.move_to(x - 46, y - 262); c.line_to(x + 46, y - 262); c.line_to(x, y - 190); c.close_path(); c.fill()
    c.set_source_rgb(*hexrgb('#d99a6c')); c.save(); c.translate(x, y - 385); c.scale(.86, 1); c.arc(0, 0, 96, 0, 7); c.restore(); c.fill()
    c.set_source_rgb(*hexrgb('#3b1d12')); c.save(); c.translate(x, y - 436); c.rotate(-.12); c.scale(1, .5); c.arc(0, 0, 96, math.pi, 0); c.restore(); c.fill()
    blink = .1 if t % 2.7 < .09 else 1
    for e in (-34, 30): c.set_source_rgb(.1, .06, .06); c.save(); c.translate(x + e - 5, y - 390); c.scale(1, blink); c.arc(0, 0, 10, 0, 7); c.restore(); c.fill()
    c.set_source_rgb(*hexrgb('#7f1d1d')); c.save(); c.translate(x - 4, y - 340); c.scale(1, .25 + talk * .75); c.arc(0, 0, 22, 0, 7); c.restore(); c.fill()
    c.restore()

def draw(c, t):
    warm = ease_io(prog(t, M['front'] + .2, 2.2))
    g = cairo.LinearGradient(0, 0, 0, H)
    for o, a, b in ((0, '#0c2a5b', '#0369a1'), (1, '#123a78', '#0ea5e9')): g.add_color_stop_rgb(o, *[lerp(p, q, warm) for p, q in zip(hexrgb(a), hexrgb(b))])
    c.set_source(g); c.paint()
    c.set_source_rgba(1, 1, 1, .06); c.set_line_width(3)
    for i in range(12): c.move_to(0, i * 120 + 60); c.line_to(W, i * 120 + 60); c.move_to(i * 100, 0); c.line_to(i * 100, 1300); c.stroke()
    for k_, (x, y, P) in REG.items():  # the map
        thaw = ease_io(prog(t, M['front'] + .5 + (W - x) / 900, 1.0))
        hot = t < M['front'] and t >= M.get(k_, 99) and t < {'general': M['memes'], 'memes': M['voice'], 'voice': M['front']}[k_]
        c.save(); c.translate(x, y); z = 1.05 if hot else 1; c.scale(z, z); c.translate(-x, -y)
        c.save(); c.translate(0, 16); smooth(c, P); c.restore(); c.set_source_rgba(0, 0, 0, .3); c.fill()
        smooth(c, P); c.set_source_rgb(*[lerp(p, q, thaw) for p, q in zip(hexrgb('#93c5fd' if k_ != 'general' else '#dbeafe'), hexrgb('#4ade80'))]); c.fill_preserve()
        c.set_source_rgba(1, 1, 1, .95 if hot else .45); c.set_line_width(9 if hot else 5); c.stroke()
        text(c, LAB[k_], x, y + (-70 if k_ == 'general' else -55), 66 if k_ == 'general' else 54, '#0c2a5b')
        if thaw < .5:
            if k_ == 'general': flake(c, x - 190, y + 45, 52, t)
            elif k_ == 'memes':
                cloud(c, x, y + 15, .95, '#475569')
                for i in range(5): yy = (t * 260 + i * 41) % 90; c.set_source_rgba(1, 1, 1, .9); c.save(); c.translate(x - 64 + i * 32, y + 66 + yy * .7); rrect(c, -11, -9, 22, 18, 4); c.fill(); c.restore()
            else:  # one lonely guy in voice
                c.set_source_rgb(*hexrgb('#0c2a5b')); c.arc(x, y + 15, 34, 0, 7); c.fill(); c.arc(x, y + 112, 60, math.pi, 0); c.fill()
                c.set_source_rgba(*hexrgb('#22c55e'), .5 + .5 * math.sin(t * 5)); c.set_line_width(7); c.arc(x, y + 15, 44, 0, 7); c.stroke()
        elif not (k_ != 'memes' and M['mods'] <= t < M['cta']): sun(c, x, y + 55, 42 if k_ == 'general' else 38, t)
        c.restore()
    if M['general'] + .9 < t < M['memes']: chip(c, 470, 610, 'lol  ·  Tuesday', back(prog(t, M['general'] + 1.4, .3)), '#1e3a8a', size=46)
    for x, y, r, v in SNOW:  # snow over the map until it warms up
        c.set_source_rgba(1, 1, 1, .85 * (1 - warm)); c.arc((x + math.sin(t * 1.4 + y) * 26) % W, 365 + (y + t * v) % 900, r, 0, 7); c.fill()
    if t >= M['front']:  # warm front sweeps right to left, the classic red line with half circles
        fx_ = lerp(1200, -260, ease_io(prog(t, M['front'], 2.4)))
        c.set_source_rgb(*hexrgb('#ef4444')); c.set_line_width(14); c.move_to(fx_ + 60, 380); c.curve_to(fx_ - 60, 600, fx_ + 80, 850, fx_ - 20, 1120); c.stroke()
        for i in range(6): c.arc(fx_ + 8 - 8 * math.sin(i), 440 + i * 125, 36, math.pi / 2, 3 * math.pi / 2); c.fill()
    # module chips land as they are named
    for a, s, (x, y), col in zip(MT, ('LEVELS', 'STREAKS', 'GIVEAWAYS'), ((400, 590), (290, 945), (310, 1140)), ('#7c3aed', '#ea580c', '#db2777')):
        if a <= t < M['cta']: chip(c, x, y, s, back(prog(t, a, .35)), col, size=68)
    tgt = REG['general'] if t < M['memes'] else REG['memes'] if t < M['voice'] else REG['voice'] if t < M['front'] else REG['general']
    if t < M['cta']: presenter(c, 830, 1330, t, tgt[0] + 60, tgt[1] + 120)
    # header = hook, on from frame 1
    c.set_source_rgb(*hexrgb('#dc2626')); rrect(c, 60, 180, 150, 80, 14); c.fill(); text(c, 'BNN', 135, 240, 58, '#ffffff', 'Anton', False)
    text(c, 'SERVER FORECAST', 235, 243, 66, '#ffffff', 'Anton', False, 'left')
    if t < M['front']: text(c, 'your server is frozen', 60, 335, 70, '#bae6fd', align='left')
    elif t < M['cta']: text(c, 'warm front incoming', 60, 335, 70, '#fde047', align='left')
    # captions strip, then ticker
    if t < M['cta']:
        c.set_source_rgb(*hexrgb('#f8fafc')); c.rectangle(0, 1320, W, 150); c.fill(); c.set_source_rgb(*hexrgb('#dc2626')); c.rectangle(0, 1320, W, 10); c.fill()
        captions(c, tl, t, y=1420, size=66, color='#0f172a', hi='#dc2626', stroke=None, per=4, max_w=860)
    else:
        k = back(prog(t, M['cta'], .5)); c.save(); c.translate(W / 2, 1180); c.scale(k, k)
        c.set_source_rgb(*hexrgb('#f8fafc')); rrect(c, -470, -110, 940, 350, 40); c.fill()
        text(c, 'Warm up your server', 0, -10, 72, '#0f172a'); text(c, 'kyrohosting.xyz', 0, 100, 102, '#dc2626'); text(c, 'free plan  ·  no code', 0, 180, 46, '#334155'); c.restore()
    c.set_source_rgb(*hexrgb('#0b1b3a')); c.rectangle(0, 1470, W, 74); c.fill()
    s = 'local lurker types, deletes it   •   mods report black ice in #rules   •   bot list: partly crowded   •   '
    font(c, 40); w = tw(c, s); x = -(t * 170) % w - w
    for i in range(3): text(c, s, x + i * w, 1521, 40, '#e2e8f0', bold=False, align='left')
    c.set_source_rgb(*hexrgb('#081226')); c.rectangle(0, 1544, W, H); c.fill()

def bed(dur):
    """weather-channel muzak: bossa drums, electric piano, walking bass, 126 BPM"""
    n = int(dur * SR) + SR; out = np.zeros(n); b = 60 / 126
    ch = [[60, 64, 67, 71], [57, 60, 64, 67], [62, 65, 69, 72], [55, 59, 62, 65]]
    for s in range(int(dur / (b / 2)) + 2):
        t0 = s * b / 2; k = ch[(s // 8) % 4]; L = int(SR * b * 1.4); T = np.arange(L) / SR
        if s % 8 in (0, 3, 6): place(out, sum(np.sin(2 * np.pi * note(m) * T + .8 * np.sin(2 * np.pi * note(m) * T) * np.exp(-T * 8)) for m in k) * np.exp(-T * 5) * .07, t0)
        if s % 2 == 0: place(out, osc('tri', note([k[0], k[2], k[0] + 12, k[2]][(s // 2) % 4] - 24), L) * np.exp(-T * 5) * .26, t0)
        if s % 8 in (1, 4, 7): place(out, np.sin(2 * np.pi * note(k[(s * 3) % 4] + 24) * T) * np.exp(-T * 9) * .12, t0)
        place(out, hat() * (.26 if s % 2 else .14), t0)
        if s % 4 == 0: place(out, kick() * .4, t0)
        if s % 8 in (3, 6): place(out, snare()[:int(SR * .05)] * .35, t0)
    return (out / np.max(np.abs(out)) * .6).astype(np.float32)

AUDIO = mixdown(tl, DUR, bed(DUR), 0.45)
if __name__ == '__main__':
    import sys
    if sys.argv[1] == 'stills': stills(draw, [0.05, 1.5, M['general'] + 2.2, M['memes'] + .8, M['voice'] + 1, M['front'] + 1.1, M['mods'] + 2, M['sun'] + 1, M['cta'] + 1.5], sys.argv[2], scale=.25)
    else: render(draw, DUR, sys.argv[1], AUDIO)
    print(round(DUR, 2))
