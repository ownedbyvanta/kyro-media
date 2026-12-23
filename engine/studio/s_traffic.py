"""Style 20 (new, Dec 23 2026): helicopter traffic report (Bot News Network ep. 5). Hook: live news parody,
'Christmas morning and your server is in total gridlock'. Visual: overhead chopper-cam over a city map whose roads are
channels, viewfinder overlay, cars stuck in traffic, a robot traffic cop. Topic: Christmas rush, levels, streaks, economy."""
import math, random
from core import *

V = 'am_michael'
tl = Timeline()
tl.wait(0.1)
tl.say("Live from the chopper: Christmas morning, and your server's gridlocked.", V, 1.1, gap=0.15); tl.mark('bot')
tl.say("Good news: your own bot's on traffic duty. Free to make, no code.", V, 1.08, gap=0.2); tl.mark('lv'); tl.sfx('whistle', at=tl.t - .3, gain=.5)
Llv = tl.say("Pileup on general: everyone's showing off gifts. Levels turns it all into X P.", V, 1.1, gap=0.2); tl.mark('st')
tl.say("Streak Avenue: cousins saving their streaks from the dinner table.", V, 1.1, gap=0.2); tl.mark('ec')
tl.say("The economy exit? Backed up. Everyone's rich in server cash.", V, 1.1, gap=0.3); tl.mark('pay'); tl.sfx('riser', at=tl.t - .5, gain=.5)
tl.say("Five hundred seventy plus commands, one bot with your name, and every mod still asleep.", V, 1.08, gap=0.25); tl.mark('cta'); tl.sfx('logo', at=tl.t + .2)
tl.say("Make yours free at Kyro hosting dot X Y Z. Back to you.", V, 1.08, gap=0.2)
DUR = tl.t + 1.4; M = tl.marks
LV_AT = [w[1] for w in Llv['words'] if w[0].startswith('Levels')][0]
tl.sfx('ding', at=LV_AT); tl.sfx('pop', at=M['st'] + .6, gain=.7); tl.sfx('coin', at=M['ec'] + 1.2, gain=.7); tl.sfx('impact', at=M['pay'] + .1, gain=.6)

ASPH, LINE, BLOCK, GRASS = '#2b2f36', '#f8fafc', '#cbd5e1', '#86c27a'
CARS = ['#ef4444', '#f59e0b', '#3b82f6', '#10b981', '#a855f7', '#ec4899', '#f97316', '#14b8a6', '#eab308']
rng = random.Random(11)
# roads in map space (the map is 1500 x 1700 and the camera hovers over it)
GEN_Y, AVE_X = 760, 360
CARS_GEN = [(rng.uniform(0, 1500), rng.choice(CARS), rng.random() < .45, i % 2) for i in range(26)]
CARS_AVE = [(rng.uniform(0, 1700), rng.choice(CARS), i % 2) for i in range(14)]
CARS_EXIT = [(i / 9, rng.choice(CARS)) for i in range(9)]
SNOW = [(rng.random() * W, rng.random() * H, rng.uniform(3, 8), rng.uniform(80, 200)) for _ in range(70)]

def flow(t):
    """0 = gridlock, 1 = moving: the bot sorts traffic out once it shows up"""
    return ease_io(prog(t, M['bot'] + 1.0, 2.5))

def car(c, x, y, ang, col, gift=False, s=1.0):
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    c.set_source_rgba(0, 0, 0, .35); rrect(c, -44, -22, 92, 50, 14); c.fill()
    c.set_source_rgb(*hexrgb(col)); rrect(c, -46, -26, 92, 52, 14); c.fill()
    c.set_source_rgba(.08, .1, .16, .85); rrect(c, -8, -20, 30, 40, 7); c.fill(); rrect(c, -34, -18, 14, 36, 5); c.fill()
    if gift:
        c.set_source_rgb(*hexrgb('#fde047')); rrect(c, -24, -18, 34, 36, 4); c.fill()
        c.set_source_rgb(*hexrgb('#dc2626')); c.rectangle(-10, -18, 6, 36); c.fill(); c.rectangle(-24, -3, 34, 6); c.fill()
    c.restore()

