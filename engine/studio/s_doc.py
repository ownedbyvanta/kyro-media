"""Style 11: sunset nature documentary. Hook: format parody ('the new member, in the wild').
Visual: layered savanna silhouettes, a shy fuzzy newcomer, a glowing burrow bot. Topic: welcome journeys."""
import math, random
from core import *

V = 'bm_george'
tl = Timeline()
tl.wait(0.1)
tl.say("The new member, in the wild.", V, 1.0, gap=0.2)
tl.say("It approaches the herd, and attempts its very first message.", V, 1.02, gap=0.1); tl.mark('hi'); tl.sfx('pop')
tl.wait(0.5); tl.mark('silence')
tl.wait(0.9)
tl.say("Nothing.", V, 0.92, gap=0.35); tl.mark('leave'); tl.sfx('whoosh', gain=0.6)
tl.say("Moments later, it's gone. Nature is cruel.", V, 1.0, gap=0.3); tl.mark('but')
tl.say("But in this server, something stirs.", V, 1.0, gap=0.1); tl.mark('bot'); tl.sfx('shield', gain=0.7)
tl.say("A welcome bot. It greets every newcomer, and shows them the way.", V, 1.02, gap=0.2); tl.mark('stay'); tl.sfx('ping', gain=0.6)
tl.say("This one is staying. For the memes.", V, 1.0, gap=0.3); tl.mark('cta'); tl.sfx('logo', at=tl.t + 0.2)
tl.say("Make your own bot, free. Kyro hosting dot X Y Z.", V, 1.03, gap=0.2)
DUR = tl.t + 1.5; M = tl.marks
GY = 1180  # ground line
rng = random.Random(8)
GRASS = [(rng.uniform(-20, W + 20), rng.uniform(60, 190), rng.uniform(-30, 30), rng.random()) for _ in range(230)]
BIRDS = [(rng.uniform(0, 900), rng.uniform(430, 620), rng.uniform(.6, 1.2)) for _ in range(6)]

def hills(c, col, base, amp, f, off):
    c.set_source_rgb(*hexrgb(col)); c.move_to(0, H); c.line_to(0, base)
    for x in range(0, W + 21, 20): c.line_to(x, base + amp * math.sin((x + off) * f) + amp * .5 * math.sin((x + off) * f * 2.3 + 1))
    c.line_to(W, H); c.close_path(); c.fill()

def acacia(c, x, y, s, col):
    c.set_source_rgb(*hexrgb(col)); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.set_line_width(20 * s); c.move_to(x, y); c.curve_to(x - 10 * s, y - 90 * s, x + 20 * s, y - 140 * s, x - 10 * s, y - 230 * s); c.stroke()
    c.set_line_width(11 * s)
    for dx in (-120, -50, 60, 130): c.move_to(x + 3 * s, y - 130 * s); c.line_to(x + dx * s, y - 250 * s); c.stroke()
    for dx, dy, r in ((-110, -255, 110), (30, -290, 150), (130, -250, 100)):
        c.save(); c.translate(x + dx * s, y + dy * s); c.scale(1, .3); c.arc(0, 0, r * s, 0, 7); c.restore(); c.fill()

def critter(c, x, y, s, body, t, seed=0, mood='calm', look=0.0, walk=0.0):
    """round fuzzy animal with big eyes; y is the ground under its feet"""
    hop = abs(math.sin(t * 9 + seed)) * 16 * walk
    c.save(); c.translate(x, y - hop * s); c.scale(s, s)
    c.set_source_rgba(0, 0, 0, .25); c.save(); c.translate(0, 4 + hop); c.scale(1, .16); c.arc(0, 0, 78, 0, 7); c.restore(); c.fill()
    c.set_source_rgb(*[k * .7 for k in hexrgb(body)]); c.set_line_width(20); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for i, lx in enumerate((-34, 34)):
        sw = math.sin(t * 18 + seed + i * math.pi) * 16 * walk; c.move_to(lx, -40); c.line_to(lx + sw, -4); c.stroke()
    c.set_source_rgb(*hexrgb(body))
    for sx in (-1, 1):  # ears
        c.save(); c.translate(sx * 48, -172); c.rotate(sx * (.35 if mood != 'sad' else 1.2)); c.scale(.5, 1); c.arc(0, 0, 46, 0, 7); c.restore(); c.fill()
    n = 26  # fuzzy outline
    for i in range(n * 2):
        a = i / (n * 2) * 6.2832; r = (92 if i % 2 else 81) + 2 * math.sin(t * 5 + i + seed)
        (c.move_to if i == 0 else c.line_to)(math.cos(a) * r, -100 + math.sin(a) * r * .96)
    c.close_path(); c.fill()
    blink = .12 if (t * .7 + seed) % 2.3 < .08 else 1
    for sx in (-1, 1):
        c.set_source_rgb(1, 1, 1); c.save(); c.translate(sx * 33, -115); c.scale(1, blink); c.arc(0, 0, 25, 0, 7); c.restore(); c.fill()
        c.set_source_rgb(.08, .05, .1); c.save(); c.translate(sx * 33 + look * 10, -113 + (6 if mood == 'sad' else 0)); c.scale(1, blink); c.arc(0, 0, 13, 0, 7); c.restore(); c.fill()
    c.set_source_rgb(.08, .05, .1); c.set_line_width(6)
    if mood == 'happy': c.arc(0, -76, 18, .1, math.pi - .1)
    elif mood == 'sad': c.arc(0, -54, 14, math.pi + .3, -.3)
    else: c.move_to(-9, -70); c.line_to(9, -70)
    c.stroke(); c.restore()

