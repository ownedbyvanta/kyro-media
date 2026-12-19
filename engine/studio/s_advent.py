"""Style 15: paper advent calendar. Hook: confession / forbidden curiosity ('I opened the whole calendar early').
Visual: cut-paper calendar, camera dives into doors, flaps swing open on little scenes. Topic: what your own bot can do (tickets, birthdays, family, anti-nuke)."""
import math, random
from core import *

V = 'af_bella'
tl = Timeline(); tl.wait(0.1)
def wt(ln, i): return ln['words'][i][1]
tl.say("I opened the whole advent calendar early.", V, 1.08, gap=.12); tl.mark('what')
tl.say("Every door is something your own Discord bot can do. Free. No code.", V, 1.12, gap=.15); tl.mark('d3')
tl.say("Door three: tickets. So support stops living in your DMs.", V, 1.1, gap=.2); tl.mark('d8')
tl.say("Door eight: birthdays. It remembered Dave's.", V, 1.1, gap=.3); tl.mark('didnt')
tl.say("You didn't.", V, 1.0, gap=.25); tl.mark('d12')
L12 = tl.say("Door twelve: a family tree. Mia married Dex.", V, 1.1, gap=.2); tl.mark('comp')
tl.say("It's complicated.", V, 1.02, gap=.25); tl.mark('d19')
tl.say("Door nineteen: anti-nuke.", V, 1.1, gap=.12); tl.mark('del')
tl.say("Someone deletes your channels?", V, 1.1, gap=.35); tl.mark('back')
tl.say("It puts them back.", V, 1.05, gap=.3); tl.mark('d25')
tl.say("And the big door?", V, 1.05, gap=.35); tl.mark('open')
L25 = tl.say("Your own bot. Your name. Your picture.", V, 1.05, gap=.2); tl.mark('cta')
tl.say("Make it free on Kyro.", V, 1.05, gap=.3); tl.mark('never')
tl.say("I was never here.", V, 1.0, gap=.2)
DUR = tl.t + 1.7; M = tl.marks
FOC = {3: ('d3', 'd8'), 8: ('d8', 'd12'), 12: ('d12', 'd19'), 19: ('d19', 'd25'), 25: ('d25', 'cta')}
OPEN = {n: M[a] + .45 for n, (a, b) in FOC.items()}; OPEN[25] = M['open'] - .15

# 5 x 6 grid, the big door takes the middle of the last two rows
X0, Y0, CW, CH = 60, 350, 192, 198
cells = [(r, k) for r in range(6) for k in range(5) if not (r >= 4 and 1 <= k <= 3)]
nums = [n for n in range(1, 25)]; random.Random(12).shuffle(nums)
fix = {3: (1, 1), 8: (2, 3), 12: (3, 1), 19: (0, 3)}
rest = [c_ for c_ in cells if c_ not in fix.values()]; others = [n for n in nums if n not in fix]
POS = {**fix, **dict(zip(others, rest))}
BOX = {n: (X0 + k * CW + 9, Y0 + r * CH + 9, CW - 18, CH - 18) for n, (r, k) in POS.items()}
BOX[25] = (X0 + CW + 9, Y0 + 4 * CH + 9, CW * 3 - 18, CH * 2 - 18)
COL = ['#c2410c', '#b91c1c', '#15803d', '#0f766e', '#b45309', '#9f1239']
for n in POS:
    if n not in fix: OPEN[n] = .05 + (POS[n][0] + POS[n][1]) * .2
for k in range(9): tl.sfx('pop', at=.08 + k * .2, gain=.45)
for n, (a, b) in FOC.items(): tl.sfx('whoosh', at=M[a] - .05, gain=.5); tl.sfx('pop', at=OPEN[n], gain=.8)
tl.sfx('ping', at=M['d3'] + 1.2, gain=.4); tl.sfx('ping', at=M['d3'] + 1.6, gain=.4)
tl.sfx('glitch', at=M['del'] + .5); tl.sfx('impact', at=M['del'] + .9, gain=.5); tl.sfx('shield', at=M['back'] + .2, gain=.8)
tl.sfx('coin', at=M['open']); tl.sfx('logo', at=M['cta'] + .15); tl.sfx('impact', at=M['never'] + 1.25, gain=.35)
rng = random.Random(5); SNOW = [(rng.random() * W, rng.random() * H, rng.uniform(3, 9), rng.uniform(60, 170)) for _ in range(80)]

