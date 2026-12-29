"""Style 14b: stadium sports broadcast, take 2 (Bot News Network ep. 5). Hook: live play-by-play as a server chases
bot rewards (20+ people, 100+ commands in a day = free Pro tomorrow). Visual: floodlit stadium, jumbotron scoreboard
with two counters ticking up, confetti at 100. Topic: bot rewards (fact kyro_bot_rewards)."""
import math, random
from core import *

A, B = 'am_fenrir', 'bm_lewis'
tl = Timeline(); tl.wait(0.1); tl.sfx('cheer', at=0, gain=.5)
tl.say("Live from your Discord server: it's the free Pro challenge!", A, 1.15, gap=.15); tl.mark('rule')
tl.say("Twenty people use the bot, a hundred commands, one day.", B, 1.1, gap=.15); tl.mark('plays')
tl.say("Wordle! Trivia! Giveaway entries flying in!", A, 1.15, gap=.2); tl.mark('count')
tl.say("Ninety eight. Ninety nine.", B, 0.95, gap=.45); tl.mark('hit'); tl.sfx('whistle', gain=.6); tl.sfx('impact', gain=.6); tl.sfx('cheer', gain=1.1)
tl.say("It's a hundred!", A, 1.05, gap=.3); tl.mark('pro')
tl.say("That earns the owner Pro, free, the next day.", B, 1.1, gap=.25); tl.mark('prod')
tl.say("Your own bot. Free to start, no code.", A, 1.1, gap=.2); tl.mark('cta'); tl.sfx('logo', at=tl.t + .2)
tl.say("Make yours! Kyro hosting dot X Y Z!", A, 1.1, gap=.2)
DUR = tl.t + 1.4; M = tl.marks
rng = random.Random(6)
CROWD = [(x * 44 + (r % 2) * 22 + rng.uniform(-5, 5), 330 + r * 46, rng.choice(('#f4a259', '#f7e1b5', '#e4572e', '#8ecae6', '#c8553d', '#f2c14e', '#5fa8a0')), rng.uniform(0, 6.3)) for r in range(19) for x in range(-1, 26)]
CONF = [(rng.uniform(0, W), rng.uniform(0, 1.2), rng.uniform(260, 560), rng.choice(('#f2c14e', '#e4572e', '#f7e1b5', '#4ade80')), rng.uniform(0, 6)) for _ in range(120)]
BX, BY, BW, BH = 90, 372, 900, 600   # jumbotron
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

def stamp(c, s, t0, t, col):
    k = prog(t, t0, .2)
    if k <= 0: return
    font(c, 118, 'Anton', False); w = tw(c, s) + 70; z = lerp(2.2, 1, ease_out(k)) * min(1, (BW - 60) / w); c.save(); c.translate(W / 2, BY + 520); c.rotate(-.05); c.scale(z, z)
    c.set_source_rgba(*hexrgb(col), k); rrect(c, -w / 2, -100, w, 150, 20); c.fill(); text(c, s, 0, 24, 118, '#ffffff', 'Anton', False, alpha=k); c.restore()


def counts(t):
    """players, commands shown on the scoreboard"""
    if t < M['plays']: return 3, 12
    k = ease_io(prog(t, M['plays'], M['count'] - M['plays']))
    p, n = int(lerp(3, 20, k)), int(lerp(12, 97, k))
    if t >= M['count']:
        ln = tl.lines[3]; ws = ln['words']
        n = 97 + sum(1 for w, a, b in ws if t >= a and w.lower().startswith('eight')) + 2 * sum(1 for w, a, b in ws if t >= a and w.lower().startswith('nine') and w.lower() != 'ninety')
        n = min(n, 99)
    if t >= M['hit']: n = 100
    return p, n

def meter(c, label, v, goal, y, t):
    done = v >= goal; col = '#4ade80' if done else ORANGE
    text(c, label, BX + 50, y, 52, CREAM, 'Anton', False, 'left')
    pulse = 1 + (.12 * math.exp(-(t % 0.25) * 12) if not done and M['plays'] <= t < M['hit'] else 0)
    c.save(); c.translate(BX + BW - 50, y); c.scale(pulse, pulse); text(c, f'{v}/{goal}', 0, 0, 76, col, 'Anton', False, 'right'); c.restore()
    c.set_source_rgba(1, 1, 1, .15); rrect(c, BX + 50, y + 26, BW - 100, 40, 20); c.fill()
    c.set_source_rgb(*hexrgb(col)); rrect(c, BX + 50, y + 26, max(40, (BW - 100) * min(1, v / goal)), 40, 20); c.fill()
    if done: text(c, '\u2713', BX + BW - 75, y + 60, 40, NAVY)

