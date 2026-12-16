"""Style 14: stadium sports broadcast (Bot News Network ep. 3). Hook: play-by-play commentary on a mod application.
Visual: floodlit stadium, crowd, jumbotron with the form, two contestants. Topic: applications module."""
import math, random
from core import *

A, B = 'am_fenrir', 'bm_lewis'
tl = Timeline(); tl.wait(0.1); tl.sfx('cheer', at=0, gain=.5)
tl.say("It's the mod application final, and the crowd is going wild!", A, 1.15, gap=.15); tl.mark('q1')
tl.say("Question one. Why do you want to be a mod?", B, 1.1, gap=.2); tl.mark('typing')
tl.say("He's typing. He's still typing!", A, 1.1, gap=.45); tl.mark('idk'); tl.sfx('groan', at=tl.t + .75, gain=.9)
tl.say("He wrote, I D K!", A, 1.1, gap=.2); tl.mark('rej'); tl.sfx('whistle', gain=.6)
tl.say("Oh, that is devastating.", B, 1.05, gap=.3); tl.mark('maya')
tl.say("Here comes Maya. Full sentences! And she read the rules!", A, 1.15, gap=.15); tl.mark('never')
tl.say("I have never seen that before.", B, 1.1, gap=.2); tl.mark('win'); tl.sfx('impact', gain=.6); tl.sfx('cheer', gain=1.1)
tl.say("She's in!", A, 1.0, gap=.45); tl.mark('prod')
tl.say("Applications are built into your own bot. No code needed.", B, 1.12, gap=.2); tl.mark('cta'); tl.sfx('logo', at=tl.t + .2)
tl.say("Try out free! Kyro hosting dot X Y Z!", A, 1.1, gap=.2)
DUR = tl.t + 1.4; M = tl.marks
rng = random.Random(6)
CROWD = [(x * 44 + (r % 2) * 22 + rng.uniform(-5, 5), 330 + r * 46, rng.choice(('#f4a259', '#f7e1b5', '#e4572e', '#8ecae6', '#c8553d', '#f2c14e', '#5fa8a0')), rng.uniform(0, 6.3)) for r in range(19) for x in range(-1, 26)]
CONF = [(rng.uniform(0, W), rng.uniform(0, 1.2), rng.uniform(260, 560), rng.choice(('#f2c14e', '#e4572e', '#f7e1b5', '#4ade80')), rng.uniform(0, 6)) for _ in range(120)]
BX, BY, BW, BH = 90, 372, 900, 560   # jumbotron
CREAM, ORANGE, NAVY = '#fbeccb', '#f4752b', '#0b1f2a'

def crowd(c, t, hype):
    c.set_source_rgb(*hexrgb('#12303b')); c.rectangle(0, 300, W, 900); c.fill()
    for x, y, col, p in CROWD:
        yy = y - max(0, math.sin(t * 9 + p + x * .01)) * (5 + 26 * hype)
        c.set_source_rgb(*[v * .62 for v in hexrgb(col)]); c.arc(x, yy, 15, 0, 7); c.fill(); rrect(c, x - 19, yy + 14, 38, 34, 14); c.fill()
        if hype > .5 and p > 3: c.set_line_width(9); c.move_to(x - 16, yy + 22); c.line_to(x - 24, yy - 20); c.move_to(x + 16, yy + 22); c.line_to(x + 24, yy - 20); c.stroke()

def lights(c, t):
    for x, s in ((90, 1), (990, -1)):
        g = cairo.LinearGradient(x, 290, x + s * 420, 1200); g.add_color_stop_rgba(0, 1, 1, .85, .34); g.add_color_stop_rgba(1, 1, 1, .85, 0); c.set_source(g)
        w = math.sin(t * .8 + x) * 40; c.move_to(x - 30, 300); c.line_to(x + 30, 300); c.line_to(x + s * 620 + 180 + w, 1250); c.line_to(x + s * 300 - 180 + w, 1250); c.close_path(); c.fill()