def paper(c, path, col, sh=10, a=.35):
    c.save(); c.translate(sh * .5, sh); path(); c.set_source_rgba(0, 0, 0, a); c.fill(); c.restore()
    path(); c.set_source_rgb(*hexrgb(col)); c.fill()

def bubble(c, x, y, s, bg, fg='#ffffff', size=64, k=1, align='left'):
    if k <= 0: return
    font(c, size); w = tw(c, s) + 60; c.save(); c.translate(x, y); c.scale(k, k)
    x0 = 0 if align == 'left' else -w / 2
    paper(c, lambda: rrect(c, x0, -size, w, size * 1.55, 26), bg, 8); text(c, s, x0 + 30, size * .14, size, fg, align='left'); c.restore()

def face(c, x, y, r, skin, hair, name=None):
    paper(c, lambda: (c.new_path(), c.arc(x, y, r, 0, 7)), skin, 8)
    c.set_source_rgb(*hexrgb(hair)); c.arc(x, y - r * .12, r * 1.02, math.pi * 1.02, math.pi * 1.98); c.close_path(); c.fill()
    c.set_source_rgb(.12, .08, .08)
    for e in (-.34, .34): c.arc(x + e * r, y + r * .18, r * .09, 0, 7); c.fill()
    c.set_line_width(r * .08); c.arc(x, y + r * .3, r * .3, .3, math.pi - .3); c.stroke()
    if name: text(c, name, x, y + r + 74, 66, '#3b2416')

def robot(c, x, y, s, t, col):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.set_source_rgb(*hexrgb('#475569')); c.set_line_width(14); c.move_to(0, -150); c.line_to(0, -205); c.stroke(); c.set_source_rgb(*hexrgb('#fbbf24')); c.arc(0, -215, 24, 0, 7); c.fill()
    paper(c, lambda: rrect(c, -170, -150, 340, 270, 80), col, 12)
    c.set_source_rgb(*hexrgb('#0f172a')); rrect(c, -128, -100, 256, 160, 60); c.fill()
    b = .12 if t % 2.3 < .1 else 1
    c.set_source_rgb(*hexrgb('#7dd3fc'))
    for e in (-58, 58): c.save(); c.translate(e, -28); c.scale(1, b); c.arc(0, 0, 25, 0, 7); c.restore(); c.fill()
    c.set_line_width(10); c.arc(0, 0, 32, .4, math.pi - .4); c.stroke(); c.restore()