def sign(c, x, y, s, k=1.0, bg='#15803d'):
    if k <= 0: return
    font(c, 44); w = tw(c, s) + 50
    c.save(); c.translate(x, y); c.scale(k, k)
    c.set_source_rgb(*hexrgb('#64748b')); c.rectangle(-6, 20, 12, 70); c.fill()
    c.set_source_rgb(*hexrgb(bg)); rrect(c, -w / 2, -44, w, 76, 12); c.fill()
    c.set_source_rgb(1, 1, 1); c.set_line_width(4); rrect(c, -w / 2 + 7, -37, w - 14, 62, 8); c.stroke()
    text(c, s, 0, 10, 44, '#ffffff'); c.restore()

def chip(c, x, y, s, k, bg, fg='#ffffff', size=60):
    if k <= 0: return
    font(c, size); w = tw(c, s) + 50; c.save(); c.translate(x, y); c.scale(k, k)
    c.set_source_rgba(0, 0, 0, .35); rrect(c, -w / 2 + 6, -size * .95 + 8, w, size * 1.5, 20); c.fill()
    c.set_source_rgb(*hexrgb(bg)); rrect(c, -w / 2, -size * .95, w, size * 1.5, 20); c.fill(); text(c, s, 0, size * .18, size, fg); c.restore()

def cop(c, x, y, t, k):
    """robot traffic cop with a STOP/GO paddle"""
    if k <= 0: return
    c.save(); c.translate(x, y); c.scale(k, k)
    c.set_source_rgba(0, 0, 0, .35); c.save(); c.scale(1, .4); c.arc(10, 170, 90, 0, 7); c.restore(); c.fill()
    c.set_source_rgb(*hexrgb('#facc15')); c.arc(0, 0, 92, 0, 7); c.fill()  # podium
    c.set_source_rgb(*hexrgb('#1e293b')); c.set_line_width(10); c.arc(0, 0, 92, 0, 7); c.stroke()
    wave = math.sin(t * 5) * .5
    c.save(); c.rotate(-.6 + wave); c.set_source_rgb(*hexrgb('#94a3b8')); c.set_line_width(18); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(30, -40); c.line_to(120, -120); c.stroke()
    go = math.sin(t * 2.5) > 0
    c.set_source_rgb(*hexrgb('#16a34a' if go else '#dc2626')); c.arc(140, -140, 44, 0, 7); c.fill()
    text(c, 'GO' if go else 'STOP', 140, -128, 30 if not go else 36, '#ffffff'); c.restore()
    c.set_source_rgb(*hexrgb('#e2e8f0')); rrect(c, -62, -70, 124, 110, 30); c.fill()  # head
    c.set_source_rgb(*hexrgb('#0f172a')); rrect(c, -48, -50, 96, 56, 20); c.fill()
    blink = .15 if t % 3 < .1 else 1
    for e in (-20, 20): c.set_source_rgb(*hexrgb('#38bdf8')); c.save(); c.translate(e, -22); c.scale(1, blink); c.arc(0, 0, 10, 0, 7); c.restore(); c.fill()
    c.set_source_rgb(*hexrgb('#1d4ed8')); rrect(c, -70, -96, 140, 34, 10); c.fill(); rrect(c, -40, -122, 80, 34, 12); c.fill()  # cop cap
    c.set_source_rgb(*hexrgb('#fde047')); c.arc(0, -104, 9, 0, 7); c.fill()
    c.restore()

def zzz(c, x, y, t):
    for i in range(3):
        u = (t * .8 + i / 3) % 1
        text(c, 'z', x + u * 60 + i * 10, y - u * 120, 40 + i * 14, '#e0e7ff', alpha=1 - u)

