"""Before/after split screen (new style, Dec 28): 'your server after winter break, before vs after one bot'. Top half BEFORE
(grey, desaturated, wobbly, rain of 'is anyone here?'), bottom half AFTER (bright, clean, springy). Three rounds:
who's still here (activity check, one button), finding who went quiet (tracking; nothing happens unless you choose),
new members (welcome journeys). Payoff: the divider wipes the BEFORE half away. Bed: two-in-one, a sad detuned piano in the
top half's moments and a bright house groove 124 BPM that takes over for the payoff."""
import math, random
from core import *

V = 'am_michael'; SP = 1.07
tl = Timeline(); tl.wait(0.1)
tl.say("Your Discord server after winter break. Before, and after one bot.", V, SP, gap=.2); tl.mark('r1'); tl.sfx('whoosh')
tl.say("Before: a huge member list. Who's actually still here?", V, SP, gap=.15); tl.mark('a1'); tl.sfx('ping')
tl.say("After: your bot posts an activity check. Members tap one button.", V, SP, gap=.25); tl.mark('r2'); tl.sfx('whoosh')
tl.say("Before: you scroll the list by hand, one name at a time.", V, SP, gap=.15); tl.mark('a2'); tl.sfx('ping')
tl.say("After: tracking shows who's gone quiet. Nothing happens to anyone unless you choose.", V, SP, gap=.25); tl.mark('r3'); tl.sfx('whoosh')
tl.say("Before: new people join to total silence.", V, SP, gap=.15); tl.mark('a3'); tl.sfx('ping')
tl.say("After: welcome journeys say hi for you.", V, SP, gap=.3); tl.mark('wipe'); tl.sfx('riser', at=tl.t - .9, gain=.6); tl.sfx('impact', at=tl.t + .25, gain=.6)
tl.wait(.3)
tl.say("Same server. One bot. With your name on it.", V, SP, gap=.3); tl.mark('cta'); tl.sfx('logo', at=tl.t + .3)
tl.say("Kyro is a free, no-code Discord bot maker. Make yours at Kyro hosting dot X Y Z.", V, SP, gap=.2)
DUR = tl.t + 1.4; M = tl.marks

TOP, MID, BOT = (300, 880), 900, (920, 1440)   # panel y-ranges
GREY, INKD = '#3a3d42', '#16181c'
BRIGHT = '#7c5cff'

def rnd(i, a, b): return random.Random(i).uniform(a, b)
NAMES = ['pixelfox', 'mango', 'deltaV', 'sunny_k', 'oreo', 'lumen', 'kiwi', 'bramble', 'nova', 'tofu', 'zed', 'quill', 'mika', 'juno']

def panel(c, y0, y1, col, lab, labcol, rnd_=0):
    c.save(); c.translate(0, 0)
    c.set_source_rgb(*hexrgb(col)); rrect(c, 40, y0, 1000, y1 - y0, 40); c.fill()
    c.set_source_rgb(*hexrgb(labcol)); rrect(c, 70, y0 + 26, 280 if lab == 'BEFORE' else 250, 70, 35); c.fill()
    text(c, lab, 210 if lab == 'BEFORE' else 195, y0 + 76, 44, '#ffffff' if lab == 'AFTER' else '#c9ccd1', 'Archivo Black', False)
    c.restore()

def member_row(c, x, y, name, col, a=1, dim=False, tag=None):
    c.set_source_rgba(*hexrgb(col), a); c.arc(x + 30, y, 26, 0, 7); c.fill()
    text(c, name, x + 74, y + 14, 38, '#9ca0a8' if dim else '#ffffff', 'Inter', True, 'left', alpha=a)
    if tag:
        tc, tt = tag; font(c, 30, 'Inter'); w = tw(c, tt) + 36
        c.set_source_rgba(*hexrgb(tc), a); rrect(c, x + 420 - w, y - 24, w, 48, 24); c.fill(); text(c, tt, x + 420 - w / 2, y + 11, 30, '#ffffff', 'Inter', True, alpha=a)