def inside(c, n, t):
    """scene behind door n, in a 1000 x 1000 box"""
    bg = {3: '#fde68a', 8: '#fbcfe8', 12: '#bbf7d0', 19: '#bfdbfe', 25: '#fef3c7'}.get(n, '#fef3c7')
    if n == 19 and M['del'] + .5 < t < M['back']: bg = '#fca5a5'
    c.set_source_rgb(*hexrgb(bg)); c.rectangle(0, 0, 1000, 1000); c.fill()
    if n not in FOC:
        r = random.Random(n); c.save(); c.translate(500, 520); kind = n % 4; col = COL[(n + 2) % 6]
        if kind == 0:  # star
            c.rotate(math.sin(t * 2 + n) * .15)
            for i in range(10): a = i * math.pi / 5 - math.pi / 2; R = 330 if i % 2 == 0 else 145; c.line_to(math.cos(a) * R, math.sin(a) * R)
            c.close_path(); c.set_source_rgb(*hexrgb('#f59e0b')); c.fill()
        elif kind == 1:  # present
            c.set_source_rgb(*hexrgb(col)); c.rectangle(-270, -180, 540, 460); c.fill(); c.set_source_rgb(*hexrgb('#fde047')); c.rectangle(-45, -180, 90, 460); c.rectangle(-270, 0, 540, 80); c.fill()
            c.set_line_width(45); c.arc(-95, -240, 80, 0, 7); c.stroke(); c.arc(95, -240, 80, 0, 7); c.stroke()
        elif kind == 2:  # tree
            c.set_source_rgb(*hexrgb('#166534'))
            for i, (w, y) in enumerate(((190, -330), (270, -150), (340, 50))): c.move_to(0, y - 60); c.line_to(w, y + 230); c.line_to(-w, y + 230); c.close_path(); c.fill()
            c.set_source_rgb(*hexrgb('#78350f')); c.rectangle(-50, 280, 100, 110); c.fill()
        else:  # bauble
            c.set_source_rgb(*hexrgb(col)); c.arc(0, 60, 270, 0, 7); c.fill(); c.set_source_rgb(*hexrgb('#fde68a')); c.rectangle(-60, -290, 120, 90); c.fill(); c.set_source_rgba(1, 1, 1, .5); c.arc(-95, -30, 55, 0, 7); c.fill()
        c.restore(); return
    u = t - OPEN[n]
    if n == 3:
        for i, (s, y) in enumerate((('u there??', 190), ('hello???', 330), ('HELP', 470))):
            gone = ease_in(prog(u, 1.7 + i * .12, .4)); c.save(); c.translate(gone * 60, gone * (700 - y)); bubble(c, 90 + i * 130, y, s, '#4f46e5', size=72, k=back(prog(u, .1 + i * .3, .25)) * (1 - gone)); c.restore()
        k = back(prog(u, 1.6, .4))
        if k > 0:
            c.save(); c.translate(500, 640); c.rotate(-.05); c.scale(k, k)
            paper(c, lambda: rrect(c, -400, -190, 800, 380, 34), '#ea580c', 16)
            c.set_source_rgb(*hexrgb(bg))
            for s in (-400, 400): c.arc(s, 0, 46, 0, 7); c.fill()
            text(c, 'TICKET #1', 0, -20, 120, '#ffffff', 'Anton', False); text(c, 'not in your DMs', 0, 90, 72, '#ffedd5'); c.restore()
    elif n == 8:
        c.save(); c.translate(500, 640)
        for w, y, col in ((660, 0, '#f9a8d4'), (480, -170, '#fdf2f8')): paper(c, lambda: rrect(c, -w / 2, y, w, 190, 26), '#be185d' if y == 0 else '#db2777', 12); c.set_source_rgb(*hexrgb(col)); rrect(c, -w / 2, y, w, 60, 26); c.fill()
        for i in range(5):
            x = -160 + i * 80; c.set_source_rgb(*hexrgb(COL[i])); c.rectangle(x - 12, -270, 24, 100); c.fill()
            f = 1 + .2 * math.sin(t * 14 + i); c.set_source_rgb(*hexrgb('#f97316')); c.save(); c.translate(x, -300); c.scale(.6, f); c.arc(0, 0, 32, 0, 7); c.restore(); c.fill()
        c.restore()
        text(c, 'happy birthday', 500, 130, 88, '#831843'); text(c, 'DAVE', 500, 285, 160, '#be185d', 'Anton', False)
        k = prog(t, M['didnt'], .2)
        if k > 0: s = lerp(2, 1, ease_out(k)); c.save(); c.translate(500, 770); c.rotate(-.1); c.scale(s, s); paper(c, lambda: rrect(c, -330, -95, 660, 180, 18), '#fde047', 14); text(c, 'you forgot.', 0, 35, 108, '#7c2d12'); c.restore()
    elif n == 12:
        m = prog(t, wt(L12, 6), .4); gap = lerp(330, 230, ease_io(m)); c.set_source_rgb(*hexrgb('#166534')); c.set_line_width(16)
        c.move_to(500 - gap, 350); c.line_to(500 + gap, 350); c.stroke()
        if m > 0: c.move_to(500, 350); c.line_to(500, lerp(350, 690, m)); c.stroke()
        face(c, 500 - gap, 330, 130, '#f5cfa8', '#7c2d12', 'Mia'); face(c, 500 + gap, 330, 130, '#c98a5e', '#1e293b', 'Dex')
        if m > 0: k = back(m); c.save(); c.translate(500, 345); c.scale(k, k); c.set_source_rgb(*hexrgb('#e11d48')); c.move_to(0, 52); c.curve_to(-100, -20, -50, -82, 0, -30); c.curve_to(50, -82, 100, -20, 0, 52); c.fill(); c.restore()
        k = back(prog(t, M['comp'], .35))
        if k > 0:
            c.save(); c.translate(500, 770); c.scale(k, k); c.translate(-500, -770); face(c, 500, 730, 112, '#e8b48a', '#a16207')
            text(c, 'Zoe', 330, 750, 66, '#3b2416', align='right'); text(c, 'the ex. still in the server.', 500, 935, 74, '#b91c1c'); c.restore()
    elif n == 19:
        dead = t > M['del'] + .5; res = t > M['back']
        sh = math.sin(t * 70) * 14 if M['del'] + .5 < t < M['del'] + 1 else 0
        for i, s in enumerate(('# general', '# memes', '# clips', '# art')):
            y = 130 + i * 205; td = M['del'] + .5 + i * .16; tb = M['back'] + .15 + i * .16
            gone = ease_in(prog(t, td, .3)) if t < tb else 0; k = back(prog(t, tb, .3)) if t >= tb else 1
            c.save(); c.translate(500 + sh + gone * 900, y + 80); c.rotate(gone * .5); c.scale(k, k)
            paper(c, lambda: rrect(c, -400, -78, 800, 160, 26), '#1e3a8a' if not t >= tb else '#15803d', 12); text(c, s, -350, 34, 96, '#ffffff', align='left')
            if t >= tb: c.set_source_rgb(1, 1, 1); c.set_line_width(20); c.set_line_cap(cairo.LINE_CAP_ROUND); c.move_to(270, 2); c.line_to(305, 38); c.line_to(365, -36); c.stroke()
            c.restore()
    elif n == 25:
        c.save(); c.translate(500, 430)
        for i in range(14): a = i * .4488 + t * .35; c.move_to(0, 0); c.line_to(math.cos(a) * 1000, math.sin(a) * 1000); c.line_to(math.cos(a + .2) * 1000, math.sin(a + .2) * 1000); c.close_path(); c.set_source_rgba(.98, .75, .14, .35); c.fill()
        c.restore()
        pic = wt(L25, 5); cols = ['#4f46e5', '#db2777', '#16a34a', '#ea580c']; col = cols[0] if t < pic else cols[min(3, 1 + int((t - pic) / .28))]
        robot(c, 500, 480, 1.45 * back(prog(u, .05, .5)), t, col)
        k = back(prog(t, wt(L25, 3), .3))
        if k > 0:
            s = 'YOUR NAME'; s = s[:int(1 + (t - wt(L25, 3)) * 14)]; c.save(); c.translate(500, 830); c.scale(k, k); paper(c, lambda: rrect(c, -390, -100, 780, 190, 34), '#ffffff', 14); text(c, s, 0, 40, 124, '#111827', 'Archivo Black'); c.restore()

