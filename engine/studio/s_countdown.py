"""Style 22 (new, Dec 24 2026): New Year's Eve countdown (Bot News Network ep. 6). Hook: live countdown,
'your server's top 5 resolutions for 2027'. Visual: night skyline with a ball dropping down a tower, giant slam-in
countdown numbers, one resolution card per number, fireworks and '2027' at midnight. Topic: New Year resolutions
(birthdays, applications, one bot with 570+ commands, blocks or code, your name on your bot)."""
import math, random
from core import *

V = 'af_nova'
tl = Timeline()
tl.wait(0.1)
tl.say("Bot News Network, live at the countdown: your server's top five resolutions for twenty twenty-seven.", V, 1.12, gap=0.15); tl.mark('keep')
tl.say("And your own bot keeps every one. Free to make, no code.", V, 1.1, gap=0.2); tl.mark('r5'); tl.sfx('impact', gain=.55)
tl.say("Number five: remember everyone's birthday. The bot announces it and hands out the role.", V, 1.12, gap=0.2); tl.mark('r4'); tl.sfx('impact', gain=.55)
tl.say("Four: stop picking mods by vibes. Staff applications, built in.", V, 1.1, gap=0.2); tl.mark('r3'); tl.sfx('impact', gain=.55)
tl.say("Three: stop juggling a bot for everything. One bot, five hundred seventy plus commands.", V, 1.12, gap=0.2); tl.mark('r2'); tl.sfx('impact', gain=.55)
tl.say("Two: finally make that custom command. Snap blocks together, or write code.", V, 1.1, gap=0.2); tl.mark('r1'); tl.sfx('impact', gain=.55)
tl.say("And number one: put your server's name on its bot. Your name, your picture.", V, 1.1, gap=0.3); tl.mark('ten'); tl.sfx('riser', at=tl.t + .2, gain=.5)
Lc = tl.say("Three... two... one...", V, 1.0, gap=0.35); tl.mark('mid'); tl.sfx('impact'); tl.sfx('cheer', at=tl.t + .05, gain=.7)
tl.say("Happy new server!", V, 1.05, gap=0.4); tl.mark('cta'); tl.sfx('logo', at=tl.t + .2)
tl.say("Make yours free at Kyro hosting dot X Y Z. Back to you.", V, 1.08, gap=0.2)
DUR = tl.t + 1.4; M = tl.marks
CNT = [w[1] for w in Lc['words']][:3]
for a in CNT: tl.sfx('blip', at=a, gain=.7)
RS = ['r5', 'r4', 'r3', 'r2', 'r1']
CARDS = {'r5': ('Remember every', 'birthday', 'BIRTHDAYS', '#db2777'),
         'r4': ('Stop picking mods', 'by vibes', 'APPLICATIONS', '#7c3aed'),
         'r3': ('One bot, not a', 'bot for everything', '570+ COMMANDS', '#0891b2'),
         'r2': ('Finally make that', 'custom command', 'BLOCKS OR CODE', '#ea580c'),
         'r1': ("Your server's name", 'on its bot', 'YOUR NAME + PICTURE', '#16a34a')}
rng = random.Random(27)
STARS = [(rng.random() * W, rng.random() * 1100, rng.uniform(1.5, 4), rng.random() * 6) for _ in range(120)]
BLD = []
x = -20
while x < W + 40:
    w = rng.uniform(70, 150); h = rng.uniform(120, 360); BLD.append((x, w, h, [(rng.random() < .55) for _ in range(40)])); x += w + rng.uniform(4, 16)
BURSTS = [(rng.uniform(150, 950), rng.uniform(380, 900), rng.uniform(0, 2.4), rng.choice(['#fde047', '#f472b6', '#60a5fa', '#34d399', '#fb923c', '#c084fc'])) for _ in range(11)]
CONF = [(rng.uniform(0, W), rng.uniform(-400, 0), rng.uniform(140, 320), rng.uniform(-3, 3), rng.choice(['#fde047', '#f472b6', '#60a5fa', '#34d399', '#ffffff'])) for _ in range(90)]
SKY_Y = 1320; POLE_X = 150

