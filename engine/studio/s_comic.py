"""Style 17: halftone superhero comic. Hook: origin-story mystery ('a mysterious hero protects this server; nobody knows who made him').
Visual: inked panels, halftone dots, hand lettering, page slams. Topic: branding (your bot, your name, no maker's mark)."""
import math, random
from core import *

N, G = 'am_onyx', 'af_sarah'
tl = Timeline(); tl.wait(0.08)
def wt(ln, i): return ln['words'][i][1]
tl.sfx('impact', at=0.0, gain=.5)
A = tl.say("Every night, a mysterious hero protects this Discord server.", N, 1.12, gap=.15); tl.mark('spam')
tl.say("Spam in every channel?", N, 1.15, gap=.1); tl.mark('ban')
tl.say("Banned.", N, 1.0, gap=.2); tl.mark('nuke')
tl.say("Someone deleted the channels?", N, 1.15, gap=.1); tl.mark('undo')
tl.say("Restored.", N, 1.0, gap=.25); tl.mark('who')
tl.say("But nobody knows who made him.", N, 1.08, gap=.35); tl.mark('clue')
C = tl.say("They checked his name. His picture. His banner. His bio.", N, 1.1, gap=.12); tl.mark('none')
tl.say("Not one clue.", N, 1.0, gap=.4); tl.mark('mask')
tl.say("Then, one night, the mask came off.", N, 1.05, gap=.75); tl.mark('mia')
tl.say("It was Mia. The server owner.", N, 1.08, gap=.2); tl.mark('code')
tl.say("What? I can't even code!", G, 1.08, gap=.35); tl.mark('cta')
tl.say("Make your own hero, free, at Kyro hosting dot X Y Z.", N, 1.1, gap=.2)
DUR = tl.t + 1.3; M = tl.marks
for m in ('spam', 'nuke', 'who', 'clue', 'mask', 'mia', 'code'): tl.sfx('whoosh', at=M[m] - .12, gain=.35)
for m in ('ban', 'undo'): tl.sfx('impact', at=M[m], gain=.75)
CT = [wt(C, i) for i in (3, 5, 7, 9)]
for a in CT: tl.sfx('pop', at=a, gain=.6)
tl.sfx('impact', at=M['none'] + .5, gain=.5); tl.sfx('riser', at=M['mia'] - 1.25, gain=.5); tl.sfx('tear', at=M['mia'] - .15, gain=.6); tl.sfx('logo', at=M['cta'] + .2)
INK, PAPER, RED, YEL, CYAN, BLUE, TEAL = '#14122b', '#fbf1d9', '#e5263a', '#ffd21f', '#2fb8e6', '#253a9b', '#19b5a0'
CF = 'Comic Relief'

def _dots(step, r, col, a):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, step, step); c = cairo.Context(s); c.set_source_rgba(*hexrgb(col), a)
    for x, y in ((step / 4, step / 4), (step * 3 / 4, step * 3 / 4)): c.arc(x, y, r, 0, 7); c.fill()
    p = cairo.SurfacePattern(s); p.set_extend(cairo.EXTEND_REPEAT); return p
DOT_D, DOT_L, DOT_S = _dots(28, 7, '#14122b', .28), _dots(28, 7, '#ffffff', .22), _dots(20, 4, '#14122b', .16)

def src(c, col, a=1): c.set_source_rgba(*hexrgb(col), a)
def ink(c, col, w=9, dots=None):
    """fill the current path, optional halftone, then ink outline"""
    src(c, col); c.fill_preserve()
    if dots: c.save(); c.clip_preserve(); c.set_source(dots); c.paint(); c.restore()
    src(c, INK); c.set_line_width(w); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
def poly(c, pts):
    c.move_to(*pts[0])
    for p in pts[1:]: c.line_to(*p)
    c.close_path()
def letter(c, s, x, y, size, col, out=INK, w=.2, fam='Bungee', maxw=None):
    font(c, size, fam, fam != 'Anton' and fam != 'Bungee'); ww = tw(c, s)
    if maxw and ww > maxw: size *= maxw / ww; font(c, size, fam, False); ww = tw(c, s)
    c.move_to(x - ww / 2 + size * .07, y + size * .07); c.text_path(s); src(c, INK); c.set_line_width(size * w); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke_preserve(); c.fill()
    c.move_to(x - ww / 2, y); c.text_path(s); src(c, out); c.stroke_preserve(); src(c, col); c.fill()