def door(c, n, t):
    x, y, w, h = BOX[n]; k = prog(t, OPEN[n], .45)
    if t > M['never'] + .95 + (n % 7) * .05: k = 1 - prog(t, M['never'] + .95 + (n % 7) * .05, .12)
    c.save(); c.translate(x, y); c.rectangle(0, 0, w, h); c.clip()
    if k > 0:
        s = max(w / 1000, h / 1000) if n == 25 else w / 1000
        c.save()
        if n == 25: c.set_source_rgb(*hexrgb('#fef3c7')); c.paint(); c.translate(w / 2 - 500 * h / 1000, 0); s = h / 1000
        c.scale(s, h / 1000 if n != 25 else s); inside(c, n, t); c.restore()
        c.set_source_rgba(0, 0, 0, .22); c.rectangle(0, 0, w, h * .03); c.rectangle(0, 0, w * .025, h); c.fill()
    c.restore()
    a = ease_out(k) * 1.95; sx = math.cos(a); col = COL[n % 6] if n != 25 else '#b91c1c'
    wob = math.sin(t * 30) * .02 if n in FOC and 0 < OPEN[n] - t < .5 else 0
    c.save(); c.translate(x, y); c.rotate(wob); c.scale(sx if abs(sx) > .01 else .01, 1)
    f = 1 - .35 * math.sin(min(a, math.pi / 2))
    c.set_source_rgb(*[v * f for v in hexrgb(col if sx > 0 else '#f5e6c8')]); c.rectangle(0, 0, w, h); c.fill()
    if sx > 0:
        c.set_source_rgba(1, 1, 1, .4); c.set_line_width(3); c.set_dash([9, 7]); c.rectangle(7, 7, w - 14, h - 14); c.stroke(); c.set_dash([])
        text(c, str(n), w / 2, h / 2 + (34 if n != 25 else 80), 94 if n != 25 else 230, '#fff7e6', 'Anton', False)
    c.restore()