def bubble(c, x, y, s, k, size=56, bg='#ffffff', fg='#1f1235'):
    if k <= 0: return
    font(c, size); w = tw(c, s) + 64; h = size * 1.75
    c.save(); c.translate(x, y); c.scale(k, k)
    c.set_source_rgb(*hexrgb(bg)); rrect(c, -w / 2, -h, w, h, 30); c.fill()
    c.move_to(-16, -3); c.line_to(18, -3); c.line_to(0, 24); c.close_path(); c.fill()
    text(c, s, 0, -h / 2 + size * .36, size, fg); c.restore()

def bot(c, x, y, s, t):
    g = cairo.RadialGradient(x, y - 110 * s, 10, x, y - 110 * s, 330 * s); g.add_color_stop_rgba(0, .3, .9, 1, .6); g.add_color_stop_rgba(1, .3, .9, 1, 0); c.set_source(g); c.arc(x, y - 110 * s, 330 * s, 0, 7); c.fill()
    c.save(); c.translate(x, y + 6 * math.sin(t * 3)); c.scale(s, s)
    c.set_source_rgb(*hexrgb('#0e7490')); c.set_line_width(8); c.move_to(0, -210); c.line_to(0, -250); c.stroke()
    c.set_source_rgb(*hexrgb('#fde047')); c.arc(0, -258, 14, 0, 7); c.fill()
    c.set_source_rgb(*hexrgb('#22d3ee')); rrect(c, -100, -212, 200, 190, 60); c.fill()
    c.set_source_rgb(*hexrgb('#083344')); rrect(c, -78, -180, 156, 104, 40); c.fill()
    c.set_source_rgb(*hexrgb('#a5f3fc'))
    for sx in (-34, 34): c.arc(sx, -130, 14, 0, 7); c.fill()
    c.set_line_width(7); c.arc(0, -116, 16, .3, math.pi - .3); c.set_source_rgb(*hexrgb('#a5f3fc')); c.stroke()
    a = math.sin(t * 9) * .4  # waving arm
    c.set_source_rgb(*hexrgb('#22d3ee')); c.set_line_width(24); c.set_line_cap(cairo.LINE_CAP_ROUND); c.move_to(-98, -100); c.line_to(-155, -165 + a * 50); c.stroke(); c.restore()

def lower_third(c, a, title, sub):
    if a <= 0: return
    x = lerp(-900, 70, ease_out(a))
    font(c, 60); w = max(tw(c, title), 420) + 70
    c.set_source_rgba(.08, .03, .12, .82); c.rectangle(x, 400, w, 150); c.fill()
    c.set_source_rgb(*hexrgb('#fbbf24')); c.rectangle(x, 400, 12, 150); c.fill()
    text(c, title, x + 38, 468, 60, '#ffffff', align='left'); text(c, sub, x + 38, 522, 36, '#fcd34d', bold=False, align='left')