def world(c, t):
    f = flow(t)
    c.set_source_rgb(*hexrgb(GRASS)); c.paint()
    for bx in range(-1, 6):  # city blocks, snowy roofs
        for by in range(-1, 7):
            x, y = bx * 300 + 40, by * 300 + 30
            c.set_source_rgb(*hexrgb('#94a3b8' if (bx + by) % 3 else '#a8b3c4')); rrect(c, x, y, 220, 220, 12); c.fill()
            c.set_source_rgb(*hexrgb('#f1f5f9')); rrect(c, x + 20, y + 20, 180, 180, 10); c.fill()
            c.set_source_rgba(0, 0, 0, .08); rrect(c, x + 20, y + 150, 180, 50, 10); c.fill()
    # #general: a wide avenue across the map
    c.set_source_rgb(*hexrgb(ASPH)); c.rectangle(-200, GEN_Y - 120, 1900, 240); c.fill()
    c.set_source_rgb(*hexrgb('#fde047')); c.rectangle(-200, GEN_Y - 5, 1900, 10); c.fill()
    c.set_source_rgb(*hexrgb(LINE))
    for i in range(-2, 22): c.rectangle(i * 90 - 200, GEN_Y - 62, 50, 6); c.fill(); c.rectangle(i * 90 - 200, GEN_Y + 56, 50, 6); c.fill()
    # Streak Avenue, vertical
    c.set_source_rgb(*hexrgb(ASPH)); c.rectangle(AVE_X - 70, -200, 140, 2100); c.fill()
    c.set_source_rgb(*hexrgb(LINE))
    for i in range(-2, 26): c.rectangle(AVE_X - 3, i * 90 - 200, 6, 50); c.fill()
    # economy exit: a ramp curving off to the lower right
    c.set_source_rgb(*hexrgb(ASPH)); c.set_line_width(130); c.move_to(900, GEN_Y + 60); c.curve_to(1100, GEN_Y + 200, 1150, 1150, 1300, 1500); c.stroke()
    # crossing
    c.set_source_rgb(*hexrgb(ASPH)); c.rectangle(AVE_X - 70, GEN_Y - 120, 140, 240); c.fill()
    c.set_source_rgb(*hexrgb(LINE))
    for i in range(6): c.rectangle(AVE_X - 66 + i * 24, GEN_Y - 150, 14, 26); c.fill(); c.rectangle(AVE_X - 66 + i * 24, GEN_Y + 124, 14, 26); c.fill()
    # cars on #general, two lanes; barely creeping until the bot arrives
    v = lerp(6, 170, f)
    for x0, col, gift, lane in CARS_GEN:
        d = 1 if lane else -1; x = (x0 + d * t * v * (1.1 if lane else .9)) % 1700 - 100
        car(c, x, GEN_Y + (60 if lane else -60), 0 if lane else math.pi, col, gift)
    hi = M['lv'] <= t < M['st']
    if hi:  # XP popping off the cars on #general
        for i, (x0, col, gift, lane) in enumerate(CARS_GEN[:12]):
            u = (t * .9 + i * .23) % 1; d = 1 if lane else -1; x = (x0 + d * t * v) % 1700 - 100
            text(c, '+XP', x, GEN_Y - 30 - u * 120, 40, '#7c3aed', alpha=(1 - u) * prog(t, LV_AT, .3))
    va = lerp(4, 140, f)
    for y0, col, lane in CARS_AVE:
        d = 1 if lane else -1; y = (y0 + d * t * va) % 2000 - 150
        if GEN_Y - 150 < y < GEN_Y + 150: continue
        car(c, AVE_X + (34 if lane else -34), y, math.pi / 2 if lane else -math.pi / 2, col, s=.8)
        if M['st'] <= t < M['ec'] and (y0 % 3 < 1.5):  # streak flames ride the cars
            k = max(.001, prog(t, M['st'] + .5, .3)); c.save(); c.translate(AVE_X + (34 if lane else -34), y); c.scale(k, k)
            c.set_source_rgb(*hexrgb('#f97316')); c.move_to(0, -40); c.curve_to(30, -10, 20, 25, 0, 28); c.curve_to(-20, 25, -30, -10, 0, -40); c.fill()
            c.set_source_rgb(*hexrgb('#fde047')); c.move_to(0, -12); c.curve_to(14, 4, 10, 22, 0, 22); c.curve_to(-10, 22, -14, 4, 0, -12); c.fill(); c.restore()
    for i, (u0, col) in enumerate(CARS_EXIT):  # the backed-up exit
        u = (u0 + t * lerp(.005, .05, f)) % 1
        a, b, cc, d = (900, GEN_Y + 60), (1100, GEN_Y + 200), (1150, 1150), (1300, 1500)
        P = lambda s: tuple((1 - s) ** 3 * a[j] + 3 * (1 - s) ** 2 * s * b[j] + 3 * (1 - s) * s * s * cc[j] + s ** 3 * d[j] for j in (0, 1))
        p, q = P(u), P(min(1, u + .01)); car(c, *p, math.atan2(q[1] - p[1], q[0] - p[0]), col, s=.85)
        if M['ec'] <= t < M['pay']:
            k = max(.001, back(prog(t, M['ec'] + .8 + i * .08, .3))); c.save(); c.translate(p[0], p[1] - 50); c.scale(k, k)
            c.set_source_rgb(*hexrgb('#facc15')); c.arc(0, 0, 22, 0, 7); c.fill(); text(c, '$', 0, 12, 32, '#854d0e'); c.restore()
    # signs
    sign(c, 700, GEN_Y - 190, '#general', 1)
    sign(c, AVE_X + 180, 380, 'Streak Ave', 1)
    sign(c, 1180, GEN_Y + 330, 'Economy exit', 1, '#1d4ed8')
    cop(c, AVE_X, GEN_Y, t, back(prog(t, M['bot'] + .2, .5)))