def cam(t):
    over = (W / 2, 945, 1.0); pts = [(0, over)]
    for n, (a, b) in FOC.items():
        x, y, w, h = BOX[n]; pts.append((M[a] - .1, (x + w / 2, y + h / 2, 5.0 if n != 25 else 1.75)))
    pts.append((M['cta'] - .05, over)); cur = pts[0][1]
    for i in range(1, len(pts)):
        if t >= pts[i][0]:
            k = ease_io(prog(t, pts[i][0], .5)); p, q = pts[i - 1][1], pts[i][1]; cur = tuple(lerp(u_, v, k) for u_, v in zip(p, q))
            if i > 1 and q[2] > 1: cur = (cur[0], cur[1], cur[2] * (1 - .35 * math.sin(math.pi * k)))
    return cur

def draw(c, t):
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *hexrgb('#0f2a4a')); g.add_color_stop_rgb(1, *hexrgb('#1d4e79')); c.set_source(g); c.paint()
    cx, cy, z = cam(t); z *= 1 + .012 * math.sin(t * 1.1); ty = lerp(945, 860, clamp(z - 1))
    c.save(); c.translate(W / 2, ty); c.scale(z, z); c.translate(-cx, -cy)
    paper(c, lambda: (c.new_path(), c.move_to(20, 340), c.line_to(540, 60), c.line_to(1060, 340), c.line_to(1060, 1570), c.line_to(20, 1570), c.close_path()), '#f5e6c8', 22)
    c.set_source_rgb(1, 1, 1); c.move_to(-10, 352); c.line_to(540, 40); c.line_to(1090, 352)
    for i in range(12): x = 1090 - i * 1100 / 11; c.line_to(x, (352 if i in (0, 11) else 352 - (1 - abs(x - 540) / 550) * 250) + (26 if i % 2 else 2))
    c.close_path(); c.fill()
    for n in sorted(BOX, key=lambda q: OPEN[q]):
        if z > 2.2:
            x, y, w, h = BOX[n]
            if abs(x + w / 2 - cx) > 330 or abs(y + h / 2 - cy) > 420: continue
        door(c, n, t)
    c.restore()
    for x, y, r, v in SNOW: c.set_source_rgba(1, 1, 1, .75); c.arc((x + math.sin(t + y) * 30) % W, (y + t * v) % H, r, 0, 7); c.fill()
    # header: the hook and what it is, on from frame 1
    if t < M['cta']:
        paper(c, lambda: rrect(c, 60, 165, 900, 190, 26), '#b91c1c', 12)
        text(c, 'I OPENED IT ALL EARLY' if t < M['what'] else 'YOUR DISCORD BOT CAN...', 510, 258, 80, '#fff7e6', 'Anton', False)
        text(c, 'Kyro: free, no-code Discord bot maker', 510, 326, 46, '#fde68a')
        if tl.line_at(t): c.set_source_rgba(*hexrgb('#0b1f38'), .88); rrect(c, 90, 1395, 900, 140, 30); c.fill()
        captions(c, tl, t, y=1488, size=68, hi='#fde047', stroke=None, per=4, max_w=830)
    else:
        k = back(prog(t, M['cta'], .45)); c.save(); c.translate(W / 2, 800); c.scale(k, k)
        paper(c, lambda: rrect(c, -490, -250, 980, 500, 40), '#b91c1c', 22); c.set_source_rgba(1, 1, 1, .5); c.set_line_width(5); c.set_dash([16, 12]); rrect(c, -465, -225, 930, 450, 28); c.stroke(); c.set_dash([])
        text(c, 'MAKE YOUR OWN DISCORD BOT', 0, -105, 74, '#fff7e6', 'Anton', False); text(c, 'kyrohosting.xyz', 0, 45, 108, '#fde047'); text(c, 'free plan  ·  no code', 0, 150, 60, '#ffffff'); c.restore()

