"""Cooking show (new style, Dec 28): 'today we're cooking a Discord bot'. Format twist hook: a TV kitchen, a recipe card,
ingredients drop into a mixing bowl (your name + picture, modules, 570+ commands, blocks or code), the oven timer dings and the
cloche lifts on a bot with your own name, ready for any number of servers. Tile wall + wood counter, Bungee/Caveat type,
kitchen-swing bed (ukulele-ish plucks, brushed snare, 132 BPM) that stops for the ding."""
import math, random
from core import *

V = 'af_heart'; SP = 1.08
tl = Timeline(); tl.wait(0.1)
tl.say("Today on the show, we're cooking a Discord bot.", V, SP, gap=.18); tl.mark('h2')
tl.say("No code, no oven mitts, and it's free.", V, SP, gap=.25); tl.mark('s1'); tl.sfx('whoosh')
tl.say("Step one: a name and a picture. Yours, not ours.", V, SP, gap=.2); tl.mark('s2'); tl.sfx('whoosh')
tl.say("Step two: a big scoop of modules. Tickets, levels, giveaways.", V, SP, gap=.2); tl.mark('salt')
tl.say("Season with five hundred seventy plus commands.", V, SP, gap=.22); tl.mark('s3'); tl.sfx('whoosh')
tl.say("Like it spicy? Snap blocks together, or write code. Your call.", V, SP, gap=.25); tl.mark('oven')
tl.say("Into the oven, and...", V, SP, gap=.55); tl.mark('ding'); tl.sfx('ding', gain=1.2); tl.sfx('impact', at=tl.t + .05, gain=.5)
tl.wait(.35); tl.mark('reveal')
tl.say("One bot, with your name on it, ready for any number of servers.", V, SP, gap=.3); tl.mark('cta'); tl.sfx('logo', at=tl.t + .3)
tl.say("Chef's tip: it's free, plus five dollars credit. Kyro hosting dot X Y Z.", V, SP, gap=.2)
DUR = tl.t + 1.4; M = tl.marks

CREAM, INK, RED, MINT = '#fff6e6', '#2a1d17', '#e8483b', '#bfe8d6'
BOWL_X, BOWL_Y = 540, 1080