def cam(t):
    """where the chopper looks: (map x, map y, zoom) per beat, eased between them"""
    keys = [(0, (760, 820, .9)), (M['bot'], (560, 800, 1.05)), (M['lv'], (820, 760, 1.15)), (M['st'], (380, 520, 1.1)),
            (M['ec'], (1080, 1080, 1.05)), (M['pay'], (720, 860, .78))]
    cur = keys[0][1]
    for t0, k in keys:
        if t >= t0: cur = tuple(lerp(a, b, ease_io(prog(t, t0, .9))) for a, b in zip(cur, k))
    return cur

def draw(c, t):
    mx, my, z = cam(t)
    c.save(); c.translate(W / 2 + math.sin(t * 1.3) * 10, 860 + math.cos(t * 1.1) * 8); c.rotate(math.sin(t * .4) * .025); c.scale(z, z); c.translate(-mx, -my)
    world(c, t); c.restore()
    for x, y, r, v in SNOW:  # light snow over the lens
        c.set_source_rgba(1, 1, 1, .7); c.arc((x + math.sin(t + y) * 20) % W, (y + t * v) % H, r, 0, 7); c.fill()
    # chopper-cam viewfinder
    c.set_source_rgba(1, 1, 1, .9); c.set_line_width(8)
    for (x, y, dx, dy) in ((50, 380, 1, 1), (1030, 380, -1, 1), (50, 1290, 1, -1), (1030, 1290, -1, -1)):
        c.move_to(x, y + dy * 90); c.line_to(x, y); c.line_to(x + dx * 90, y); c.stroke()
    c.set_line_width(4); c.move_to(W / 2 - 40, 860); c.line_to(W / 2 + 40, 860); c.move_to(W / 2, 820); c.line_to(W / 2, 900); c.stroke()
    # rotor shadow sweeping over the frame
    c.save(); c.translate(860, 1080); c.rotate(t * 19); c.set_source_rgba(0, 0, 0, .07)
    for i in range(2): c.rotate(math.pi / 2 * i); rrect(c, -700, -18, 1400, 36, 18); c.fill()
    c.restore()
    # header: BNN live bug, hook on screen from frame 1
    c.set_source_rgba(.04, .06, .12, .78); c.rectangle(0, 160, W, 205); c.fill()
    c.set_source_rgb(*hexrgb('#dc2626')); rrect(c, 50, 182, 150, 80, 14); c.fill(); text(c, 'BNN', 125, 242, 58, '#ffffff', 'Anton', False)
    text(c, 'LIVE TRAFFIC', 225, 245, 66, '#ffffff', 'Anton', False, 'left')
    if (t * 2) % 2 < 1.3: c.set_source_rgb(*hexrgb('#ef4444')); c.arc(735, 222, 16, 0, 7); c.fill()
    text(c, 'CHOPPER 7', 762, 238, 40, '#fca5a5', align='left')
    if t < min(M['bot'], 2.8): text(c, 'Christmas: #general gridlocked', 50, 335, 62, '#fde047', align='left')
    elif t < M['pay']: text(c, 'your own bot · free · no code', 50, 335, 62, '#86efac', align='left')
    else: text(c, '570+ commands · mods asleep', 50, 335, 62, '#c4b5fd', align='left')
    # module chips as they're named
    if LV_AT <= t < M['st']: chip(c, 540, 470, 'LEVELS: +XP', back(prog(t, LV_AT, .35)), '#7c3aed')
    if M['st'] + .3 <= t < M['ec']: chip(c, 540, 470, 'STREAKS', back(prog(t, M['st'] + .3, .35)), '#ea580c')
    if M['ec'] + .3 <= t < M['pay']: chip(c, 540, 470, 'ECONOMY', back(prog(t, M['ec'] + .3, .35)), '#ca8a04')
    if M['pay'] <= t < M['cta']:
        k = back(prog(t, M['pay'] + .1, .4)); chip(c, 540, 560, '570+ COMMANDS', k, '#0f172a', '#fde047', 84)
        chip(c, 540, 700, 'ONE BOT · YOUR NAME', back(prog(t, M['pay'] + 1.2, .4)), '#1d4ed8', size=56)
        k2 = back(prog(t, M['pay'] + 2.6, .4))
        if k2 > 0:
            c.save(); c.translate(540, 1060); c.scale(k2, k2); c.set_source_rgba(.06, .08, .2, .88); rrect(c, -260, -70, 520, 140, 30); c.fill()
            text(c, 'mods: asleep', -20, 20, 56, '#e0e7ff'); c.restore(); zzz(c, 760, 1010, t)
    # captions strip, then ticker
    if t < M['cta']:
        c.set_source_rgb(*hexrgb('#f8fafc')); c.rectangle(0, 1320, W, 150); c.fill(); c.set_source_rgb(*hexrgb('#dc2626')); c.rectangle(0, 1320, W, 10); c.fill()
        captions(c, tl, t, y=1420, size=66, color='#0f172a', hi='#dc2626', stroke=None, per=4, max_w=860)
    else:
        k = max(.001, back(prog(t, M['cta'], .5))); c.save(); c.translate(W / 2, 1060); c.scale(k, k)
        c.set_source_rgb(*hexrgb('#f8fafc')); rrect(c, -470, -150, 940, 400, 40); c.fill()
        text(c, 'Make your own Discord bot', 0, -50, 62, '#0f172a'); text(c, 'kyrohosting.xyz', 0, 70, 102, '#dc2626'); text(c, 'free plan  ·  no code', 0, 160, 48, '#334155'); c.restore()
    c.set_source_rgb(*hexrgb('#0b1b3a')); c.rectangle(0, 1470, W, 74); c.fill()
    s = 'slow going in #memes: reposts on both lanes   •   voice chat closed for carols   •   #rules: no one has read it since 2023   •   '
    font(c, 40); w = tw(c, s); x = -(t * 170) % w - w
    for i in range(3): text(c, s, x + i * w, 1521, 40, '#e2e8f0', bold=False, align='left')
    c.set_source_rgb(*hexrgb('#081226')); c.rectangle(0, 1544, W, H); c.fill()