def bed(dur):
    """toy-shop celeste over sleigh bells and pizzicato, 138 BPM, own melody; drops out while the channels are gone"""
    n = int(dur * SR) + SR; out = np.zeros(n); b = 60 / 138; r = np.random.default_rng(4)
    ch = [[62, 66, 69], [59, 62, 66], [55, 59, 62], [57, 61, 64]]; mel = [78, 0, 81, 74, 0, 78, 76, 0, 74, 0, 78, 71, 73, 0, 74, 0, 79, 0, 78, 74, 0, 71, 74, 0, 76, 73, 0, 69, 73, 76, 81, 0]
    bells = signal.lfilter(*signal.butter(2, 6500 / (SR / 2), 'high'), r.standard_normal(int(SR * .12))) * np.exp(-np.arange(int(SR * .12)) / SR * 28)
    for s in range(int(dur / (b / 2)) + 2):
        t0 = s * b / 2; k = ch[(s // 8) % 4]; L = int(SR * .7); T = np.arange(L) / SR
        if mel[s % 32]: f = note(mel[s % 32]); place(out, (np.sin(2 * np.pi * f * T) + .35 * np.sin(2 * np.pi * 4 * f * T) * np.exp(-T * 14)) * np.exp(-T * 6) * .15, t0)
        if s % 2 == 0: place(out, osc('tri', note(k[(s // 2) % 3] - 12), L) * np.exp(-T * 13) * .26, t0)
        if s % 8 == 0: place(out, osc('tri', note(k[0] - 24), L) * np.exp(-T * 5) * .3, t0)
        place(out, bells * (.3 if s % 2 == 0 else .16), t0)
        if s % 8 == 4: place(out, snare()[:int(SR * .06)] * .25, t0)
    i, j, e = int((M['del'] + .5) * SR), int((M['del'] + .65) * SR), int(M['back'] * SR); out[i:j] *= np.linspace(1, 0, j - i); out[j:e] = 0
    return (out / np.max(np.abs(out)) * .6).astype(np.float32)

AUDIO = mixdown(tl, DUR, bed(DUR), 0.42)
if __name__ == '__main__':
    import sys
    if sys.argv[1] == 'stills': stills(draw, [0.05, 1.6, M['d3'] + 1, M['d3'] + 3, M['didnt'] + .5, M['comp'] + .7, M['del'] + .9, M['back'] + 1.1, M['cta'] - .3, M['cta'] + 1], sys.argv[2], scale=.25)
    else: render(draw, DUR, sys.argv[1], AUDIO)
    print(round(DUR, 2), {k: round(v, 1) for k, v in M.items()})
