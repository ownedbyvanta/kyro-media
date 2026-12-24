"""Receipt printer, ep. 'what's the catch?'. Hook: objection ('a free, no-code Discord bot maker? what's the catch?'), answered
with an honest itemised receipt, then the fine print (free bots nap after 5 days unused; one click wakes them; Pro never sleeps)."""
import math, random
from core import *

V = 'af_bella'; MONO = 'DejaVu Sans Mono'; INK = '#2b2522'
tl = Timeline(); tl.wait(0.1)
def prnt(name, at=None): tl.marks[name] = tl.t if at is None else at; tl.sfx('print', at=tl.marks[name], gain=.75)
tl.say("A free, no-code Discord bot maker? So what's the catch?", V, 1.1, gap=.2); tl.mark('fair')
tl.say("Fair. Here's the receipt.", V, 1.1, gap=.2); prnt('i1')
tl.say("Your own bot, with your name and picture. Zero dollars.", V, 1.1, gap=.22); prnt('i2')
tl.say("Every module. Five hundred seventy plus commands. Zero.", V, 1.1, gap=.22); prnt('i3')
tl.say("Code you have to write? None.", V, 1.1, gap=.25); prnt('tot')
tl.say("Total: nothing. So where's the catch?", V, 1.1, gap=.35); tl.mark('tear'); tl.sfx('tear')
tl.wait(.25); prnt('fine'); tl.sfx('ding', at=tl.t + .5)
tl.say("Here's the fine print.", V, 1.1, gap=.2); prnt('nap')
tl.say("If nobody uses your free bot for five days, it takes a nap.", V, 1.1, gap=.22); prnt('wake')
tl.say("One click wakes it up. Pro bots never sleep.", V, 1.1, gap=.22); tl.mark('rich'); tl.sfx('impact', at=tl.t + .1, gain=.6)
tl.say("That's it. That's the catch.", V, 1.05, gap=.3); prnt('cta'); tl.sfx('logo', at=tl.t + .35)
tl.say("Make yours free, plus five dollars credit. Kyro hosting dot X Y Z.", V, 1.08, gap=.2)
DUR = tl.t + 1.4; M = tl.marks
SLOT, PX, PW = 1215, 130, 820

def row(c, y, a, b, red=False):
    text(c, a, PX + 50, y + 62, 58, INK, MONO, True, 'left'); text(c, b, PX + PW - 50, y + 134, 58, '#d62f1f' if red else '#8a7f76', MONO, True, 'right')
def dash(c, y):
    c.set_source_rgb(*hexrgb(INK)); c.set_line_width(5); c.set_dash([20, 14]); c.move_to(PX + 45, y); c.line_to(PX + PW - 45, y); c.stroke(); c.set_dash([])
def b_head(c, y):
    text(c, 'FREE PLAN', W / 2, y + 190, 158, INK, 'Anton', False); text(c, 'itemised, honestly', W / 2, y + 275, 54, INK, MONO); dash(c, y + 325)
R1 = [(None, 350, b_head),
      ('i1', 175, lambda c, y: row(c, y, '1x bot, your name', '$0.00')),
      ('i2', 175, lambda c, y: row(c, y, '570+ commands', '$0.00')),
      ('i3', 175, lambda c, y: row(c, y, 'code to write', 'none')),
      ('tot', 150, lambda c, y: (dash(c, y + 22), text(c, 'TOTAL', PX + 50, y + 128, 92, INK, 'Anton', False, 'left'), text(c, '$0.00', PX + PW - 50, y + 128, 92, '#d62f1f', 'Anton', False, 'right')))]
def tick(c, y, s):
    text(c, s, PX + 60, y + 70, 56, INK, MONO, True, 'left'); c.set_source_rgb(*hexrgb('#0f9d58')); c.set_line_width(14); c.set_line_cap(cairo.LINE_CAP_ROUND)
    x = PX + PW - 120; c.move_to(x, y + 48); c.line_to(x + 22, y + 70); c.line_to(x + 60, y + 18); c.stroke(); c.set_line_cap(cairo.LINE_CAP_BUTT)
def b_nap(c, y):
    text(c, 'unused 5 days?', PX + 50, y + 70, 58, INK, MONO, True, 'left'); text(c, 'free bot naps', PX + PW - 50, y + 150, 58, '#d62f1f', MONO, True, 'right')
    for i, (dx, dy, sz) in enumerate(((0, 0, 40), (38, -34, 52), (84, -76, 64))): text(c, 'z', PX + 640 + dx, y + 70 + dy, sz, '#8a7f76', 'Anton', False)
def b_wake(c, y): tick(c, y, '1 click wakes it'); tick(c, y + 95, 'Pro never sleeps')
def b_cta(c, y):
    dash(c, y + 15); text(c, 'kyrohosting.xyz', W / 2, y + 135, 88, '#d62f1f'); text(c, 'free plan + $5 credit', W / 2, y + 215, 52, INK, MONO)
