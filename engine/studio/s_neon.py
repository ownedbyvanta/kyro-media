"""Style 4: flat neon glow + synthwave, kinetic typography cut on the beat. No voice at all
(experiment: built for sound-off viewers; text carries everything). Topic: branding, your bot wears your name."""
import math
import numpy as np
from core import *

BPM = 120; B = 60 / BPM
PINK, CYAN, YEL, PUR = '#ff3ea5', '#22d3ee', '#fde047', '#a855f7'
# (start beat, length in beats, card)
CARDS = [(0, 5, 'hook'), (5, 5, 'wears'), (10, 6, 'rename'), (16, 5, 'parts'), (21, 4, 'never'), (25, 4, 'cmds'), (29, 4, 'free'), (33, 6, 'cta')]
DUR = 39 * B + 0.4
tl = Timeline()
for s, l, _ in CARDS[1:]: tl.sfx('whoosh', at=s * B - 0.15, gain=0.6)
tl.sfx('glitch', at=0.05); tl.sfx('glitch', at=10 * B + 2.2, gain=0.7); tl.sfx('logo', at=33 * B + 0.4)

def neon(c, s, x, y, size, col, family='Inter', flick=1.0, align='center', tilt=0.0):
    font(c, size, family)
    w = tw(c, s); x0 = x - w / 2 if align == 'center' else x
    c.save(); c.translate(x0, y)
    if tilt: c.rotate(tilt)
    c.move_to(0, 0); c.text_path(s)
    c.set_source_rgba(*hexrgb(col), 0.95 * flick); c.set_line_width(size * 0.09); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke_preserve()
    c.set_source_rgba(1, 1, 1, 0.92 * flick); c.set_line_width(size * 0.025); c.stroke()
    c.restore(); return w

def flicker(t, t0, seed=1):
    d = t - t0
    if d < 0: return 0
    if d > 0.5: return 1
    return 1 if math.sin(d * 97 + seed * 13) + math.sin(d * 151 + seed) > -0.3 else 0.12

def backdrop(c, t):
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *hexrgb('#07010f')); g.add_color_stop_rgb(0.62, *hexrgb('#1a0533')); g.add_color_stop_rgb(1, *hexrgb('#07010f'))
    c.set_source(g); c.paint()
    hy = 1400
    # striped sun
    c.save(); c.arc(W / 2, hy, 300, math.pi, 2 * math.pi); c.clip()
    sg = cairo.LinearGradient(0, hy - 300, 0, hy); sg.add_color_stop_rgb(0, *hexrgb(YEL)); sg.add_color_stop_rgb(1, *hexrgb(PINK)); c.set_source(sg); c.paint()
    c.set_source_rgb(*hexrgb('#1a0533'))
    for i in range(7):
        yy = hy - 150 + i * 22 + (t * 30) % 22; c.rectangle(0, yy, W, 4 + i * 1.5); c.fill()
    c.restore()
    # perspective grid
    c.set_source_rgba(*hexrgb(PUR), 0.7); c.set_line_width(2.5)
    for i in range(-12, 13):
        c.move_to(W / 2 + i * 22, hy); c.line_to(W / 2 + i * 260, H); c.stroke()
    ph = (t / B) % 1
    for k in range(12):
        z = (k + 1 - ph) / 12; y = hy + (H - hy) * z ** 2.2
        c.move_to(0, y); c.line_to(W, y); c.stroke()

def pulse(t):  # kick on every beat
    return 1 + 0.035 * math.exp(-((t / B) % 1) * 7)

def card_hook(c, t, k):
    neon(c, 'the bot in', W / 2, 430, 92, CYAN, flick=flicker(t, 0.0, 1))
    neon(c, 'your server', W / 2, 545, 92, CYAN, flick=flicker(t, 0.25, 2))
    neon(c, 'is wearing', W / 2, 700, 92, PINK, flick=flicker(t, 0.9, 3))
    neon(c, "someone else's", W / 2, 815, 92, PINK, flick=flicker(t, 1.2, 4))
    neon(c, 'name.', W / 2, 960, 130, YEL, 'Anton', flick=flicker(t, 1.7, 5))

def tag(c, x, y, name, col, av, a=1):
    c.set_source_rgba(*hexrgb(col), 0.9 * a); c.set_line_width(6); rrect(c, x - 400, y - 120, 800, 240, 60); c.stroke()
    c.set_line_width(6); c.arc(x - 270, y, 80, 0, 7); c.stroke()
    neon(c, av, x - 270, y + 32, 90, col, 'Anton')
    neon(c, name, x - 140, y + 30, 86, '#ffffff', 'Inter', align='left')
    font(c, 40); c.set_source_rgba(*hexrgb(col), a); rrect(c, x + 230, y - 100, 120, 54, 14); c.fill()
    text(c, 'BOT', x + 290, y - 60, 34, '#07010f')