def burst(c, x, y, r1, r2, n, col, rot=0, w=12, dots=None):
    poly(c, [(x + math.cos(rot + i * math.pi / n) * (r1 if i % 2 else r2) * (1 + .12 * math.sin(i * 2.7)), y + math.sin(rot + i * math.pi / n) * (r1 if i % 2 else r2) * .8 * (1 + .12 * math.cos(i * 1.9))) for i in range(2 * n)]); ink(c, col, w, dots)
def rays(c, x, y, a, b, t, n=18):
    src(c, a); c.paint(); src(c, b)
    for i in range(n): q = i * 2 * math.pi / n + t * .12; c.move_to(x, y); c.line_to(x + math.cos(q) * 2400, y + math.sin(q) * 2400); c.line_to(x + math.cos(q + math.pi / n) * 2400, y + math.sin(q + math.pi / n) * 2400); c.close_path(); c.fill()
    c.set_source(DOT_S); c.paint()
def bubble(c, x, y, w, lines, size=58, tail=None, k=1, fill='#ffffff'):
    if k <= 0: return
    h = len(lines) * size * 1.18 + 56; c.save(); c.translate(x, y); c.scale(k, k)
    if tail: poly(c, [(tail[0] * .15 - 34, h / 2 - 12), (tail[0], tail[1]), (tail[0] * .15 + 34, h / 2 - 12)]); ink(c, fill, 9)
    rrect(c, -w / 2, -h / 2, w, h, 62); ink(c, fill, 9)
    if tail: src(c, fill); poly(c, [(tail[0] * .15 - 28, h / 2 - 16), (tail[0] * .3, h / 2 + 12), (tail[0] * .15 + 28, h / 2 - 16)]); c.fill()
    for i, l in enumerate(lines): text(c, l, 0, -h / 2 + 28 + size * .88 + i * size * 1.18, size, INK, CF)
    c.restore()
def cbox(c, x, y, s, size=58, k=1, col=YEL, rot=-.015):
    if k <= 0: return
    font(c, size, CF); w = tw(c, s) + 60; c.save(); c.translate(x, y); c.rotate(rot); c.scale(k, k); c.rectangle(-w / 2, -size * .95, w, size * 1.5); ink(c, col, 8); text(c, s, 0, size * .16, size, INK, CF); c.restore()

def hero(c, x, y, s, t, wind=1, arm=0, face='calm'):
    c.save(); c.translate(x, y); c.scale(s, s); f = lambda i: math.sin(t * 5 + i) * 16 * wind
    c.move_to(-120, -40); c.curve_to(-260, 60, -330 + f(0), 200, -420 + f(1), 330 + f(2)); c.line_to(-330 + f(2), 320); c.line_to(-280 + f(1), 400 + f(0)); c.line_to(-190, 350); c.line_to(-110, 420 + f(2) * .6); c.line_to(60, 300); c.line_to(130, -40); c.close_path(); ink(c, RED, 11, DOT_D)
    for lx in (-70, 70): rrect(c, lx - 42, 240, 84, 160, 30); ink(c, BLUE, 10); rrect(c, lx - 60, 360, 120, 62, 26); ink(c, RED, 10)
    rrect(c, -150, -30, 300, 310, 80); ink(c, TEAL, 11)
    c.save(); rrect(c, -150, -30, 300, 310, 80); c.clip(); c.rectangle(40, -30, 120, 320); c.set_source(DOT_D); c.fill(); c.restore()
    c.arc(0, 115, 72, 0, 7); ink(c, YEL, 10); text(c, '#', 0, 158, 120, INK, 'Archivo Black', False)
    a2 = lerp(0, -1, arm)
    for sgn, up in ((-1, 0), (1, arm)):
        c.save(); c.translate(sgn * 150, 30); c.rotate(-sgn * lerp(.35, 2.5, up)); rrect(c, -38, -20, 76, 210, 38); ink(c, TEAL, 10); c.arc(0, 205, 54, 0, 7); ink(c, RED, 10); c.restore()
    rrect(c, -190, -330, 380, 310, 120); ink(c, TEAL, 11); rrect(c, -150, -270, 300, 190, 80); ink(c, INK, 8)
    c.move_to(-190, -240); c.curve_to(-80, -290, 80, -290, 190, -240); c.line_to(190, -130); c.curve_to(90, -110, 50, -150, 0, -150); c.curve_to(-50, -150, -90, -110, -190, -130); c.close_path(); ink(c, RED, 9)
    b = .12 if (t + 1) % 2.6 < .1 else 1; src(c, '#fff7c2')
    for e in (-72, 72): c.save(); c.translate(e, -195); c.rotate(.18 if e < 0 else -.18); c.scale(1, b); rrect(c, -42, -24, 84, 48, 22); c.restore(); c.fill()
    src(c, '#fff7c2'); c.set_line_width(10); c.set_line_cap(cairo.LINE_CAP_ROUND); c.arc(0, -135, 34, .5, math.pi - .5); c.stroke()
    src(c, INK); c.set_line_width(12); c.move_to(0, -330); c.line_to(0, -390); c.stroke(); c.arc(0, -402, 24, 0, 7); ink(c, YEL, 9); c.restore()