def bed(dur):
    """traffic-report news funk, 128 BPM: tight drums, slap bass, brass stabs; helicopter chop under the open"""
    n = int(dur * SR) + SR; out = np.zeros(n); b = 60 / 128; r = np.random.default_rng(7)
    ch = [[60, 64, 67, 70], [65, 69, 72, 75], [62, 65, 69, 72], [67, 71, 74, 77]]
    for s in range(int(dur / (b / 4)) + 4):
        t0 = s * b / 4; k = ch[(s // 16) % 4]; L = int(SR * b * .6); T = np.arange(L) / SR
        if s % 4 == 0: place(out, hat() * .2, t0)
        if s % 2 == 0: place(out, hat() * .1, t0)
        if s % 16 in (0, 10): place(out, kick() * .5, t0)
        if s % 16 in (4, 12): place(out, snare() * .38, t0)
        if s % 16 in (0, 3, 6, 10, 11, 14): place(out, osc('saw', note(k[0] - 24 + (12 if s % 16 == 11 else 0)), L) * np.exp(-T * 9) * .16, t0)
        if s % 32 in (6, 14, 30):  # brass stab
            st = sum(osc('saw', note(m) * (1 + .003 * j), int(SR * .22)) for j, m in enumerate(k)) * np.exp(-np.arange(int(SR * .22)) / SR * 10) * .05
            place(out, lowpass(st, 2600), t0)
    chop = np.zeros(n); blade = signal.lfilter(*signal.butter(2, 300 / (SR / 2)), r.standard_normal(int(SR * .05))) * np.hanning(int(SR * .05))
    for i in range(int(dur * 11)):
        g = .9 if i / 11 < M['bot'] else .25
        place(chop, blade * g * 2.2, i / 11)
    out = out / np.max(np.abs(out)) * .6 + chop * .5
    return (out / np.max(np.abs(out)) * .6).astype(np.float32)

AUDIO = mixdown(tl, DUR, bed(DUR), 0.42)
if __name__ == '__main__':
    import sys
    if sys.argv[1] == 'stills': stills(draw, [0.05, 1.6, M['bot'] + 1.5, LV_AT + .8, M['st'] + 1.5, M['ec'] + 2, M['pay'] + 3, M['cta'] + 1.5], sys.argv[2], scale=.25)
    else: render(draw, DUR, sys.argv[1], AUDIO)
    print(round(DUR, 2), {k: round(v, 1) for k, v in M.items()})