def player(c, x, y, s, col, t, mood, hair, talk=False):
    """chunky athlete, feet at y. mood: idle | sad | win"""
    hop = abs(math.sin(t * 7)) * 30 if mood == 'win' else abs(math.sin(t * 3 + x)) * 8 if mood == 'idle' else 0
    c.save(); c.translate(x, y); c.set_source_rgba(0, .12, .05, .45); c.save(); c.scale(1, .22); c.arc(0, 0, 95 * s * (1 - hop / 160), 0, 7); c.restore(); c.fill()
    c.scale(s, s); c.translate(0, -hop); c.set_line_cap(cairo.LINE_CAP_ROUND); skin = '#e0a47a' if hair == '#2b1a12' else '#8d5a3b'
    c.set_source_rgb(*hexrgb(skin)); c.set_line_width(30)
    for d in (-1, 1): c.move_to(d * 30, -90); c.line_to(d * 34, -12); c.stroke()
    c.set_source_rgb(*hexrgb('#f8fafc'))
    for d in (-1, 1): rrect(c, d * 36 - 26, -22, 54, 26, 12); c.fill()
    slump = 16 if mood == 'sad' else 0
    c.set_source_rgb(*hexrgb(skin)); c.set_line_width(28)
    for d in (-1, 1):
        c.move_to(d * 66, -205 + slump)
        if mood == 'win': c.line_to(d * 112, -320 + math.sin(t * 14 + d) * 12)
        elif mood == 'sad': c.line_to(d * 74, -100)
        else: c.line_to(d * 96, -135 + math.sin(t * 5 + d) * 8)
        c.stroke()
    c.set_source_rgb(*hexrgb(col)); rrect(c, -72, -245 + slump, 144, 170, 44); c.fill(); c.set_source_rgba(1, 1, 1, .85); c.rectangle(-72, -170 + slump, 144, 18); c.fill()
    c.save(); c.translate(0, -300 + slump * 1.8); c.rotate(.18 if mood == 'sad' else math.sin(t * 2.5) * .04)
    c.set_source_rgb(*hexrgb(hair)); c.arc(0, -10, 74, 0, 7); c.fill()
    if hair != '#2b1a12': c.arc(0, -86, 34, 0, 7); c.fill()
    c.set_source_rgb(*hexrgb(skin)); c.save(); c.translate(0, 10); c.scale(1, .95); c.arc(0, 0, 62, 0, 7); c.restore(); c.fill()
    c.set_source_rgb(*hexrgb(ORANGE if hair != '#2b1a12' else '#e11d48')); rrect(c, -68, -46, 136, 24, 10); c.fill()
    c.set_source_rgb(.1, .06, .05); c.set_line_width(8)
    for d in (-24, 24):
        if mood == 'win': c.arc(d, 12, 11, math.pi, 0); c.stroke()
        else: c.arc(d, 8, 8 if t % 2.9 > .1 else 2, 0, 7); c.fill()
    if mood == 'sad': c.arc(0, 52, 17, math.pi * 1.15, math.pi * 1.85); c.stroke()
    elif mood == 'win': c.arc(0, 30, 20, 0, math.pi); c.close_path(); c.fill()
    else: c.move_to(-12, 38); c.line_to(12, 38); c.stroke()
    c.restore(); c.restore()

def stamp(c, s, t0, t, col):
    k = prog(t, t0, .2)
    if k <= 0: return
    z = lerp(2.2, 1, ease_out(k)); c.save(); c.translate(W / 2 + 30, BY + 455); c.rotate(-.07); c.scale(z, z); font(c, 118, 'Anton', False); w = tw(c, s) + 70
    c.set_source_rgba(*hexrgb(col), k); rrect(c, -w / 2, -100, w, 150, 20); c.fill(); text(c, s, 0, 24, 118, '#ffffff', 'Anton', False, alpha=k); c.restore()