def before(c, t):
    y0, y1 = TOP; panel(c, y0, y1, GREY, 'BEFORE', '#2a2c30')
    c.save(); rrect(c, 40, y0, 1000, y1 - y0, 40); c.clip()
    rnd_ = 1 if t < M['r2'] else 2 if t < M['r3'] else 3
    if rnd_ == 1:   # endless member list, a lonely 'anyone here?'
        off = (t * 60) % 80
        for i in range(9): member_row(c, 90, y0 + 190 + i * 80 - off, NAMES[i % len(NAMES)], '#6b6f76', .9, True)
        c.set_source_rgba(0, 0, 0, .55); rrect(c, 540, y0 + 170, 460, 100, 24); c.fill(); text(c, 'anyone here?', 770, y0 + 234, 40, '#c9ccd1', 'Inter', True)
    elif rnd_ == 2:  # scrolling by hand
        off = (t - M['r2']) * 140
        for i in range(12): member_row(c, 90, y0 + 150 + i * 80 - off % 960, NAMES[(i + 3) % len(NAMES)], '#6b6f76', .9, True)
        hx, hy = 860, y0 + 300 + math.sin(t * 6) * 120
        c.set_source_rgb(*hexrgb('#e8e2d6')); c.set_line_width(16); c.set_line_cap(cairo.LINE_CAP_ROUND)
        for d in (0, 50): c.move_to(hx - 45, hy + d - 25); c.line_to(hx, hy + d + 20); c.line_to(hx + 45, hy + d - 25); c.stroke()
        c.set_line_cap(cairo.LINE_CAP_BUTT)
        text(c, '1 by 1...', 860, y0 + 120, 44, '#c9ccd1', 'Caveat', True)
    else:            # silence
        c.set_source_rgba(0, 0, 0, .35); rrect(c, 90, y0 + 150, 900, 110, 24); c.fill()
        member_row(c, 110, y0 + 205, 'new_member joined', '#6b6f76', 1, True)
        for i, s in enumerate(('...', '', '(crickets)')):
            text(c, s, 540, y0 + 360 + i * 60, 44, '#6b6f76', 'Inter', True)
    c.restore()
    c.set_source_rgb(*hexrgb('#2a2c30')); rrect(c, 70, y0 + 26, 280, 70, 35); c.fill(); text(c, 'BEFORE', 210, y0 + 76, 44, '#c9ccd1', 'Archivo Black', False)
    # rain over the grey half
    for i in range(30):
        x = (rnd(i, 0, W) + t * 40) % W; y = y0 + (rnd(i + 50, 0, 600) + t * 700) % (y1 - y0)
        c.set_source_rgba(.75, .78, .82, .25); c.set_line_width(3); c.move_to(x, y); c.line_to(x - 8, y + 28); c.stroke()

def button(c, x, y, w, h, s, col, press=0):
    c.set_source_rgb(*hexrgb(col)); rrect(c, x, y + press * 6, w, h, 18); c.fill()
    text(c, s, x + w / 2, y + h / 2 + 14 + press * 6, 40, '#ffffff', 'Inter', True)