def cur(t):
    for r in reversed(RS):
        if t >= M[r]: return r
    return None

def chip(c, x, y, s, k, bg, fg='#ffffff', size=54):
    if k <= 0: return
    font(c, size); w = tw(c, s) + 50; c.save(); c.translate(x, y); c.scale(k, k)
    c.set_source_rgba(0, 0, 0, .35); rrect(c, -w / 2 + 6, -size * .95 + 8, w, size * 1.5, 20); c.fill()
    c.set_source_rgb(*hexrgb(bg)); rrect(c, -w / 2, -size * .95, w, size * 1.5, 20); c.fill(); text(c, s, 0, size * .18, size, fg); c.restore()

def icon(c, r, x, y, t):
    c.save(); c.translate(x, y)
    if r == 'r5':  # cake with a candle
        c.set_source_rgb(*hexrgb('#f9a8d4')); rrect(c, -70, -20, 140, 80, 14); c.fill()
        c.set_source_rgb(*hexrgb('#fdf2f8')); rrect(c, -70, -26, 140, 26, 12); c.fill()
        c.set_source_rgb(*hexrgb('#60a5fa')); c.rectangle(-7, -76, 14, 50); c.fill()
        c.set_source_rgb(*hexrgb('#fbbf24')); c.save(); c.translate(0, -92 + math.sin(t * 12) * 2); c.scale(1, 1.5); c.arc(0, 0, 11, 0, 7); c.restore(); c.fill()
    elif r == 'r4':  # clipboard with ticks
        c.set_source_rgb(*hexrgb('#a16207')); rrect(c, -60, -80, 120, 150, 14); c.fill()
        c.set_source_rgb(1, 1, 1); rrect(c, -46, -62, 92, 120, 8); c.fill()
        c.set_source_rgb(*hexrgb('#475569')); rrect(c, -26, -90, 52, 24, 8); c.fill()
        c.set_line_width(8); c.set_line_cap(cairo.LINE_CAP_ROUND)
        for i in range(3):
            yy = -34 + i * 34; c.set_source_rgb(*hexrgb('#16a34a')); c.move_to(-32, yy); c.line_to(-24, yy + 8); c.line_to(-10, yy - 8); c.stroke()
            c.set_source_rgb(*hexrgb('#cbd5e1')); c.move_to(2, yy); c.line_to(32, yy); c.stroke()
    elif r == 'r3':  # a stack of bots merges into one
        k = ease_io(prog(t, M['r3'] + 2.0, .8))
        for i, dx in enumerate((-60, 0, 60)):
            xx = dx * (1 - k); c.set_source_rgb(*hexrgb(['#94a3b8', '#22d3ee', '#94a3b8'][i])); rrect(c, xx - 42, -50, 84, 76, 20); c.fill()
            c.set_source_rgb(*hexrgb('#0f172a')); c.arc(xx - 16, -14, 8, 0, 7); c.fill(); c.arc(xx + 16, -14, 8, 0, 7); c.fill()
        c.set_source_rgb(*hexrgb('#22d3ee')); c.set_line_width(6); c.move_to(0, -50); c.line_to(0, -72); c.stroke(); c.arc(0, -78, 8, 0, 7); c.fill()
    elif r == 'r2':  # snapping blocks
        for i, col in enumerate(('#f97316', '#3b82f6', '#22c55e')):
            k = ease_out(prog(t, M['r2'] + .6 + i * .45, .35)); c.set_source_rgb(*hexrgb(col))
            rrect(c, -70, -78 + i * 52 - (1 - k) * 60, 140, 46, 10); c.fill()
            c.set_source_rgba(1, 1, 1, .7); rrect(c, -54, -64 + i * 52 - (1 - k) * 60, 60, 16, 6); c.fill()
    else:  # name tag
        c.set_source_rgb(*hexrgb('#dc2626')); rrect(c, -92, -62, 184, 124, 18); c.fill()
        text(c, 'HELLO', 0, -22, 34, '#ffffff', 'Anton', False)
        c.set_source_rgb(1, 1, 1); rrect(c, -78, -8, 156, 58, 8); c.fill(); text(c, 'my name is', 0, 14, 22, '#64748b'); text(c, 'YOURS', 0, 44, 30, '#0f172a', 'Anton', False)
    c.restore()