ANS = ["I'm on most evenings", "and I read the rules."]
def board(c, t):
    c.set_source_rgb(*hexrgb('#061218'))
    for x in (250, 790): c.rectangle(x, BY + BH, 44, 200); c.fill()
    rrect(c, BX - 24, BY - 24, BW + 48, BH + 48, 34); c.fill()
    c.save(); rrect(c, BX, BY, BW, BH, 18); c.clip(); c.set_source_rgb(*hexrgb('#10394a')); c.paint()
    if t < M['q1']:
        z = 1 + .03 * math.sin(t * 8); c.save(); c.translate(W / 2, BY + 250); c.scale(z, z); text(c, 'MOD', 0, 0, 210, CREAM, 'Anton', False); text(c, 'TRYOUTS', 0, 215, 210, ORANGE, 'Anton', False); c.restore()
    elif t < M['prod']:
        two = t >= M['maya']; c.set_source_rgb(*hexrgb(ORANGE)); c.rectangle(BX, BY, BW, 96); c.fill()
        text(c, 'MAYA' if two else 'xX_Shadow_Xx', BX + 40, BY + 70, 60, '#ffffff', align='left'); text(c, 'FINAL', BX + BW - 40, BY + 70, 56, NAVY, 'Anton', False, 'right')
        text(c, 'Why do you want to be a mod?', W / 2, BY + 175, 54, CREAM)
        c.set_source_rgb(*hexrgb('#f8fafc')); rrect(c, BX + 40, BY + 215, BW - 80, 300, 24); c.fill()
        if not two:
            if M['typing'] <= t < M['idk'] + .55:
                for i in range(3): c.set_source_rgb(*hexrgb('#64748b')); c.arc(W / 2 - 70 + i * 70, BY + 365 - max(0, math.sin(t * 8 - i * .8)) * 30, 22, 0, 7); c.fill()
            elif t >= M['idk'] + .55: text(c, 'idk', W / 2, BY + 318, 120 * back(prog(t, M['idk'] + .55, .25)), NAVY)
            stamp(c, 'REJECTED', M['rej'], t, '#dc2626')
        else:
            n = int(max(0, t - M['maya'] - .9) * 24)
            for i, s in enumerate(ANS): text(c, s[:max(0, n)], BX + 80, BY + 290 + i * 74, 60, NAVY, align='left'); n -= len(s)
            stamp(c, 'ACCEPTED', M['win'], t, '#16a34a')
    elif t < M['cta']:
        for i, s in enumerate(('APPLICATIONS', 'in your own bot', 'no code')):
            k = back(prog(t, M['prod'] + [0, 1.1, 2.1][i], .35))
            if k > 0: c.save(); c.translate(W / 2, BY + [225, 350, 450][i]); c.scale(k, k); text(c, s, 0, 0, [168, 78, 78][i], [ORANGE, CREAM, CREAM][i], 'Anton' if i == 0 else 'Inter', i > 0); c.restore()
    else:
        k = back(prog(t, M['cta'], .45)); c.save(); c.translate(W / 2, BY + 290); c.scale(k, k)
        text(c, 'TRY OUT FREE', 0, -90, 140, CREAM, 'Anton', False); text(c, 'kyrohosting.xyz', 0, 50, 96, ORANGE); text(c, 'free plan  ·  no code', 0, 145, 52, CREAM); c.restore()
    c.set_source_rgba(0, 0, 0, .13)
    for y in range(BY, BY + BH, 9): c.rectangle(BX, y, BW, 3)
    c.fill(); c.restore()