def board(c, t):
    c.set_source_rgb(*hexrgb('#061218'))
    for x in (250, 790): c.rectangle(x, BY + BH, 44, 160); c.fill()
    rrect(c, BX - 24, BY - 24, BW + 48, BH + 48, 34); c.fill()
    c.save(); rrect(c, BX, BY, BW, BH, 18); c.clip(); c.set_source_rgb(*hexrgb('#10394a')); c.paint()
    if t < M['prod']:
        c.set_source_rgb(*hexrgb(ORANGE)); c.rectangle(BX, BY, BW, 110); c.fill()
        text(c, 'FREE PRO CHALLENGE', W / 2, BY + 84, 80, '#ffffff', 'Anton', False)
        p, n = counts(t)
        meter(c, 'PEOPLE USING THE BOT', p, 20, BY + 205, t)
        meter(c, 'COMMANDS TODAY', n, 100, BY + 345, t)
        if t < M['hit']:
            text(c, 'in one day', W / 2, BY + 520, 56, CREAM, bold=False)
        else:
            stamp(c, 'FREE PRO TOMORROW', M['hit'] + .1, t, '#16a34a')
    elif t < M['cta']:
        for i, s in enumerate(('YOUR OWN BOT', 'free to start', 'no code')):
            k = back(prog(t, M['prod'] + [0, .8, 1.5][i], .35))
            if k > 0: c.save(); c.translate(W / 2, BY + [235, 370, 480][i]); c.scale(k, k); text(c, s, 0, 0, [150, 84, 84][i], [ORANGE, CREAM, CREAM][i], 'Anton' if i == 0 else 'Inter', i > 0); c.restore()
    else:
        k = back(prog(t, M['cta'], .45)); c.save(); c.translate(W / 2, BY + 300); c.scale(k, k)
        text(c, 'MAKE YOURS', 0, -90, 140, CREAM, 'Anton', False); text(c, 'kyrohosting.xyz', 0, 50, 96, ORANGE); text(c, 'free plan  \u00b7  no code', 0, 145, 52, CREAM); c.restore()
    c.set_source_rgba(0, 0, 0, .13)
    for y in range(BY, BY + BH, 9): c.rectangle(BX, y, BW, 3)
    c.fill(); c.restore()

def draw(c, t):
    hype = max(.25 + .5 * prog(t, M['plays'], 1) * (1 - prog(t, M['count'], .3)), prog(t, M['hit'], .2) * (1 - .55 * prog(t, M['prod'], .5)), prog(t, M['cta'], .3), 1 - prog(t, M['rule'] - .3, .5))
    shake = math.exp(-(t - M['hit']) * 5) * 16 * math.sin(t * 70) if t > M['hit'] else 0
    c.save(); c.translate(0, shake)
    g = cairo.LinearGradient(0, 0, 0, 400); g.add_color_stop_rgb(0, *hexrgb('#07141c')); g.add_color_stop_rgb(1, *hexrgb('#143b4a')); c.set_source(g); c.paint()
    crowd(c, t, hype)
    for x in (90, 990):
        c.set_source_rgb(*hexrgb('#061218')); rrect(c, x - 80, 285, 160, 70, 12); c.fill(); c.set_source_rgb(1, 1, .9)
        for i in range(4): c.arc(x - 54 + i * 36, 320, 14, 0, 7); c.fill()
    for i in range(9):
        c.set_source_rgb(*hexrgb('#1f7a43' if i % 2 else '#2a9151')); c.move_to(lerp(-200, W + 200, i / 9), 1130); c.line_to(lerp(-200, W + 200, (i + 1) / 9), 1130); c.line_to(lerp(-900, W + 900, (i + 1) / 9), H); c.line_to(lerp(-900, W + 900, i / 9), H); c.close_path(); c.fill()
    c.set_source_rgb(*hexrgb(CREAM)); c.rectangle(-20, 1118, W + 40, 14); c.fill()
    lights(c, t); board(c, t)
    if t >= M['hit']:
        for x, d, v, col, p in CONF:
            q = t - M['hit'] - d
            if 0 < q < 4.5: c.save(); c.translate(x + math.sin(q * 3 + p) * 40, -40 + v * q); c.rotate(q * 4 + p); c.scale(1, math.cos(q * 7 + p)); c.set_source_rgb(*hexrgb(col)); c.rectangle(-13, -9, 26, 18); c.fill(); c.restore()
    c.restore()
    c.set_source_rgb(*hexrgb(ORANGE)); rrect(c, 60, 180, 165, 84, 12); c.fill(); text(c, 'BNN', 142, 244, 62, '#ffffff', 'Anton', False)
    c.set_source_rgb(*hexrgb(CREAM)); c.rectangle(225, 180, 625, 84); c.fill()
    text(c, 'KYRO: FREE, NO-CODE', 245, 220, 36, NAVY, 'Anton', False, 'left'); text(c, 'DISCORD BOT MAKER', 245, 256, 36, ORANGE, 'Anton', False, 'left')
    if int(t * 2) % 2 == 0: c.set_source_rgb(*hexrgb('#ef4444')); c.arc(895, 222, 15, 0, 7); c.fill()
    text(c, 'LIVE', 920, 241, 46, '#ffffff', align='left')
    c.set_source_rgb(*hexrgb(NAVY)); c.rectangle(0, 1400, W, 144); c.fill(); c.set_source_rgb(*hexrgb(ORANGE)); c.rectangle(0, 1400, W, 10); c.fill(); c.rectangle(0, 1544, W, 10); c.fill()
    captions(c, tl, t, y=1498, size=72, color=CREAM, hi='#ffb02e', stroke=None, per=3, max_w=860)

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
    i, j = int(M['count'] * SR), int(M['hit'] * SR); out[i:j] *= .25; out[j - int(.35 * SR):j] *= 0
    r = np.random.default_rng(1); amb = signal.lfilter(*signal.butter(2, [350 / (SR / 2), 1500 / (SR / 2)], 'band'), r.standard_normal(n))
    return (out / np.max(np.abs(out)) * .6 + amb * .05).astype(np.float32)

AUDIO = mixdown(tl, DUR, bed(DUR), 0.45)
if __name__ == '__main__':
    import sys
    if sys.argv[1] == 'stills': stills(draw, [0.05, 2.0, 4.5, M['plays'] + 1.5, M['count'] + 1, M['hit'] + .9, M['pro'] + 1, M['prod'] + 2.2, M['cta'] + 1.8], sys.argv[2], scale=.3)
    else: render(draw, DUR, sys.argv[1], AUDIO)
    print(round(DUR, 2))