R2 = [('fine', 300, lambda c, y: (text(c, 'THE FINE PRINT', W / 2, y + 80, 56, '#8a7f76', MONO), text(c, 'THE CATCH', W / 2, y + 240, 150, INK, 'Anton', False), dash(c, y + 290))),
      ('nap', 220, b_nap), ('wake', 215, b_wake), ('cta', 270, b_cta)]

def feed(R, t):
    """printed length so far: every block feeds out in small mechanical steps"""
    return sum(h * (1 if m is None else round(ease_io(prog(t, M[m], .42)) * 9) / 9) for m, h, _ in R)
def paper(c, R, ln, t, lift=0, rot=0, torn=False):
    top = SLOT - ln - 60
    c.save(); c.translate(W / 2, SLOT); c.translate(0, -lift); c.rotate(rot + math.sin(t * 1.5) * .004); c.translate(-W / 2, -SLOT)
    if not torn: c.rectangle(-200, -900, W + 400, SLOT + 900); c.clip()
    def edge():
        n = 20; c.move_to(PX, top + 24)
        for i in range(n): c.line_to(PX + (i + .5) * PW / n, top); c.line_to(PX + (i + 1) * PW / n, top + 24)
        c.line_to(PX + PW, SLOT + 30)
        if torn:
            for i in range(n): c.line_to(PX + PW - (i + .5) * PW / n, SLOT + 6); c.line_to(PX + PW - (i + 1) * PW / n, SLOT + 30)
        else: c.line_to(PX, SLOT + 30)
        c.close_path()
    c.save(); c.translate(26, 26); edge(); c.restore(); c.set_source_rgba(.45, .06, .03, .35); c.fill()
    edge(); g = cairo.LinearGradient(0, SLOT - 230, 0, SLOT); g.add_color_stop_rgb(0, 1, .985, .95); g.add_color_stop_rgb(1, .86, .83, .78); c.set_source(g); c.fill()
    y = top + 60
    for m, h, f in R:
        if m is None or t >= M[m]: f(c, y)
        y += h
    c.restore()

rng = random.Random(4)
COINS = [(rng.uniform(40, W - 40), rng.uniform(0, 1.5), rng.uniform(34, 62), rng.uniform(3, 8), rng.uniform(-60, 60)) for _ in range(46)]
def coin(c, x, y, r, a):
    c.save(); c.translate(x, y); c.scale(max(.12, abs(math.cos(a))), 1)
    for rr, col in ((r, '#b45309'), (r * .9, '#fbbf24'), (r * .66, '#f59e0b')): c.set_source_rgb(*hexrgb(col)); c.arc(0, 0, rr, 0, 7); c.fill()
    c.set_source_rgb(*hexrgb('#fff3c4')); rrect(c, -r * .12, -r * .4, r * .24, r * .8, r * .1); c.fill(); c.restore()