def after(c, t):
    y0, y1 = BOT; panel(c, y0, y1, '#232444', 'AFTER', BRIGHT)
    c.save(); rrect(c, 40, y0, 1000, y1 - y0, 40); c.clip()
    if t < M['a1']:
        text(c, 'your own bot, free, no code', 540, y0 + 300, 50, '#ffffff', 'Archivo Black', False)
        text(c, 'waiting for its cue...', 540, y0 + 370, 40, '#a7a3ff', 'Caveat', True)
    elif t < M['r2'] + .2:  # activity check card + taps
        k = back(prog(t, M['a1'], .35)); c.save(); c.translate(540, y0 + 300); c.scale(k, k)
        c.set_source_rgb(*hexrgb('#2f3136')); rrect(c, -440, -160, 880, 330, 28); c.fill()
        c.set_source_rgb(*hexrgb(BRIGHT)); c.rectangle(-440, -160, 12, 330); c.fill()
        text(c, 'Activity check', -390, -90, 48, '#ffffff', 'Inter', True, 'left')
        text(c, 'Back from break? Tap below.', -390, -25, 38, '#b9bbbe', 'Inter', True, 'left')
        taps = int(max(0, t - M['a1'] - .6) * 5)
        button(c, -390, 30, 380, 96, "I'm here", '#3ba55d', press=(taps % 2))
        c.restore()
        for i in range(min(taps, 8)):  # little hearts of taps rising
            q = (t * 1.4 + i * .37) % 1
            text(c, '✓', 640 + i * 45, y0 + 420 - q * 220, 44, '#7ee2a8', 'Inter', True, alpha=1 - q)
    elif t < M['a2']:
        text(c, '...', 540, y0 + 300, 80, '#a7a3ff', 'Archivo Black', False)
    elif t < M['r3'] + .2:  # tracking list
        tags = [('#3ba55d', 'active'), ('#3ba55d', 'active'), ('#f0b232', 'quiet'), ('#3ba55d', 'active'), ('#f0b232', 'quiet')]
        for i, tg in enumerate(tags):
            a = prog(t, M['a2'] + .2 + i * .25, .3)
            if a > 0: member_row(c, 90, y0 + 150 + i * 72, NAMES[i + 2], ['#f29e4c', '#6cc4a1', '#7aa6e0', '#e8483b', '#f6c453'][i], a, False, tg)
        k = prog(t, M['a2'] + 2.6, .3)
        if k > 0:
            c.set_source_rgba(*hexrgb(BRIGHT), k); rrect(c, 560, y0 + 140, 440, 190, 24); c.fill()
            text(c, 'nothing happens', 780, y0 + 215, 40, '#ffffff', 'Inter', True, alpha=k); text(c, 'unless you choose', 780, y0 + 270, 40, '#ffffff', 'Inter', True, alpha=k)
    elif t < M['a3']:
        text(c, '...', 540, y0 + 300, 80, '#a7a3ff', 'Archivo Black', False)
    else:  # welcome journey
        c.set_source_rgba(0, 0, 0, .25); rrect(c, 90, y0 + 130, 900, 100, 24); c.fill()
        member_row(c, 110, y0 + 180, 'new_member joined', '#6cc4a1', 1)
        k = back(prog(t, M['a3'] + .5, .35))
        if k > 0:
            c.save(); c.translate(540, y0 + 360); c.scale(k, k)
            c.set_source_rgb(*hexrgb('#2f3136')); rrect(c, -440, -95, 880, 190, 28); c.fill()
            c.set_source_rgb(*hexrgb(BRIGHT)); c.arc(-370, -20, 40, 0, 7); c.fill(); text(c, 'BOT', -370, -6, 24, '#ffffff', 'Inter', True)
            text(c, 'YourBot', -305, -30, 40, '#ffffff', 'Inter', True, 'left')
            text(c, 'Welcome in! Start here →', -305, 32, 38, '#dcddde', 'Inter', True, 'left'); c.restore()
    c.restore()
    for i in range(14):  # sparkles
        x = rnd(i + 300, 80, 1000); y = rnd(i + 400, y0 + 100, y1 - 40); a = .5 + .5 * math.sin(t * 5 + i)
        c.set_source_rgba(1, 1, 1, .35 * a); c.arc(x, y, 4 + 3 * a, 0, 7); c.fill()

def hook(c, t):
    k = ease_in(prog(t, M['r1'], .3)) if t < M['r1'] + .3 else 1
    if t >= M['r1'] + .3: return False
    c.save(); c.translate(0, -900 * k)
    c.set_source_rgb(*hexrgb('#0f1014')); c.paint()
    c.set_source_rgb(*hexrgb(GREY)); c.rectangle(0, 0, W, H / 2); c.fill()
    c.set_source_rgb(*hexrgb(BRIGHT)); c.rectangle(0, H / 2, W, H / 2); c.fill()
    s = .95 + .05 * math.sin(t * 9)
    text(c, 'YOUR SERVER AFTER', W / 2, 520, 70, '#ffffff', 'Archivo Black', False)
    text(c, 'WINTER BREAK', W / 2, 640, 100, '#ffffff', 'Archivo Black', False)
    c.save(); c.translate(W / 2, H / 2); c.scale(s, s); c.set_source_rgb(*hexrgb('#ffffff')); c.arc(0, 0, 120, 0, 7); c.fill(); text(c, 'VS', 0, 34, 96, INKD, 'Archivo Black', False); c.restore()
    text(c, 'BEFORE', W / 2, 860 - 40, 60, '#c9ccd1', 'Archivo Black', False)
    text(c, 'AFTER: ONE BOT', W / 2, 1140, 60, '#ffffff', 'Archivo Black', False)
    c.set_source_rgb(*hexrgb('#0f1014')); rrect(c, 110, 1230, 860, 110, 55); c.fill()
    text(c, 'Kyro: free, no-code bot maker', W / 2, 1302, 50, '#ffffff', 'Inter', True)
    c.restore()
    return True