def draw(c, t):
    cool = ease_io(prog(t, M['leave'], 1.4)) * (1 - ease_io(prog(t, M['bot'], 1.2)))
    def mix(a, b): return [lerp(p, q, cool) for p, q in zip(hexrgb(a), hexrgb(b))]
    g = cairo.LinearGradient(0, 0, 0, GY)
    for o, a, b in ((0, '#4c1d6b', '#141433'), (.45, '#d9455f', '#3b2a5c'), (.8, '#fb923c', '#705070'), (1, '#fde68a', '#9a7080')): g.add_color_stop_rgb(o, *mix(a, b))
    c.set_source(g); c.paint()
    push = 1.06 + .05 * math.sin(t * .25)
    c.save(); c.translate(W / 2, 1000); c.scale(push, push); c.translate(-W / 2, -1000)
    c.set_source_rgba(*mix('#fff1b8', '#d8c8e0'), .25); c.arc(700, 900 + t * 3, 260, 0, 7); c.fill()
    c.set_source_rgb(*mix('#ffe08a', '#d8c8e0')); c.arc(700, 900 + t * 3, 205, 0, 7); c.fill()
    c.set_source_rgb(.15, .05, .2); c.set_line_width(5)
    for x, y, s in BIRDS:
        bx = (x + t * 45 * s) % (W + 100) - 50; f = math.sin(t * 8 + x) * 12 * s
        c.move_to(bx - 24 * s, y - f); c.line_to(bx, y); c.line_to(bx + 24 * s, y - f); c.stroke()
    hills(c, '#a3364f' if cool < .5 else '#4b3358', 1030, 28, .006, t * 8)
    hills(c, '#6d2248' if cool < .5 else '#37264c', 1090, 22, .009, 300 + t * 14)
    acacia(c, 160, 1130, 1.05, '#3b1136'); acacia(c, 960, 1110, .6, '#54193f')
    hills(c, '#2a0d2e', GY - 30, 8, .012, 0)
    c.set_source_rgb(*hexrgb('#1d0922')); c.rectangle(0, GY + 100, W, H); c.fill()

    # the herd: regulars ignoring the newcomer, until the bot turns up
    turn = t >= M['stay']
    for i, (x, s, col) in enumerate(((730, .78, '#8b5cf6'), (850, .95, '#ec4899'), (968, .72, '#f97316'))):
        critter(c, x, GY + 12 * i, s, col, t, seed=i * 2.1, mood='happy' if turn else 'calm', look=-1 if turn else 1)
    # newcomer
    if t < M['leave']:
        k = ease_io(prog(t, 0, 3.2)); x = lerp(230, 400, k)
        critter(c, x, GY + 60, 1.45, '#fcd34d', t, 5, 'sad' if t > M['silence'] + .5 else 'calm', 1, 1 if .0 < t < 3.2 else 0)
        bubble(c, x + 20, GY - 250, 'hi', back(prog(t, M['hi'], .35)) if t >= M['hi'] else 0, 84)
        if t > M['silence']:  # tumbleweed rolls through the silence
            kk = prog(t, M['silence'], M['leave'] - M['silence'] + .2); tx = lerp(1150, -120, kk); ty = GY + 40 - abs(math.sin(kk * 14)) * 70
            c.save(); c.translate(tx, ty); c.rotate(-kk * 16); c.set_source_rgb(*hexrgb('#c08457')); c.set_line_width(6)
            for i in range(9): c.save(); c.rotate(i * .7); c.scale(1, .45 + .06 * i); c.arc(0, 0, 58, 0, 7); c.restore(); c.stroke()
            c.restore()
    elif t < M['but']:
        k = ease_in(prog(t, M['leave'], 1.1)); critter(c, lerp(400, -220, k), GY + 60, 1.45, '#fcd34d', t, 5, 'sad', -1, 1)
        a = back(prog(t, M['leave'] + .9, .35))
        if a > 0: bubble(c, 400, GY - 60, 'left the server', a, 52, '#ef4444', '#ffffff')
    else:
        k = ease_io(prog(t, M['bot'] - .3, 2.0)); x = lerp(-200, 260, k)
        critter(c, x, GY + 70, 1.35, '#86efac', t, 3, 'happy' if t > M['bot'] + 2 else 'calm', 1, 1 if k < 1 else (.8 if turn else 0))
        pop = back(prog(t, M['bot'] - .15, .6))
        c.set_source_rgb(*hexrgb('#120516')); c.save(); c.translate(560, GY + 72); c.scale(1, .2); c.arc(0, 0, 150, 0, 7); c.restore(); c.fill()
        if t < M['bot']:  # two glowing eyes in the burrow
            for sx in (-26, 26): c.set_source_rgba(.65, .95, 1, ease_out(prog(t, M['but'] + .2, .6))); c.arc(560 + sx, GY + 66, 9, 0, 7); c.fill()
        if pop > 0:
            c.save(); c.rectangle(0, 0, W, GY + 78); c.clip(); bot(c, 560, GY + 80 + 330 * (1 - pop), 1.15, t); c.restore()
        if M['bot'] + 1.5 < t < M['stay']: bubble(c, 520, GY - 290, 'welcome! start here', back(prog(t, M['bot'] + 1.5, .35)), 60)
        if M['stay'] <= t < M['cta']: bubble(c, 300, GY - 190, 'lol', back(prog(t, M['stay'] + .7, .3)), 76)
    c.restore()
    for x, h, b, p in GRASS:  # foreground grass sways in front of everything
        sway = math.sin(t * 1.6 + x * .01 + p) * 14
        c.move_to(x - 7, GY + 250); c.curve_to(x, GY + 250 - h * .5, x + b * .5 + sway * .5, GY + 250 - h * .8, x + b + sway, GY + 250 - h); c.line_to(x + 9, GY + 250); c.close_path()
        c.set_source_rgb(*hexrgb('#120516')); c.fill()
    c.set_source_rgb(*hexrgb('#120516')); c.rectangle(0, GY + 245, W, H); c.fill()

    if t < M['hi'] + .3:  # hook, on screen from frame 1
        a = 1 - prog(t, M['hi'], .3)
        text(c, 'THE NEW MEMBER', W / 2, 270, 118, '#ffffff', 'Anton', False, alpha=a); text(c, 'in the wild', W / 2, 350, 62, '#fde68a', alpha=a)
    elif t < M['leave']: lower_third(c, prog(t, M['hi'] + .4, .5), 'New member', 'natural habitat: #general')
    if M['bot'] + .3 < t < M['cta']: lower_third(c, prog(t, M['bot'] + .3, .5), 'Welcome bot', 'lives in: your server')
    if t >= M['cta']:
        k = back(prog(t, M['cta'] + .1, .5)); c.save(); c.translate(W / 2, 430); c.scale(k, k)
        text(c, 'Nobody joins to silence', 0, -90, 66, '#ffffff'); text(c, 'kyrohosting.xyz', 0, 20, 104, '#fde68a')
        text(c, 'free plan  ·  no code', 0, 90, 44, '#ffffff'); c.restore()
    else: captions(c, tl, t, y=1520, size=68, hi='#fbbf24', per=3, max_w=800)