def draw(c, t):
    rich = M['rich'] <= t
    c.set_source_rgb(*hexrgb('#ff6a4d')); c.paint()
    c.save(); c.translate(W / 2, SLOT); c.rotate(t * .05)  # slow sunburst, gold once the economy lands
    k = prog(t, M['fine'], .6)
    for i in range(14):
        a = i * math.pi / 7; c.move_to(0, 0); c.line_to(math.cos(a) * 2200, math.sin(a) * 2200); c.line_to(math.cos(a + .224) * 2200, math.sin(a + .224) * 2200); c.close_path()
    c.set_source_rgb(*[lerp(p, q, k) for p, q in zip(hexrgb('#ff5a3c'), hexrgb('#ffab2e'))]); c.fill(); c.restore()
    c.set_source_rgb(*hexrgb('#7a1f14')); c.rectangle(0, 1500, W, H); c.fill(); c.set_source_rgb(*hexrgb('#99291b')); c.rectangle(0, 1500, W, 26); c.fill()
    shake = math.sin(t * 95) * 4 if any(0 <= t - M[m] < .42 for m in ('i1', 'i2', 'i3', 'tot', 'fine', 'nap', 'wake', 'cta')) else 0
    c.save(); c.translate(0, shake)
    # printer back lip
    c.set_source_rgb(*hexrgb('#0d1418')); rrect(c, 70, SLOT - 34, 940, 90, 30); c.fill()
    if t < M['tear'] + .7:
        k = ease_in(prog(t, M['tear'], .6)); paper(c, R1, feed(R1, t), t, lift=k * 2300, rot=-.25 * k, torn=t >= M['tear'])
    if t >= M['fine']: paper(c, R2, feed(R2, t), t)
    # printer body
    g = cairo.LinearGradient(0, SLOT, 0, 1560); g.add_color_stop_rgb(0, *hexrgb('#34444d')); g.add_color_stop_rgb(1, *hexrgb('#1b262c')); c.set_source(g)
    rrect(c, 50, SLOT, 980, 345, 54); c.fill(); c.set_source_rgba(1, 1, 1, .14); rrect(c, 76, SLOT + 12, 928, 8, 4); c.fill()
    c.set_source_rgb(*hexrgb('#0d1418')); rrect(c, 96, SLOT + 52, 888, 160, 26); c.fill()
    c.set_source_rgb(*hexrgb('#b9f28d')); rrect(c, 110, SLOT + 66, 860, 132, 16); c.fill()
    for i in range(0, 132, 8): c.set_source_rgba(0, .25, 0, .05); c.rectangle(110, SLOT + 66 + i, 860, 3); c.fill()
    captions(c, tl, t, y=SLOT + 156, size=68, family=MONO, color='#4c7a34', hi='#0c2607', stroke=None, per=3, pop=False, max_w=790)
    on = int(t * 4) % 2
    for i, col in enumerate(('#22c55e', '#f59e0b', '#ef4444')):
        c.set_source_rgb(*hexrgb(col if (i == 0 or on) else '#4b5563')); c.arc(130 + i * 56, SLOT + 278, 17, 0, 7); c.fill()
    for i in range(5): c.set_source_rgb(*hexrgb('#4a5c66')); rrect(c, 560 + i * 86, SLOT + 250, 66, 56, 14); c.fill()
    c.restore()
    if t < M['fair'] + .25:  # hook, readable from frame 1
        k = ease_in(prog(t, M['fair'], .25)); c.save(); c.translate(W / 2, 400 - 700 * k); c.rotate(-.03)
        c.set_source_rgb(*hexrgb('#7a1f14')); rrect(c, -460, -175, 920, 370, 26); c.fill()
        text(c, 'FREE, NO-CODE DISCORD', 0, -60, 92, '#fffaf0', 'Anton', False); text(c, 'BOT MAKER?', 0, 40, 92, '#fffaf0', 'Anton', False); text(c, "WHAT'S THE CATCH?", 0, 140, 92, '#ffc53d', 'Anton', False); c.restore()
    if rich:
        dt = t - M['rich'] - .1
        k = prog(t, M['rich'] + .1, .22)
        if k > 0 and t < M['cta']:  # rubber stamp
            s = lerp(2.4, 1, ease_out(k)); c.save(); c.translate(W / 2 + 10, 290); c.rotate(-.12); c.scale(s, s)
            c.set_source_rgba(.84, .18, .12, k); c.set_line_width(16); rrect(c, -330, -125, 660, 230, 26); c.stroke(); text(c, 'HONEST', 0, 62, 170, '#d62f1f', 'Anton', False, alpha=k); c.restore()

def bed(dur):
    """shop-floor funk: muted guitar chanks, slap-ish bass, rimshots, 106 BPM; cuts out on 'where's the catch?'"""
    n = int(dur * SR) + SR; out = np.zeros(n); b = 60 / 106; r = np.random.default_rng(2)
    bass = [40, 0, 40, 52, 0, 43, 45, 0, 38, 0, 38, 50, 0, 45, 43, 42]; ch = [[64, 67, 71, 74], [62, 66, 69, 73]]
    for s in range(int(dur / (b / 4)) + 4):
        t0 = s * b / 4 + (.018 if s % 2 else 0); m = bass[(s // 2) % 16]
        if s % 2 == 0 and m:
            L = int(SR * .26); T = np.arange(L) / SR; place(out, lowpass(osc('saw', note(m), L), 900) * np.exp(-T * 11) * .55 + r.standard_normal(L) * np.exp(-T * 300) * .1, t0)
        if s % 16 in (2, 5, 7, 10, 13, 15):
            L = int(SR * .09); T = np.arange(L) / SR; place(out, sum(osc('pulse', note(x), L) for x in ch[(s // 32) % 2]) * np.exp(-T * 45) * .07, t0)
        place(out, hat() * (.3 if s % 4 == 2 else .12), t0)
        if s % 16 in (0, 7, 10): place(out, kick() * .6, t0)
        if s % 8 == 4: place(out, snare()[:int(SR * .12)] * .45, t0)
    i, j, e = int((M['tear'] - .9) * SR), int((M['tear'] - .7) * SR), int(M['fine'] * SR); out[i:j] *= np.linspace(1, 0, j - i); out[j:e] = 0
    return (out / np.max(np.abs(out)) * .6).astype(np.float32)

AUDIO = mixdown(tl, DUR, bed(DUR), 0.5)
if __name__ == '__main__':
    import sys
    if sys.argv[1] == 'stills': stills(draw, [0.05, M['fair'] + .6, M['i2'] + 1, M['tot'] + 1, M['tear'] + .35, M['fine'] + 1, M['nap'] + 2, M['rich'] + 1.0, M['cta'] + 1.8], sys.argv[2], scale=.3)
    else: render(draw, DUR, sys.argv[1], AUDIO)
    print(round(DUR, 2))