def tiles(c, t):
    c.set_source_rgb(*hexrgb(MINT)); c.paint()
    c.set_source_rgb(*hexrgb('#a9dcc6'))
    for y in range(0, 1100, 120):
        c.rectangle(0, y, W, 6); c.fill()
        off = 60 if (y // 120) % 2 else 0
        for x in range(-off, W, 120): c.rectangle(x, y, 6, 120); c.fill()
    # studio light pools
    for x0 in (200, 880):
        g = cairo.RadialGradient(x0, 120, 0, x0, 120, 520); g.add_color_stop_rgba(0, 1, 1, .92, .55); g.add_color_stop_rgba(1, 1, 1, .92, 0)
        c.set_source(g); c.paint()
    # shelf with jars
    c.set_source_rgb(*hexrgb('#8a5a3b')); c.rectangle(60, 560, 960, 22); c.fill()
    for i, col in enumerate(('#f6c453', '#e8483b', '#6cc4a1', '#f29e4c', '#7aa6e0')):
        x = 110 + i * 190; c.set_source_rgb(*hexrgb(col)); rrect(c, x, 470, 110, 92, 18); c.fill()
        c.set_source_rgb(*hexrgb('#5b3a26')); rrect(c, x + 10, 452, 90, 24, 8); c.fill()
        c.set_source_rgba(1, 1, 1, .35); rrect(c, x + 14, 482, 18, 60, 8); c.fill()

def counter(c):
    c.set_source_rgb(*hexrgb('#c98b57')); c.rectangle(0, 1180, W, H - 1180); c.fill()
    c.set_source_rgb(*hexrgb('#e0a671')); c.rectangle(0, 1180, W, 34); c.fill()
    c.set_source_rgba(.45, .25, .12, .25)
    for y in (1290, 1380, 1500, 1640, 1780): c.rectangle(0, y, W, 5); c.fill()

def bowl(c, t, wob=0):
    c.save(); c.translate(BOWL_X, BOWL_Y); c.rotate(wob)
    c.set_source_rgba(0, 0, 0, .18); c.save(); c.scale(1, .22); c.arc(0, 560, 330, 0, 7); c.restore(); c.fill()
    c.move_to(-330, 0); c.curve_to(-320, 210, 320, 210, 330, 0); c.close_path()
    g = cairo.LinearGradient(-330, 0, 330, 0); g.add_color_stop_rgb(0, *hexrgb('#e8483b')); g.add_color_stop_rgb(.5, *hexrgb('#ff7a62')); g.add_color_stop_rgb(1, *hexrgb('#c2372c'))
    c.set_source(g); c.fill()
    c.save(); c.scale(1, .2); c.arc(0, 0, 330, 0, 7); c.restore(); c.set_source_rgb(*hexrgb('#9e2a21')); c.fill()
    c.save(); c.scale(1, .2); c.arc(0, 0, 330, 0, 7); c.restore(); c.set_source_rgb(*hexrgb('#ffd2c4')); c.set_line_width(10); c.stroke()
    c.restore()

def card(c, x, y, w, h, label, col, rot=0, sub=None):
    c.save(); c.translate(x, y); c.rotate(rot)
    c.set_source_rgba(0, 0, 0, .2); rrect(c, -w / 2 + 8, -h / 2 + 10, w, h, 22); c.fill()
    c.set_source_rgb(*hexrgb(col)); rrect(c, -w / 2, -h / 2, w, h, 22); c.fill()
    c.set_source_rgb(*hexrgb(INK)); c.set_line_width(6); rrect(c, -w / 2, -h / 2, w, h, 22); c.stroke()
    text(c, label, 0, 18 if not sub else 0, 50, INK, 'Archivo Black', False)
    if sub: text(c, sub, 0, 52, 34, INK, 'Inter', True)
    c.restore()

def avatar(c, x, y, r):
    c.set_source_rgb(*hexrgb('#5865f2')); c.arc(x, y, r, 0, 7); c.fill()
    c.set_source_rgb(*hexrgb('#ffffff')); rrect(c, x - r * .55, y - r * .38, r * 1.1, r * .76, r * .25); c.fill()
    c.set_source_rgb(*hexrgb('#5865f2')); c.arc(x - r * .24, y, r * .12, 0, 7); c.fill(); c.arc(x + r * .24, y, r * .12, 0, 7); c.fill()
    c.set_source_rgb(*hexrgb('#ffffff')); c.set_line_width(r * .08); c.move_to(x, y - r * .38); c.line_to(x, y - r * .62); c.stroke(); c.arc(x, y - r * .68, r * .09, 0, 7); c.fill()

# ingredients: (mark, drop offset, draw fn)
def ing_name(c, x, y, rot): card(c, x, y, 330, 130, 'YOUR NAME', '#fff1a8', rot)
def ing_pic(c, x, y, rot):
    c.save(); c.translate(x, y); c.rotate(rot); c.set_source_rgb(*hexrgb(INK)); c.arc(0, 0, 92, 0, 7); c.fill(); avatar(c, 0, 0, 84); c.restore()
def jar(label, col):
    def f(c, x, y, rot):
        c.save(); c.translate(x, y); c.rotate(rot)
        c.set_source_rgb(*hexrgb(col)); rrect(c, -125, -80, 250, 170, 30); c.fill(); c.set_source_rgb(*hexrgb(INK)); c.set_line_width(6); rrect(c, -125, -80, 250, 170, 30); c.stroke()
        c.set_source_rgb(*hexrgb('#5b3a26')); rrect(c, -105, -112, 210, 40, 12); c.fill()
        c.set_source_rgb(*hexrgb(CREAM)); rrect(c, -105, -30, 210, 76, 12); c.fill(); text(c, label, 0, 20, 40 if len(label) < 8 else 31, INK, 'Archivo Black', False); c.restore()
    return f
def ing_spicy(c, x, y, rot):
    c.save(); c.translate(x, y); c.rotate(rot)
    c.set_source_rgb(*hexrgb('#d62f1f')); c.move_to(-170, -20); c.curve_to(-60, -90, 120, -60, 175, 60); c.curve_to(90, 10, -60, 40, -170, 30); c.close_path(); c.fill()
    c.set_source_rgb(*hexrgb('#2f9e44')); c.set_line_width(18); c.set_line_cap(cairo.LINE_CAP_ROUND); c.move_to(-165, 5); c.line_to(-215, -35); c.stroke(); c.set_line_cap(cairo.LINE_CAP_BUTT)
    c.restore()
    card(c, x, y + 120, 520, 110, 'BLOCKS or CODE', '#ffd6cc', -rot)

DROPS = [('s1', 0.25, ing_name, -320), ('s1', 1.35, ing_pic, 300),
         ('s2', 1.2, jar('TICKETS', '#6cc4a1'), -300), ('s2', 1.9, jar('LEVELS', '#f6c453'), 0), ('s2', 2.5, jar('GIVEAWAYS', '#7aa6e0'), 300),
         ('s3', 0.9, ing_spicy, 0)]

def falling(c, t):
    """each ingredient pops up above the bowl, hangs for a beat, then drops in"""
    for m, off, f, dx in DROPS:
        t0 = M[m] + off; k = t - t0
        if k < 0 or k > 2.2: continue
        if k < .35: y = lerp(-250, 760, back(k / .35)); x = BOWL_X + dx; s = 1
        elif k < 1.55: y = 760 + math.sin((k - .35) * 6) * 6; x = BOWL_X + dx; s = 1
        else:
            q = ease_in(prog(k, 1.55, .55)); y = lerp(760, BOWL_Y + 40, q); x = lerp(BOWL_X + dx, BOWL_X + dx * .2, q); s = 1 - .55 * q
        c.save(); c.translate(x, y); c.scale(s, s); f(c, 0, 0, math.sin(k * 3 + dx) * .06); c.restore()

SPRINKLE = [(random.Random(i).uniform(-260, 260), random.Random(i + 99).uniform(0, 1.4), random.Random(i + 7).choice(('#e8483b', '#6cc4a1', '#f6c453', '#7aa6e0', '#ffffff'))) for i in range(70)]
def salt(c, t):
    k = t - M['salt']
    if k < 0 or k > 3.2: return
    a = min(1, k * 4) * min(1, (3.2 - k) * 3)
    sx, sy = BOWL_X + 140 + math.sin(k * 14) * 30, 620 + math.cos(k * 14) * 10
    c.save(); c.translate(sx, sy); c.rotate(2.5 + math.sin(k * 14) * .2)
    c.set_source_rgba(*hexrgb('#f2f2f2'), a); rrect(c, -70, -120, 140, 240, 40); c.fill(); c.set_source_rgba(*hexrgb('#7c8a96'), a); rrect(c, -70, -150, 140, 60, 24); c.fill(); c.restore()
    for x, d, col in SPRINKLE:
        q = (k - d) % 1.4
        if k < d: continue
        c.set_source_rgba(*hexrgb(col), a); c.arc(BOWL_X + x * .6 + 40, 700 + q * 380, 9, 0, 7); c.fill()
    c.save(); c.translate(BOWL_X, 660); c.rotate(-.04)
    sc = back(prog(t, M['salt'] + .1, .35)) * a
    if sc > 0:
        c.scale(sc, sc); c.set_source_rgb(*hexrgb(INK)); rrect(c, -330, -70, 660, 140, 30); c.fill()
        text(c, '570+ COMMANDS', 0, 26, 74, '#fff1a8', 'Bungee', False)
    c.restore()

def cloche_scene(c, t):
    """the ding: bowl is gone, a plate with a cloche, which lifts on your bot"""
    k = prog(t, M['reveal'] - .1, .6)
    c.set_source_rgba(0, 0, 0, .2); c.save(); c.scale(1, .2); c.arc(BOWL_X, 1205 * 5, 420, 0, 7); c.restore(); c.fill()
    c.set_source_rgb(*hexrgb('#ffffff')); c.save(); c.scale(1, .24); c.arc(BOWL_X, 1170 / .24, 420, 0, 7); c.restore(); c.fill()
    c.set_source_rgb(*hexrgb('#dfe6ea')); c.save(); c.scale(1, .24); c.arc(BOWL_X, 1170 / .24, 330, 0, 7); c.restore(); c.fill()
    # the bot's profile card standing on the plate
    if k > 0:
        s = back(k); c.save(); c.translate(BOWL_X, 900); c.scale(s, s)
        c.set_source_rgba(0, 0, 0, .25); rrect(c, -380 + 10, -300 + 14, 760, 560, 44); c.fill()
        c.set_source_rgb(*hexrgb('#2b2d31')); rrect(c, -380, -300, 760, 560, 44); c.fill()
        c.set_source_rgb(*hexrgb('#f29e4c')); rrect(c, -380, -300, 760, 170, 44); c.fill(); c.rectangle(-380, -180, 760, 50); c.fill()
        c.set_source_rgb(*hexrgb('#2b2d31')); c.arc(-230, -110, 108, 0, 7); c.fill(); avatar(c, -230, -110, 92)
        text(c, 'YourBot', -110, 40, 76, '#ffffff', 'Archivo Black', False, 'left')
        c.set_source_rgb(*hexrgb('#5865f2')); rrect(c, 250, -8, 100, 56, 12); c.fill(); text(c, 'BOT', 300, 34, 34, '#ffffff', 'Inter', True)
        for i, s_ in enumerate(('your name + picture', 'any number of servers')):
            kk = prog(t, M['reveal'] + .9 + i * 1.1, .3)
            if kk > 0:
                c.set_source_rgba(*hexrgb('#3ba55d'), kk); rrect(c, -330, 90 + i * 84, 660, 68, 34); c.fill()
                text(c, '✓ ' + s_, 0, 138 + i * 84, 42, '#ffffff', 'Inter', True, alpha=kk)
        c.restore()
    # cloche lifting away
    lift = ease_in(prog(t, M['reveal'] - .1, .5)) * 1400
    if lift < 1300:
        c.save(); c.translate(BOWL_X, 1150 - lift); c.rotate(-.3 * lift / 1400)
        c.move_to(-360, 0); c.curve_to(-360, -440, 360, -440, 360, 0); c.close_path()
        g = cairo.LinearGradient(-360, 0, 360, 0); g.add_color_stop_rgb(0, *hexrgb('#9aa7b0')); g.add_color_stop_rgb(.4, *hexrgb('#f4f7f9')); g.add_color_stop_rgb(1, *hexrgb('#7d8a93'))
        c.set_source(g); c.fill(); c.set_source_rgb(*hexrgb('#6c7880')); c.arc(0, -340, 40, 0, 7); c.fill(); c.restore()

def timer(c, t):
    k = t - M['oven']
    if k < 0 or t > M['reveal'] + .2: return
    s = back(prog(k, 0, .3)); c.save(); c.translate(870, 330); c.scale(s, s); c.rotate(math.sin(t * 40) * .08 if t >= M['ding'] else 0)
    c.set_source_rgb(*hexrgb('#f6c453')); c.arc(0, 0, 120, 0, 7); c.fill(); c.set_source_rgb(*hexrgb(INK)); c.set_line_width(8); c.arc(0, 0, 120, 0, 7); c.stroke()
    a = -math.pi / 2 + min(1, k / max(.1, M['ding'] - M['oven'])) * 2 * math.pi
    c.move_to(0, 0); c.line_to(math.cos(a) * 92, math.sin(a) * 92); c.stroke(); c.restore()
    if t >= M['ding']: text(c, 'DING!', 820, 690, 110, RED, 'Bungee', False)

def header(c, t):
    # hook, from frame 1
    if t < M['s1'] + .3:
        k = ease_in(prog(t, M['s1'], .3)); c.save(); c.translate(W / 2, 330 - 700 * k); c.rotate(-.025)
        c.set_source_rgb(*hexrgb(RED)); rrect(c, -480, -190, 960, 330, 34); c.fill()
        c.set_source_rgb(*hexrgb(CREAM)); c.set_line_width(8); rrect(c, -458, -168, 916, 286, 26); c.stroke()
        text(c, "TODAY WE'RE COOKING", 0, -70, 64, CREAM, 'Bungee', False); text(c, 'A DISCORD BOT', 0, 40, 104, '#fff1a8', 'Bungee', False)
        c.restore()
        kk = back(prog(t, M['h2'] - .1, .3))
        if kk > 0:
            c.save(); c.translate(W / 2, 640); c.scale(kk, kk); c.rotate(.03)
            c.set_source_rgb(*hexrgb(INK)); rrect(c, -440, -62, 880, 124, 62); c.fill()
            text(c, 'Kyro: free, no-code bot maker', 0, 18, 50, '#ffffff', 'Inter', True); c.restore()
        return
    # recipe step chip + show name
    step = 1 if t < M['s2'] else 2 if t < M['s3'] else 3
    if t < M['oven']:
        text(c, 'THE NO-CODE KITCHEN', W / 2, 230, 58, INK, 'Bungee', False)
        c.set_source_rgb(*hexrgb(INK)); rrect(c, W / 2 - 170, 262, 340, 74, 37); c.fill(); text(c, f'STEP {step}/3', W / 2, 316, 48, '#fff1a8', 'Bungee', False)
        text(c, 'free · no code', W / 2, 400, 46, RED, 'Caveat', True)

def endcard(c, t):
    k = prog(t, M['cta'], .4)
    if k <= 0: return
    c.set_source_rgba(*hexrgb(RED), .94 * k); c.rectangle(0, 0, W, 600); c.fill()
    c.save(); c.translate(W / 2, 330); s = back(k); c.scale(s, s)
    text(c, "CHEF'S TIP", 0, -140, 52, '#fff1a8', 'Bungee', False)
    text(c, 'kyrohosting.xyz', 0, -40, 104, CREAM, 'Archivo Black', False)
    text(c, 'free plan + $5 credit', 0, 60, 58, CREAM, 'Inter', True)
    text(c, 'make your own Discord bot · no code', 0, 130, 42, '#ffd6cc', 'Inter', True)
    c.restore()

def draw(c, t):
    tiles(c, t); counter(c)
    if t < M['reveal'] - .1:
        wob = math.sin(t * 30) * .03 * max(0, 1 - min([abs(t - (M[m] + off + 2.0)) for m, off, _, _ in DROPS]) * 4)
        falling(c, t); bowl(c, t, wob); salt(c, t)
        if t >= M['oven']:  # bowl slides into the oven glow
            c.set_source_rgba(1, .55, .2, .25 * prog(t, M['oven'], .6)); c.paint()
    else:
        cloche_scene(c, t)
    timer(c, t); header(c, t); endcard(c, t)
    ln = tl.line_at(t)
    if ln and ln['caption']: c.set_source_rgba(*hexrgb(INK), .82); rrect(c, 60, 1395, 960, 125, 30); c.fill()
    captions(c, tl, t, y=1482, size=64, family='Inter', color='#ffffff', hi='#f6c453', stroke=None, per=4, max_w=900)

def bed(dur):
    """kitchen swing: plucked ukulele-ish chords, walking bass, brushed snare, 132 BPM; stops dead for the ding"""
    n = int(dur * SR) + SR; out = np.zeros(n); b = 60 / 132; r = np.random.default_rng(5)
    chords = [[60, 64, 67, 72], [57, 60, 64, 69], [62, 65, 69, 72], [55, 59, 62, 67]]
    walk = [48, 52, 55, 57, 45, 48, 52, 53, 50, 53, 57, 59, 43, 47, 50, 52]
    for s in range(int(dur / (b / 2)) + 4):
        t0 = s * b / 2 + (.06 if s % 2 else 0); bar = s // 8; ch = chords[bar % 4]
        if s % 2 == 0:
            L = int(SR * .5); T = np.arange(L) / SR; m = walk[(s // 2) % 16]
            place(out, np.sin(2 * np.pi * note(m - 12) * T) * np.exp(-T * 6) * .35, t0)
        if s % 8 in (1, 3, 4, 6):
            L = int(SR * .35); T = np.arange(L) / SR
            for j, m in enumerate(ch): place(out, lowpass(osc('saw', note(m), L), 2600) * np.exp(-T * 12) * .045, t0 + j * .012)
        if s % 4 == 2: place(out, lowpass(r.standard_normal(int(SR * .18)), 5000) * np.exp(-np.arange(int(SR * .18)) / SR * 22) * .25, t0)
        place(out, hat() * .1, t0)
        if s % 8 == 0: place(out, kick() * .45, t0)
    i, j, e = int((M['ding'] - .45) * SR), int((M['ding'] - .3) * SR), int((M['reveal'] + .1) * SR)
    out[i:j] *= np.linspace(1, 0, j - i); out[j:e] = 0
    return (out / np.max(np.abs(out)) * .6).astype(np.float32)

AUDIO = mixdown(tl, DUR, bed(DUR), 0.5)
if __name__ == '__main__':
    import sys
    if sys.argv[1] == 'stills': stills(draw, [0.05, M['h2'] + .8, M['s1'] + 1.6, M['s2'] + 2.6, M['salt'] + 1.2, M['s3'] + 1.3, M['ding'] + .1, M['reveal'] + 2.5, M['cta'] + 1.8], sys.argv[2], scale=.3)
    else: render(draw, DUR, sys.argv[1], AUDIO)
    print(round(DUR, 2))