def firework(c, x, y, t0, col, t):
    q = t - t0
    if q < 0 or q > 1.8: return
    a = (1 - q / 1.8) ** 1.4
    if q < .35:  # rocket trail
        yy = lerp(SKY_Y, y, ease_out(q / .35)); c.set_source_rgba(1, .95, .7, .9); c.arc(x, yy, 7, 0, 7); c.fill(); return
    qq = q - .35; c.set_source_rgba(*hexrgb(col), a)
    for i in range(36):
        ang = i / 36 * 6.283; sp = 330 if i % 2 else 240; px = x + math.cos(ang) * sp * ease_out(min(1, qq / .9)); py = y + math.sin(ang) * sp * ease_out(min(1, qq / .9)) + 90 * qq * qq
        c.arc(px, py, 9 * a + 2, 0, 7); c.fill()

def draw(c, t):
    mid = t >= M['mid']
    g = cairo.LinearGradient(0, 0, 0, SKY_Y)
    g.add_color_stop_rgb(0, *hexrgb('#0b1026')); g.add_color_stop_rgb(.6, *hexrgb('#2a1550')); g.add_color_stop_rgb(1, *hexrgb('#6b2a6b')); c.set_source(g); c.paint()
    for x, y, r, ph in STARS: c.set_source_rgba(1, 1, 1, .35 + .35 * math.sin(t * 2 + ph)); c.arc(x, y, r, 0, 7); c.fill()
    # fireworks: a few small ones under the countdown, a full show at midnight
    if t < M['mid']:
        for i, (x, y, d, col) in enumerate(BURSTS[:3]): firework(c, x, y, 2.0 + i * 7.5 + d, col, t)
    else:
        for x, y, d, col in BURSTS: firework(c, x, y, M['mid'] + d * .6, col, t)
        for x, y, d, col in BURSTS[:5]: firework(c, x, y, M['mid'] + 2.2 + d * .5, col, t)
    # tower and the dropping ball
    c.set_source_rgb(*hexrgb('#1e1b3a')); c.rectangle(POLE_X - 10, 470, 20, SKY_Y - 470); c.fill()
    k = ease_io(prog(t, 0.2, M['mid'] - 0.2)); by = lerp(500, 1090, k)
    gl = cairo.RadialGradient(POLE_X, by, 10, POLE_X, by, 150); gl.add_color_stop_rgba(0, 1, .9, .6, .55); gl.add_color_stop_rgba(1, 1, .9, .6, 0); c.set_source(gl); c.arc(POLE_X, by, 150, 0, 7); c.fill()
    c.set_source_rgb(*hexrgb('#e0f2fe')); c.arc(POLE_X, by, 60, 0, 7); c.fill()
    for i in range(6):
        c.set_source_rgba(*hexrgb(['#60a5fa', '#f472b6', '#fde047'][i % 3]), .85)
        c.arc(POLE_X + math.cos(t * 2 + i) * 36, by + math.sin(i * 1.7) * 36, 11, 0, 7); c.fill()
    # skyline
    for x, w, h, win in BLD:
        c.set_source_rgb(*hexrgb('#120c26')); c.rectangle(x, SKY_Y - h, w, h); c.fill()
        n = 0
        for yy in range(int(SKY_Y - h + 24), SKY_Y - 20, 40):
            for xx in range(int(x + 14), int(x + w - 20), 30):
                if win[n % 40] or (mid and n % 3 == 0): c.set_source_rgba(1, .85, .45, .8); c.rectangle(xx, yy, 14, 20); c.fill()
                n += 1
    # header (hook, from frame 1)
    c.set_source_rgb(*hexrgb('#dc2626')); rrect(c, 60, 170, 150, 80, 14); c.fill(); text(c, 'BNN', 135, 230, 58, '#ffffff', 'Anton', False)
    text(c, "NEW YEAR'S COUNTDOWN", 235, 233, 64, '#ffffff', 'Anton', False, 'left')
    c.set_source_rgba(1, .2, .2, .55 + .45 * math.sin(t * 6)); c.arc(80, 310, 12, 0, 7); c.fill(); text(c, 'LIVE', 102, 324, 40, '#fecaca', 'Inter', True, 'left')
    if t < M['mid']:
        text(c, "your server's top 5", 230, 324, 50, '#fde047', align='left'); text(c, 'resolutions for 2027', 60, 392, 50, '#fde047', align='left')
    r = cur(t)
    if t < M['r5']:
        k = back(prog(t, 0.05, .35)); text(c, '5', W / 2 + 60, 830, int(420 * k) + 1, '#ffffff', 'Anton', False, alpha=.25)
        if t >= M['keep']: chip(c, W / 2 + 50, 1040, 'your own bot · free · no code', back(prog(t, M['keep'], .4)), '#dc2626', size=58)
        else: chip(c, W / 2 + 50, 1040, 'free, no-code bot maker', back(prog(t, 0.3, .4)), '#1e293b', size=54)
    elif r and t < M['ten'] + 0.0:
        pass
    if r and t < M['ten']:
        n = RS.index(r); k = prog(t, M[r], .28); s = lerp(2.6, 1, ease_out(k))
        c.save(); c.translate(W / 2 + 60, 640); c.scale(s, s); text(c, str(5 - n), 0, 150, 330, '#fde047', 'Anton', False, alpha=k); c.restore()
        a, b, lab, col = CARDS[r]; kc = back(prog(t, M[r] + .15, .4))
        c.save(); c.translate(W / 2 + 60, 1010); c.scale(kc, kc)
        c.set_source_rgba(0, 0, 0, .35); rrect(c, -414, -168, 840, 300, 34); c.fill()
        c.set_source_rgb(*hexrgb('#fffbeb')); rrect(c, -420, -176, 840, 300, 34); c.fill()
        text(c, a, 90, -78, 54, '#0f172a'); text(c, b, 90, -10, 54, '#0f172a')
        chip(c, 90, 86, lab, 1, col, size=44)
        icon(c, r, -290, -20, t)
        c.restore()
    if M['ten'] <= t < M['mid']:  # 3, 2, 1 slams over everything
        for i, a in enumerate(CNT):
            nxt = CNT[i + 1] if i + 1 < len(CNT) else M['mid']
            if a <= t < nxt:
                k = prog(t, a, .25); c.save(); c.translate(W / 2 + 60, 760); s = lerp(3, 1, ease_out(k)); c.scale(s, s)
                c.set_source_rgba(.04, .02, .12, .75 * k); c.arc(0, -10, 230, 0, 7); c.fill()
                text(c, str(3 - i), 0, 120, 360, '#ffffff', 'Anton', False, alpha=k); c.restore()
    if mid:
        if t < M['cta'] + .2:
            k = elastic(prog(t, M['mid'], .7)); c.save(); c.translate(W / 2 + 40, 760); c.scale(k, k)
            text(c, '2027', 0, 110, 330, '#fde047', 'Anton', False); text(c, 'HAPPY NEW SERVER', 0, 230, 78, '#ffffff', 'Anton', False); c.restore()
        for x, y0, v, sw, col in CONF:
            q = t - M['mid']; yy = y0 + v * q * 1.6
            if yy < SKY_Y: c.save(); c.translate(x + math.sin(q * 3 + sw) * 40, yy); c.rotate(q * sw); c.set_source_rgb(*hexrgb(col)); c.rectangle(-9, -5, 18, 10); c.fill(); c.restore()
    if t >= M['cta']:
        k = back(prog(t, M['cta'], .5)); c.save(); c.translate(W / 2, 980); c.scale(k, k)
        c.set_source_rgb(*hexrgb('#fffbeb')); rrect(c, -470, -150, 940, 390, 40); c.fill()
        text(c, 'Make your own bot', 0, -40, 72, '#0f172a'); text(c, 'kyrohosting.xyz', 0, 80, 102, '#dc2626'); text(c, 'free plan  ·  no code  ·  $5 credit', 0, 170, 44, '#334155'); c.restore()
    # captions strip, then ticker
    c.set_source_rgb(*hexrgb('#f8fafc')); c.rectangle(0, SKY_Y, W, 150); c.fill(); c.set_source_rgb(*hexrgb('#dc2626')); c.rectangle(0, SKY_Y, W, 10); c.fill()
    captions(c, tl, t, y=SKY_Y + 100, size=64, color='#0f172a', hi='#dc2626', stroke=None, per=4, max_w=880)
    c.set_source_rgb(*hexrgb('#0b1b3a')); c.rectangle(0, 1470, W, 74); c.fill()
    s = 'lurker vows to say hi in 2027   |   #general resolution: fewer reposts   |   mods plan to sleep for once   |   '
    font(c, 40, bold=False); w = tw(c, s); x = -(t * 170) % w - w
    text(c, s * 3, x, 1521, 40, '#e2e8f0', bold=False, align='left')
    c.set_source_rgb(*hexrgb('#081226')); c.rectangle(0, 1544, W, H); c.fill()