def draw(c, t):
    c.set_source_rgb(*hexrgb('#0f1014')); c.paint()
    if t < M['wipe']:
        text(c, 'BEFORE vs AFTER', W / 2, 200, 70, '#ffffff', 'Archivo Black', False)
        text(c, 'your own bot · free · no code', W / 2, 262, 40, '#a7a3ff', 'Inter', True)
        before(c, t); after(c, t)
        r = 1 if t < M['r2'] else 2 if t < M['r3'] else 3
        c.set_source_rgb(*hexrgb('#ffffff')); rrect(c, W / 2 - 90, MID - 28, 180, 56, 28); c.fill(); text(c, f'{r}/3', W / 2, MID + 16, 40, INKD, 'Archivo Black', False)
    else:  # payoff: the grey half is wiped away
        k = ease_io(prog(t, M['wipe'], .7))
        c.set_source_rgb(*hexrgb('#232444')); c.paint()
        g = cairo.RadialGradient(W / 2, 760, 0, W / 2, 760, 900); g.add_color_stop_rgba(0, .49, .36, 1, .55); g.add_color_stop_rgba(1, .49, .36, 1, 0); c.set_source(g); c.paint()
        if k < 1:
            c.save(); c.translate(-W * k, 0); c.set_source_rgb(*hexrgb(GREY)); c.rectangle(0, 0, W, H); c.fill()
            text(c, 'BEFORE', W / 2, 760, 140, '#6b6f76', 'Archivo Black', False); c.restore()
        kk = back(prog(t, M['wipe'] + .5, .4))
        if kk > 0:
            c.save(); c.translate(W / 2, 560); c.scale(kk, kk)
            for i, s in enumerate(('SAME SERVER.', 'ONE BOT.', 'YOUR NAME ON IT.')):
                a = prog(t, M['wipe'] + .5 + i * .7, .25)
                text(c, s, 0, -120 + i * 130, 96, '#ffffff' if i < 2 else '#ffd84d', 'Archivo Black', False, alpha=a)
            c.restore()
        k2 = prog(t, M['cta'], .4)
        if k2 > 0:
            c.save(); c.translate(W / 2, 1060); s = back(k2); c.scale(s, s)
            c.set_source_rgb(*hexrgb('#ffffff')); rrect(c, -460, -150, 920, 300, 40); c.fill()
            text(c, 'kyrohosting.xyz', 0, -20, 96, INKD, 'Archivo Black', False)
            text(c, 'free, no-code Discord bot maker', 0, 70, 46, BRIGHT, 'Inter', True); c.restore()
    if hook(c, t): pass
    captions(c, tl, t, y=1525, size=60, family='Inter', color='#ffffff', hi='#ffd84d', box=('#000000', .7), stroke=None, per=4, max_w=900)

def bed(dur):
    """sad detuned piano until the wipe, then a bright house groove 124 BPM"""
    n = int(dur * SR) + SR; out = np.zeros(n); r = np.random.default_rng(8)
    b = 60 / 124; w = M['wipe']
    sad = [57, 60, 64, 60, 53, 57, 60, 57, 55, 59, 62, 59, 52, 56, 59, 56]
    for s in range(int(w / (b)) + 1):
        L = int(SR * 1.2); T = np.arange(L) / SR; f = note(sad[s % 16])
        place(out, (np.sin(2 * np.pi * f * T) + .5 * np.sin(2 * np.pi * f * 1.007 * 2 * T)) * np.exp(-T * 3) * .1, s * b)
        if s % 2 == 0: place(out, kick() * .25, s * b)
    chords = [[60, 64, 67, 71], [57, 60, 64, 67], [62, 65, 69, 72], [55, 59, 62, 65]]
    for s in range(int((dur - w) / (b / 2)) + 4):
        t0 = w + .25 + s * b / 2; ch = chords[(s // 8) % 4]
        if s % 2 == 0: place(out, kick() * .7, t0)
        else:
            place(out, hat(True) * .25, t0); L = int(SR * .2); T = np.arange(L) / SR
            place(out, sum(osc('saw', note(m), L) for m in ch) * np.exp(-T * 14) * .04, t0)
        if s % 4 == 2: place(out, snare() * .35, t0)
    i, j = int((w - .35) * SR), int((w + .25) * SR); out[i:j] *= np.linspace(1, 0, j - i) ** 2
    return (out / np.max(np.abs(out)) * .6).astype(np.float32)

AUDIO = mixdown(tl, DUR, bed(DUR), 0.5)
if __name__ == '__main__':
    import sys
    if sys.argv[1] == 'stills': stills(draw, [0.05, M['r1'] + 1.2, M['a1'] + 2.0, M['r2'] + 1.2, M['a2'] + 3.4, M['r3'] + 1.0, M['a3'] + 1.2, M['wipe'] + 2.0, M['cta'] + 2.0], sys.argv[2], scale=.3)
    else: render(draw, DUR, sys.argv[1], AUDIO)
    print(round(DUR, 2))