def mia(c, x, y, s, t, shock=0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(-210, 420); c.curve_to(-230, 150, -120, 90, 0, 90); c.curve_to(120, 90, 230, 150, 210, 420); c.close_path(); ink(c, '#ff8fb8', 11, DOT_S)
    c.arc(0, -90, 235, 0, 7); ink(c, '#5b2a1b', 11); rrect(c, -238, -90, 110, 290, 50); ink(c, '#5b2a1b', 11); rrect(c, 128, -90, 110, 290, 50); ink(c, '#5b2a1b', 11)
    rrect(c, -165, -190, 330, 330, 150); ink(c, '#f6c08f', 10)
    c.move_to(-170, -60); c.curve_to(-170, -260, 170, -260, 170, -60); c.curve_to(90, -150, -20, -160, -60, -165); c.curve_to(-90, -130, -140, -110, -170, -60); c.close_path(); ink(c, '#5b2a1b', 9)
    for e in (-70, 70): c.save(); c.translate(e, -25); c.scale(1, 1.15 if shock else .95); c.arc(0, 0, 40, 0, 7); c.restore(); ink(c, '#ffffff', 8); src(c, INK); c.arc(e + math.sin(t * 2) * 6, -20, 17, 0, 7); c.fill()
    src(c, INK); c.set_line_width(10)
    for e in (-70, 70): c.move_to(e - 36, -92 - 14 * shock); c.line_to(e + 36, -92 - 14 * shock); c.stroke()
    m = tl.talk(t, None) if shock else 0; c.save(); c.translate(0, 78); c.scale(1, .35 + m * 1.2); c.arc(0, 0, 34, 0, 7); c.restore(); ink(c, '#8c1c2b', 7)
    c.restore()

def city(c, t, px=0):
    g = cairo.LinearGradient(0, 0, 0, 1500); g.add_color_stop_rgb(0, *hexrgb('#1b1f5e')); g.add_color_stop_rgb(1, *hexrgb('#7c4fd0')); c.set_source(g); c.paint(); c.set_source(DOT_L); c.paint()
    c.arc(760, 640, 250, 0, 7); ink(c, '#ffe98a', 10, DOT_S)
    r = random.Random(3); x = -60
    for i in range(9):
        w = r.randrange(130, 210); h = r.randrange(420, 900); y = 1560 - h; c.rectangle(x - px * .3, y, w, 1000); ink(c, ('#2c2a78', '#3a3591', '#22205f')[i % 3], 8)
        src(c, '#ffd86b')
        for yy in range(int(y) + 40, 1560, 90):
            for xx in range(int(x) + 26, int(x + w) - 40, 58):
                if r.random() < .55: c.rectangle(xx - px * .3, yy, 30, 46)
        c.fill(); x += w - 8

def chip(c, x, y, s, k=1, col='#313338', rot=0, w=560):
    if k <= 0: return
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(k, k); rrect(c, -w / 2, -56, w, 112, 26); ink(c, col, 9); text(c, s, 0, 20, 58, '#ffffff', 'Inter'); c.restore()

def s_hook(c, t):
    city(c, t, t * 40); poly(c, [(-20, 1390), (820, 1330), (820, 2000), (-20, 2000)]); ink(c, '#4b3fae', 11, DOT_D); letter(c, '# general', 400, 1500, 96, '#ffffff')
    hero(c, 480, lerp(820, 925, ease_out(prog(t, 0, .35))), 1.06, t)
def s_spam(c, t):
    rays(c, 510, 800, '#ff7a1a', '#ff9b3d', t); u = t - M['spam']
    for i in range(9):
        gone = ease_in(prog(t, M['ban'] + i * .02, .4)); r = random.Random(i); q = r.uniform(0, 6.28)
        chip(c, 250 + (i % 2) * 480 + math.cos(q) * gone * 1500, 475 + i * 98 + math.sin(q) * gone * 1500, ('FREE STUFF!!', 'click here', 'JOIN NOW', '@everyone')[i % 4], back(prog(u, -.1 + i * .07, .25)), ('#c81e3a', '#7a1fa2', '#313338')[i % 3], (-.06, .05, .02)[i % 3] + gone * 3, 470)
    k = prog(t, M['ban'], .22)
    if k > 0: hero(c, 560, 1180, .95 * back(k), t, 1.5, 1); z = lerp(2, 1, ease_out(k)); c.save(); c.translate(510, 560); c.rotate(-.09); c.scale(z, z); burst(c, 0, 0, 350, 520, 13, YEL, .1, 14, DOT_S); letter(c, 'BANNED!', 0, 50, 170, RED, '#ffffff', maxw=760); c.restore()
def s_nuke(c, t):
    rays(c, 510, 800, '#1d4ed8', '#2b66f0', t); names = ['# general', '# memes', '# art', '# voice', '# rules']
    for i, s in enumerate(names):
        y = 470 + i * 165; dead = prog(t, M['nuke'] + .25 + i * .16, .15); rev = back(prog(t, M['undo'] + i * .05, .25)); live = rev if rev > 0 else 1 - dead
        rrect(c, 130, y - 60, 760, 120, 26); src(c, '#0d1f66', .6); c.fill(); src(c, '#ffffff', .7); c.set_line_width(5); c.set_dash([18, 14]); rrect(c, 130, y - 60, 760, 120, 26); c.stroke(); c.set_dash([])
        if live > 0: chip(c, 510, y, s, live, TEAL if rev > 0 else '#313338', 0, 760)
    k = prog(t, M['undo'], .22)
    if k > 0: z = lerp(2, 1, ease_out(k)); c.save(); c.translate(510, 1210); c.rotate(.06); c.scale(z, z); burst(c, 0, 0, 330, 510, 13, '#ffffff', .3, 14, DOT_S); letter(c, 'RESTORED!', 0, 45, 150, TEAL, '#ffffff', maxw=760); c.restore()
def s_who(c, t):
    u = t - M['who']; rays(c, 510, 1000, '#7c3aed', '#9156f2', t); hero(c, 510, 1030, .85, t, 1)
    for x, y, w, l, tail, a in ((300, 490, 480, ['who made', 'this bot??'], (90, 200), .1), (720, 640, 460, ['a secret', 'studio?'], (-70, 190), .65), (330, 800, 420, ['aliens??'], (60, 130), 1.2)): bubble(c, x, y, w, l, 66, tail, back(prog(u, a, .25)))
def s_clue(c, t):
    src(c, PAPER); c.paint(); c.set_source(DOT_S); c.paint()
    for i, (lab, a) in enumerate(zip(('NAME', 'PICTURE', 'BANNER', 'BIO'), CT)):
        x, y = 270 + (i % 2) * 480, 620 + (i // 2) * 480; k = back(prog(t, a - .05, .28))
        if k <= 0: continue
        c.save(); c.translate(x, y); c.rotate((-.02, .025, .02, -.02)[i]); c.scale(k, k); c.rectangle(-220, -215, 440, 430); ink(c, ('#2fb8e6', '#ff8fb8', '#ffd21f', '#8ee07a')[i], 12, DOT_S)
        c.save(); c.rectangle(-214, -209, 428, 418); c.clip()
        if i == 0: letter(c, 'MOSS', 0, 70, 130, '#ffffff')
        elif i == 1: hero(c, 0, 190, .62, t, 0)
        elif i == 2: c.rectangle(-190, -70, 380, 190); ink(c, '#4c1d95', 9, DOT_L); text(c, "Mia's server", 0, 45, 56, '#ffffff', CF)
        else: rrect(c, -190, -90, 380, 250, 24); ink(c, '#ffffff', 9); text(c, 'I guard', 0, 10, 60, INK, CF); text(c, 'this place.', 0, 84, 60, INK, CF)
        c.restore(); c.rectangle(-220, -215, 250, 82); ink(c, '#ffffff', 9); text(c, lab, -95, -154, 54, INK, 'Anton', False); c.restore()
    k = prog(t, M['none'] + .45, .18)
    if k > 0: z = lerp(2.4, 1, ease_out(k)); c.save(); c.translate(510, 860); c.rotate(-.13); c.scale(z, z); c.rectangle(-400, -100, 800, 190); ink(c, '#ffffff', 16); letter(c, 'NO CLUES', 0, 52, 140, RED, '#ffffff', .1, maxw=720); c.restore()
def s_mask(c, t):
    src(c, '#0b0a1e'); c.paint(); k = prog(t, M['mask'], M['mia'] - M['mask']); g = cairo.RadialGradient(510, 800, 80, 510, 800, 800); g.add_color_stop_rgba(0, 1, .9, .55, .9); g.add_color_stop_rgba(1, .9, .4, .1, 0); c.set_source(g); c.paint(); c.set_source(DOT_D); c.paint()
    off = ease_in(prog(t, M['mia'] - .75, .6)); z = 1.3 + .35 * k
    if off > 0: letter(c, '?!', 510, 900, 420, YEL)
    c.save(); c.translate(510 + off * 900, 1030 - off * 800); c.rotate(off * 1.4); hero(c, 0, 0, z, t, .5); c.restore()
def s_mia(c, t):
    rays(c, 510, 850, '#ffd21f', '#ffe066', t); sh = t >= M['code'] - .1; mia(c, 510, 880 + (1 - back(prog(t, M['mia'], .35))) * 900, 1.15, t, sh)
    c.rectangle(-20, 1270, 1120, 700); ink(c, '#c2703d', 11, DOT_D); poly(c, [(250, 1290), (770, 1290), (720, 1010), (300, 1010)]); ink(c, '#cfd6e6', 11); text(c, 'Moss: online', 510, 1170, 60, INK, CF)
    if not sh: cbox(c, 510, 480, 'the server owner!', 72, back(prog(t, M['mia'] + .9, .25)), '#ffffff')
    else: bubble(c, 510, 550, 820, ['What? I can\'t', 'even code!'], 84, (60, 190), back(prog(t, M['code'], .22)))

SC = [(0, s_hook), (M['spam'] - .08, s_spam), (M['nuke'] - .08, s_nuke), (M['who'] - .08, s_who), (M['clue'] - .08, s_clue), (M['mask'] - .08, s_mask), (M['mia'] - .02, s_mia)]
def draw(c, t):
    src(c, PAPER); c.paint(); c.set_source(DOT_S); c.paint(); i = max(j for j, (a, _) in enumerate(SC) if t >= a); a, f = SC[i]
    px, py, pw, ph = 40, 372, 940, 990
    if t < M['cta'] - .05:
        k = ease_out(prog(t, a, .22)) if i else 1; sh = sum(math.exp(-(t - M[m]) * 9) * 18 for m in ('ban', 'undo') if t >= M[m])
        if i: c.save(); c.rectangle(px, py, pw, ph); c.clip(); c.translate(0, 0); SC[i - 1][1](c, a - .01); c.restore()
        c.save(); c.translate((1 - k) * 1100 * (1 if i % 2 else -1) + math.sin(t * 90) * sh, math.cos(t * 80) * sh); poly(c, [(px, py), (px + pw, py), (px + pw, py + ph), (px, py + ph)]); c.clip(); f(c, t); c.restore()
        c.rectangle(px, py, pw, ph); src(c, INK); c.set_line_width(16); c.stroke()
        # masthead: says what it is from frame 1
        c.rectangle(40, 168, 940, 184); ink(c, RED, 12, DOT_D); letter(c, 'WHO MADE THE BOT?', 510, 262, 92, YEL, maxw=890); text(c, 'Kyro: free, no-code Discord bot maker', 510, 330, 46, '#ffffff', CF)
        if tl.line_at(t): c.rectangle(130, 1392, 820, 138); ink(c, YEL, 10)
        captions(c, tl, t, y=1484, size=66, family=CF, color=INK, hi=RED, stroke=None, per=4, max_w=740)
    else:
        rays(c, 510, 800, RED, '#ff4a5c', t); u = t - M['cta']; hero(c, 510, 1290, .78, t, 1.2, ease_out(prog(u, .2, .4))); k = back(prog(u, 0, .35))
        c.save(); c.translate(510, 520); c.scale(k, k); c.rectangle(-450, -320, 900, 570); ink(c, PAPER, 14, DOT_S); letter(c, 'MAKE YOUR OWN', 0, -190, 96, YEL, maxw=820); letter(c, 'DISCORD BOT', 0, -70, 110, YEL, maxw=820); rrect(c, -420, -15, 840, 135, 24); ink(c, INK, 6); text(c, 'kyrohosting.xyz', 0, 82, 100, '#ffffff', 'Inter'); text(c, 'free plan  ·  no code', 0, 205, 66, INK, CF); c.restore()

def bed(dur):
    """caped-crusader surf: walking bass, tremolo minor guitar, brass stabs at 152 BPM; stops dead before the unmasking"""
    n = int(dur * SR) + SR; out = np.zeros(n); b = 60 / 152; roots = [40, 40, 43, 45, 40, 40, 47, 46]
    for s in range(int(dur / (b / 2)) + 2):
        t0 = s * b / 2; r = roots[(s // 8) % 8]; L = int(SR * .3); T = np.arange(L) / SR
        place(out, lowpass(osc('saw', note(r + (0, 0, 12, 0, 7, 0, 10, 7)[s % 8]), L), 700) * np.exp(-T * 9) * .3, t0)
        m = r + 24 + (0, 3, 7, 3, 10, 7, 3, 7)[s % 8]; place(out, lowpass(osc('pulse', note(m), L), 2600) * np.exp(-T * 10) * (1 + .5 * np.sin(2 * np.pi * 9 * T)) * .05, t0)
        place(out, hat() * .3, t0)
        if s % 4 == 0: place(out, kick() * .6, t0)
        if s % 4 == 2: place(out, snare() * .45, t0)
        if s % 32 in (0, 3): L = int(SR * .35); T = np.arange(L) / SR; place(out, lowpass(sum(osc('saw', note(r + 24 + q), L) for q in (0, 3, 7, 10)), 2400) * np.exp(-T * 7) * .07, t0)
    i, j = int((M['mask']) * SR), int((M['mask'] + .3) * SR); out[i:j] *= np.linspace(1, 0, j - i); out[j:int(M['mia'] * SR)] = 0
    return (out / np.max(np.abs(out)) * .6).astype(np.float32)

AUDIO = mixdown(tl, DUR, bed(DUR), 0.4)
if __name__ == '__main__':
    import sys
    print(round(DUR, 2), {k: round(v, 1) for k, v in M.items()})
    if sys.argv[1] == 'stills': stills(draw, [0.03, 2.5, M['spam'] + .9, M['ban'] + .4, M['undo'] + .5, M['who'] + 1.6, M['none'] + .9, M['mia'] - .9, M['mia'] + 1.6, M['code'] + .8, M['cta'] + 1.2], sys.argv[2], scale=.25)
    else: render(draw, DUR, sys.argv[1], AUDIO)