def bed(dur):
    """party countdown synth-pop, 128 BPM: four-on-the-floor, claps, saw stabs, octave bass; drops out before midnight"""
    n = int(dur * SR) + SR; out = np.zeros(n); b = 60 / 128
    ch = [[57, 60, 64], [53, 57, 60], [60, 64, 67], [55, 59, 62]]
    for s in range(int(dur / (b / 2)) + 2):
        t0 = s * b / 2; k = ch[(s // 8) % 4]; L = int(SR * b * .45); T = np.arange(L) / SR
        if s % 2 == 0: place(out, kick() * .55, t0)
        if s % 4 == 2: place(out, snare()[:int(SR * .1)] * .4, t0)
        place(out, hat(s % 2 == 1) * (.22 if s % 2 else .1), t0)
        place(out, lowpass(osc('saw', note(k[0] - 24 + (12 if s % 2 else 0)), L), 700) * np.exp(-T * 6) * .32, t0)
        if s % 8 in (1, 4, 6): place(out, lowpass(sum(osc('saw', note(m), L) for m in k), 2600) * np.exp(-T * 9) * .06, t0)
        if s % 4 == 3: place(out, np.sin(2 * np.pi * note(k[2] + 24) * T) * np.exp(-T * 10) * .1, t0)
    i, e = int((M['mid'] - .4) * SR), int(M['mid'] * SR); out[i:e] *= np.linspace(1, 0, e - i) ** 3
    return (out / np.max(np.abs(out)) * .6).astype(np.float32)

AUDIO = mixdown(tl, DUR, bed(DUR), 0.45)
if __name__ == '__main__':
    import sys
    if sys.argv[1] == 'stills': stills(draw, [0.05, 2.5, M['keep'] + 1.2, M['r5'] + 2, M['r4'] + 2, M['r3'] + 2.8, M['r2'] + 2, M['r1'] + 2, CNT[1] + .1, M['mid'] + 1, M['cta'] + 1.8], sys.argv[2], scale=.25)
    else: render(draw, DUR, sys.argv[1], AUDIO)
    print(round(DUR, 2))