def card_wears(c, t, k):
    neon(c, 'every message,', W / 2, 420, 80, CYAN, flick=flicker(t, 5 * B, 6))
    neon(c, 'every embed:', W / 2, 520, 80, CYAN, flick=flicker(t, 5 * B + 0.4, 7))
    tag(c, W / 2, 800, 'SomeBot', '#94a3b8', 'S')
    neon(c, 'their bot. their name.', W / 2, 1080, 70, PINK, flick=flicker(t, 5 * B + 1.4, 8))

def card_rename(c, t, k):
    t0 = 10 * B; old, new = 'SomeBot', 'CRUMBS'
    d = t - t0
    if d < 0.9: name, col, av = old[:max(0, len(old) - int(d / 0.12))], '#94a3b8', 'S'
    elif d < 1.8: name, col, av = new[:int((d - 0.9) / 0.13) + 1], PINK, 'C'
    else: name, col, av = new, YEL, 'C'
    neon(c, 'so make your own.', W / 2, 460, 86, CYAN, flick=flicker(t, t0, 9))
    tag(c, W / 2, 800, name + ('|' if d < 1.8 and int(t * 6) % 2 else ''), col, av)
    if d > 1.9:
        for i in range(12):  # sparkle burst
            a = i / 12 * 6.283; r = 200 + 260 * ease_out(prog(t, t0 + 1.9, 0.7))
            c.set_source_rgba(*hexrgb(YEL), 1 - prog(t, t0 + 1.9, 0.9)); c.arc(W / 2 + math.cos(a) * r * 1.6, 800 + math.sin(a) * r, 8, 0, 7); c.fill()
        neon(c, 'yours.', W / 2, 1100, 120, YEL, 'Anton', flick=flicker(t, t0 + 2.0, 10))

def card_parts(c, t, k):
    t0 = 16 * B
    neon(c, 'your', W / 2, 400, 90, CYAN, flick=flicker(t, t0, 11))
    for i, (w_, col) in enumerate((('name', PINK), ('picture', YEL), ('banner', CYAN), ('bio', PUR))):
        kk = back(prog(t, t0 + 0.35 + i * B * 0.75, 0.35))
        c.save(); c.translate(W / 2, 560 + i * 150); c.scale(kk, kk); neon(c, w_, 0, 0, 104, col, 'Anton'); c.restore()

def card_never(c, t, k):
    t0 = 21 * B
    neon(c, "and it never", W / 2, 560, 92, CYAN, flick=flicker(t, t0, 12))
    neon(c, 'says "Kyro".', W / 2, 690, 92, PINK, flick=flicker(t, t0 + 0.3, 13))
    neon(c, 'not once.', W / 2, 860, 72, YEL, flick=flicker(t, t0 + 1.1, 14))

def card_cmds(c, t, k):
    t0 = 25 * B; n = int(450 * ease_out(prog(t, t0, 1.4)))
    neon(c, f'{n}+', W / 2, 720, 260, YEL, 'Anton', flick=flicker(t, t0, 15))
    neon(c, 'commands ready', W / 2, 860, 80, CYAN, flick=flicker(t, t0 + 0.3, 16))

def card_free(c, t, k):
    t0 = 29 * B
    neon(c, 'free plan.', W / 2, 600, 130, PINK, 'Anton', flick=flicker(t, t0, 17))
    neon(c, '+ $5 credit', W / 2, 780, 96, YEL, flick=flicker(t, t0 + 0.6, 18))
    neon(c, 'when you sign up', W / 2, 880, 64, CYAN, flick=flicker(t, t0 + 0.9, 19))

def card_cta(c, t, k):
    t0 = 33 * B
    neon(c, 'build yours', W / 2, 560, 100, CYAN, flick=flicker(t, t0, 20))
    c.save(); c.translate(W / 2, 760); s = pulse(t); c.scale(s, s)
    neon(c, 'kyrohosting.xyz', 0, 0, 116, PINK, 'Anton', flick=flicker(t, t0 + 0.4, 21))
    c.restore()
    neon(c, 'link in bio', W / 2, 900, 60, YEL, flick=flicker(t, t0 + 1.0, 22))

FN = {n: globals()['card_' + n] for _, _, n in CARDS}

def draw(c, t):
    backdrop(c, t)
    for s, l, name in CARDS:
        a, b = s * B, (s + l) * B
        if a <= t < b or (name == 'cta' and t >= a):
            out = prog(t, b - 0.12, 0.12) if name != 'cta' else 0
            c.save(); s_ = pulse(t); c.translate(W / 2, 700); c.scale(s_, s_ * (1 - out)); c.translate(-W / 2, -700)
            FN[name](c, t, prog(t, a, b - a)); c.restore()
            break
    # scanlines for the CRT feel
    c.set_source_rgba(0, 0, 0, 0.12)
    for y in range(0, H, 6): c.rectangle(0, y, W, 2)
    c.fill()

AUDIO = mixdown(tl, DUR, music('synthwave', DUR, bpm=BPM), 0.95)
if __name__ == '__main__':
    import sys
    render(draw, DUR, sys.argv[1], AUDIO, post=lambda b, t: glow(b, 1.3, 30))
    print(round(DUR, 2))