def draw(c, t):
    hype = max(1 - prog(t, M['q1'] - .3, .5), prog(t, M['win'], .2) * (1 - .55 * prog(t, M['prod'], .5)), prog(t, M['cta'], .3))
    shake = math.exp(-(t - M['win']) * 5) * 16 * math.sin(t * 70) if t > M['win'] else 0
    c.save(); c.translate(0, shake)
    g = cairo.LinearGradient(0, 0, 0, 400); g.add_color_stop_rgb(0, *hexrgb('#07141c')); g.add_color_stop_rgb(1, *hexrgb('#143b4a')); c.set_source(g); c.paint()
    crowd(c, t, hype)
    for x in (90, 990):
        c.set_source_rgb(*hexrgb('#061218')); rrect(c, x - 80, 285, 160, 70, 12); c.fill(); c.set_source_rgb(1, 1, .9)
        for i in range(4): c.arc(x - 54 + i * 36, 320, 14, 0, 7); c.fill()
    for i in range(9):  # mown pitch
        c.set_source_rgb(*hexrgb('#1f7a43' if i % 2 else '#2a9151')); c.move_to(lerp(-200, W + 200, i / 9), 1130); c.line_to(lerp(-200, W + 200, (i + 1) / 9), 1130); c.line_to(lerp(-900, W + 900, (i + 1) / 9), H); c.line_to(lerp(-900, W + 900, i / 9), H); c.close_path(); c.fill()
    c.set_source_rgb(*hexrgb(CREAM)); c.rectangle(-20, 1118, W + 40, 14); c.fill()
    lights(c, t); board(c, t)
    won = t >= M['win']; lost = t >= M['idk'] + .75
    if t < M['maya'] + .3: player(c, lerp(330, -260, ease_in(prog(t, M['maya'] - .5, .8))), 1372, 1.0, '#4f46e5', t, 'sad' if lost else 'idle', '#2b1a12')
    e = ease_out(prog(t, M['maya'] - .1, .7)); player(c, lerp(780, 540, e), 1372, lerp(.88, 1.0, e), '#16a34a', t, 'win' if won else 'idle', '#3a1c10')
    if won:
        for x, d, v, col, p in CONF:
            q = t - M['win'] - d
            if 0 < q < 4.5: c.save(); c.translate(x + math.sin(q * 3 + p) * 40, -40 + v * q); c.rotate(q * 4 + p); c.scale(1, math.cos(q * 7 + p)); c.set_source_rgb(*hexrgb(col)); c.rectangle(-13, -9, 26, 18); c.fill(); c.restore()
    c.restore()
    # broadcast graphics
    c.set_source_rgb(*hexrgb(ORANGE)); rrect(c, 60, 180, 165, 84, 12); c.fill(); text(c, 'BNN', 142, 244, 62, '#ffffff', 'Anton', False)
    c.set_source_rgb(*hexrgb(CREAM)); c.rectangle(225, 180, 625, 84); c.fill(); text(c, 'MOD APPLICATION FINAL', 245, 243, 58, NAVY, 'Anton', False, 'left')
    if int(t * 2) % 2 == 0: c.set_source_rgb(*hexrgb('#ef4444')); c.arc(895, 222, 15, 0, 7); c.fill()
    text(c, 'LIVE', 920, 241, 46, '#ffffff', align='left')
    c.set_source_rgb(*hexrgb(NAVY)); c.rectangle(0, 1400, W, 144); c.fill(); c.set_source_rgb(*hexrgb(ORANGE)); c.rectangle(0, 1400, W, 10); c.fill(); c.rectangle(0, 1544, W, 10); c.fill()
    ln = tl.line_at(t); captions(c, tl, t, y=1498, size=72, color=CREAM, hi='#ffb02e' if ln and ln['who'] is None else '#fff', stroke=None, per=3, max_w=860)

def bed(dur):
    """stadium brass stabs + marching snare + claps, 132 BPM; holds its breath while he types"""
    n = int(dur * SR) + SR; out = np.zeros(n); b = 60 / 132; mel = [67, 0, 67, 72, 0, 76, 74, 72, 69, 0, 69, 74, 0, 77, 76, 74]; root = [48, 53, 50, 55]
    for s in range(int(dur / (b / 4)) + 4):
        t0 = s * b / 4
        if s % 2 == 0 and mel[(s // 2) % 16]:
            L = int(SR * b * .55); T = np.arange(L) / SR; m = mel[(s // 2) % 16]; br = sum(osc('saw', note(m + d) * q, L) for d, q in ((0, 1), (0, 1.005), (-12, 1), (-5, .998)))
            place(out, lowpass(br, 2300) * np.minimum(1, T * 60) * np.exp(-T * 5) * .09, t0)
        if s % 4 == 0:
            L = int(SR * b * .8); T = np.arange(L) / SR; place(out, lowpass(osc('saw', note(root[(s // 16) % 4] - 12), L), 420) * np.exp(-T * 4) * .42, t0)
        place(out, snare()[:int(SR * .09)] * [.34, .08, .14, .1, .26, .08, .2, .16][s % 8], t0)
        if s % 8 == 0: place(out, kick() * .75, t0)
        if s % 16 in (4, 12): place(out, hat(True) * .45, t0)
    i, j = int(M['typing'] * SR), int((M['idk'] + .55) * SR); out[i:j] *= .22
    i2 = int(M['maya'] * SR); out[j:i2] *= .3
    r = np.random.default_rng(1); amb = signal.lfilter(*signal.butter(2, [350 / (SR / 2), 1500 / (SR / 2)], 'band'), r.standard_normal(n))
    return (out / np.max(np.abs(out)) * .6 + amb * .05).astype(np.float32)

AUDIO = mixdown(tl, DUR, bed(DUR), 0.45)
if __name__ == '__main__':
    import sys
    if sys.argv[1] == 'stills': stills(draw, [0.05, M['q1'] + 1.5, M['typing'] + 1, M['idk'] + 1, M['rej'] + .8, M['never'] + .6, M['win'] + .9, M['prod'] + 3, M['cta'] + 1.8], sys.argv[2], scale=.3)
    else: render(draw, DUR, sys.argv[1], AUDIO)
    print(round(DUR, 2))