def bed(dur):
    """kalimba + shaker + low hum, 92 BPM; goes quiet for the silence joke"""
    n = int(dur * SR) + SR; out = np.zeros(n); b = 60 / 92
    mel = [69, 72, 76, 79, 76, 72, 74, 67, 65, 69, 72, 76, 74, 72, 67, 64]
    for s in range(int(dur / (b / 2)) + 2):
        L = int(SR * .9); T = np.arange(L) / SR; f = note(mel[s % 16])
        if s % 8 != 5: place(out, (np.sin(2 * np.pi * f * T) + .3 * np.sin(2 * np.pi * 5.4 * f * T) * np.exp(-T * 30)) * np.exp(-T * 6) * .2, s * b / 2)
        place(out, hat() * (.22 if s % 2 else .1), s * b / 2)
        if s % 8 in (0, 5): place(out, kick() * .4, s * b / 2)
        if s % 8 == 0:
            L2 = int(SR * b * 4); r = note([45, 41, 48, 43][(s // 8) % 4]); place(out, lowpass(osc('saw', r, L2), 320) * _e(L2) * .12, s * b / 2)
    i, j = int((M['silence'] - .1) * SR), int(M['leave'] * SR); out[i:j] *= np.linspace(1, 0, j - i) ** 6
    out[j:int(M['but'] * SR)] *= .45
    return (out / np.max(np.abs(out)) * .6).astype(np.float32)
def _e(n): t = np.arange(n) / n; return np.minimum(1, t * 12) * np.minimum(1, (1 - t) * 8)

AUDIO = mixdown(tl, DUR, bed(DUR), 0.5)
if __name__ == '__main__':
    import sys
    if sys.argv[1] == 'stills': stills(draw, [0.05, 2, M['hi'] + .6, M['silence'] + 1.0, M['leave'] + 1.6, M['but'] + 1, M['bot'] + 2.6, M['stay'] + 1.2, M['cta'] + 1.5], sys.argv[2], scale=.25)
    else: render(draw, DUR, sys.argv[1], AUDIO)
    print(round(DUR, 2))
