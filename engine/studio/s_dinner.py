"""Style 21 (new, Dec 23 2026): overhead Christmas dinner table. Hook: curiosity gap, 'every mod in your server is at
Christmas dinner tonight... so who's watching chat?' (builds on the movie-night reel). Visual: top-down flat table, three
phones face down that flip over one by one to show what the bot is handling. Topic: mods away: moderation, anti-nuke with restore."""
import math, random
from core import *

V = 'af_heart'
tl = Timeline()
tl.wait(0.1)
tl.say("Every mod in your server is at Christmas dinner tonight.", V, 1.08, gap=0.15); tl.mark('q')
tl.say("So who's watching chat? Your own bot. Free to make, no code.", V, 1.06, gap=0.25); tl.mark('p1'); tl.sfx('ping', at=tl.t - .1)
tl.say("Phone one buzzes: drama in general. Moderation's on it before the gravy's passed.", V, 1.08, gap=0.25); tl.mark('p2'); tl.sfx('ping', at=tl.t - .1)
tl.say("Phone two: someone starts deleting channels.", V, 1.06, gap=0.15); tl.mark('fix'); tl.sfx('shield', at=tl.t + .1, gain=.7)
tl.say("Anti-nuke kicks in and restores them.", V, 1.06, gap=0.35); tl.mark('p3'); tl.sfx('ping', at=tl.t - .15)
tl.say("Phone three? Grandma, asking what a Discord is.", V, 1.04, gap=0.4); tl.mark('brand')
tl.say("Your bot, your name, every module, on the free plan.", V, 1.06, gap=0.2); tl.mark('cta'); tl.sfx('logo', at=tl.t + .2)
tl.say("Make yours at Kyro hosting dot X Y Z.", V, 1.04, gap=0.2)
DUR = tl.t + 1.4; M = tl.marks

CLOTH, CLOTH2, WOOD = '#9f1239', '#be123c', '#5b3a24'
GOLD, CREAM, INK, GREEN = '#f5c451', '#fff7ed', '#1f2937', '#166534'
rng = random.Random(5)
SPARK = [(rng.random() * W, rng.uniform(380, 1300), rng.uniform(2, 5), rng.random() * 6) for _ in range(40)]
PHONES = {'p1': (250, 1020, -.12), 'p2': (830, 1000, .1), 'p3': (540, 1190, .03)}

def plate(c, x, y, r=120):
    c.set_source_rgba(0, 0, 0, .25); c.arc(x + 8, y + 12, r, 0, 7); c.fill()
    c.set_source_rgb(*hexrgb('#f8fafc')); c.arc(x, y, r, 0, 7); c.fill()
    c.set_source_rgb(*hexrgb('#e2e8f0')); c.arc(x, y, r * .72, 0, 7); c.fill()
    c.set_source_rgb(*hexrgb(GOLD)); c.set_line_width(5); c.arc(x, y, r * .92, 0, 7); c.stroke()
    c.set_source_rgb(*hexrgb('#94a3b8')); c.set_line_width(10); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(x - r - 30, y - 60); c.line_to(x - r - 30, y + 60); c.stroke(); c.move_to(x + r + 30, y - 60); c.line_to(x + r + 30, y + 60); c.stroke()

def turkey(c, x, y, t):
    c.set_source_rgba(0, 0, 0, .25); c.save(); c.translate(x + 10, y + 14); c.scale(1.25, 1); c.arc(0, 0, 170, 0, 7); c.restore(); c.fill()
    c.set_source_rgb(*hexrgb('#e5e7eb')); c.save(); c.translate(x, y); c.scale(1.25, 1); c.arc(0, 0, 170, 0, 7); c.restore(); c.fill()
    c.set_source_rgb(*hexrgb('#4ade80'))
    for i in range(10): a = i * .628; c.arc(x + math.cos(a) * 175, y + math.sin(a) * 135, 26, 0, 7); c.fill()
    c.set_source_rgb(*hexrgb('#b45309')); c.save(); c.translate(x, y); c.scale(1.2, .9); c.arc(0, 0, 110, 0, 7); c.restore(); c.fill()
    c.set_source_rgb(*hexrgb('#d97706')); c.save(); c.translate(x - 14, y - 16); c.scale(1.1, .7); c.arc(0, 0, 80, 0, 7); c.restore(); c.fill()
    for dx in (-1, 1):
        c.set_source_rgb(*hexrgb('#b45309')); c.arc(x + dx * 120, y + 60, 34, 0, 7); c.fill()
        c.set_source_rgb(*hexrgb('#fff7ed')); c.arc(x + dx * 150, y + 84, 14, 0, 7); c.fill()
    for i in range(3):  # steam
        u = (t * .5 + i / 3) % 1; c.set_source_rgba(1, 1, 1, .35 * (1 - u)); c.set_line_width(10)
        xx = x - 50 + i * 50; c.move_to(xx, y - 80 - u * 160); c.curve_to(xx + 25, y - 110 - u * 160, xx - 25, y - 140 - u * 160, xx, y - 170 - u * 160); c.stroke()

def candle(c, x, y, t, i):
    c.set_source_rgba(0, 0, 0, .25); c.arc(x + 6, y + 8, 34, 0, 7); c.fill()
    c.set_source_rgb(*hexrgb(GOLD)); c.arc(x, y, 34, 0, 7); c.fill(); c.set_source_rgb(*hexrgb(CREAM)); c.arc(x, y, 20, 0, 7); c.fill()
    f = 1 + .12 * math.sin(t * 17 + i * 2) + .08 * math.sin(t * 29 + i)
    g = cairo.RadialGradient(x, y, 0, x, y, 120 * f); g.add_color_stop_rgba(0, 1, .85, .4, .35); g.add_color_stop_rgba(1, 1, .8, .3, 0)
    c.set_source(g); c.arc(x, y, 120 * f, 0, 7); c.fill()
    c.set_source_rgb(*hexrgb('#fb923c')); c.arc(x, y, 11 * f, 0, 7); c.fill(); c.set_source_rgb(*hexrgb('#fef08a')); c.arc(x, y, 6 * f, 0, 7); c.fill()

def screen(c, which, t):
    """content of a phone screen, drawn in a 300 x 560 box centred on 0,0"""
    c.set_source_rgb(*hexrgb('#313338')); rrect(c, -150, -280, 300, 560, 30); c.fill()
    c.set_source_rgb(*hexrgb('#1e1f22')); rrect(c, -150, -280, 300, 80, 30); c.fill(); c.rectangle(-150, -230, 300, 30); c.fill()
    if which == 'p1':
        text(c, '# general', -126, -228, 30, '#f2f3f5', align='left')
        msgs = [('jay', 'ok who started this', '#f472b6'), ('kai', 'YOU did', '#60a5fa'), ('jay', 'did NOT', '#f472b6')]
        for i, (n, s, col) in enumerate(msgs):
            k = prog(t, M['q'] + 1.6 + i * .5, .2); y = -150 + i * 92
            if k <= 0: continue
            c.set_source_rgb(*hexrgb(col)); c.arc(-112, y, 22, 0, 7); c.fill()
            text(c, n, -80, y - 6, 26, col, align='left'); text(c, s, -80, y + 26, 24, '#dbdee1', bold=False, align='left')
        k = back(prog(t, M['p1'] + 2.2, .35))
        if k > 0:
            c.save(); c.translate(0, 170); c.scale(k, k); c.set_source_rgb(*hexrgb('#5865f2')); rrect(c, -130, -70, 260, 140, 20); c.fill()
            text(c, 'MODERATION', 0, -18, 30, '#ffffff'); text(c, 'calm again', 0, 26, 32, '#c7d2fe'); c.restore()
    elif which == 'p2':
        text(c, 'channels', -126, -228, 30, '#f2f3f5', align='left')
        chans = ['# general', '# memes', '# events', '# gifts']
        gone = prog(t, M['p2'] + .9, 1.4); back_ = prog(t, M['fix'] + .4, 1.2)
        for i, s in enumerate(chans):
            vis = 1 - clamp(gone * 4 - i) + clamp(back_ * 4 - i)
            vis = clamp(vis)
            y = -150 + i * 70
            if vis > 0:
                c.set_source_rgba(*hexrgb('#404249'), vis); rrect(c, -130, y - 30, 260, 54, 10); c.fill()
                text(c, s, -110, y + 8, 30, '#dbdee1', align='left', alpha=vis)
        k = back(prog(t, M['fix'] + .2, .35))
        if k > 0:
            c.save(); c.translate(0, 190); c.scale(k, k); c.set_source_rgb(*hexrgb('#16a34a')); rrect(c, -130, -70, 260, 140, 20); c.fill()
            text(c, 'ANTI-NUKE', 0, -18, 32, '#ffffff'); text(c, 'restored', 0, 26, 32, '#bbf7d0'); c.restore()
        elif gone > 0:
            text(c, 'deleting...', 0, 200, 34, '#f87171', alpha=.6 + .4 * math.sin(t * 9))
    else:
        text(c, 'Grandma', -126, -228, 30, '#f2f3f5', align='left')
        k = back(prog(t, M['p3'] + .5, .35))
        if k > 0:
            c.save(); c.translate(0, -60); c.scale(k, k); c.set_source_rgb(*hexrgb('#4e5058')); rrect(c, -130, -90, 260, 180, 24); c.fill()
            text(c, 'what is a', 0, -24, 34, '#ffffff', bold=False); text(c, 'discord', 0, 22, 34, '#ffffff', bold=False)
            text(c, 'is it a toy', 0, 66, 26, '#b5bac1', bold=False); c.restore()
        if t > M['p3'] + 1.2: text(c, 'typing...', -110, 160, 26, '#949ba4', bold=False, align='left')

def phone(c, which, t):
    x, y, ang = PHONES[which]
    flip = prog(t, M[which] - .05, .45)  # 0 = face down, 1 = face up
    buzz = math.sin(t * 70) * 6 * (1 - prog(t, M[which] - .35, .35)) if M[which] - .7 < t < M[which] else 0
    focus = which == ('p1' if t < M['p2'] else 'p2' if t < M['p3'] else 'p3' if t < M['brand'] else None)
    z = lerp(1, 2.3, ease_io(prog(t, M[which] + .2, .5))) if focus else (lerp(2.3, 1, ease_io(prog(t, {'p1': M['p2'], 'p2': M['p3'], 'p3': M['brand']}[which], .4))) if flip >= 1 else 1)
    tx = lerp(x, 540, ease_io(prog(t, M[which] + .2, .5))) if focus else x
    ty = lerp(y, 830, ease_io(prog(t, M[which] + .2, .5))) if focus else y
    if not focus and flip >= 1: tx, ty = lerp(540, x, ease_io(prog(t, {'p1': M['p2'], 'p2': M['p3'], 'p3': M['brand']}[which], .4))), lerp(830, y, ease_io(prog(t, {'p1': M['p2'], 'p2': M['p3'], 'p3': M['brand']}[which], .4)))
    sx = abs(math.cos(flip * math.pi)) or .02
    c.save(); c.translate(tx + buzz, ty); c.rotate(ang * (0 if focus else 1)); c.scale(z * .62, z * .62)
    c.set_source_rgba(0, 0, 0, .35); rrect(c, -160 + 14, -300 + 20, 320, 600, 44); c.fill()
    c.scale(sx, 1)
    c.set_source_rgb(*hexrgb('#111827')); rrect(c, -165, -300, 330, 600, 46); c.fill()
    if flip < .5:  # phone back
        c.set_source_rgb(*hexrgb('#374151')); rrect(c, -150, -285, 300, 570, 38); c.fill()
        c.set_source_rgb(*hexrgb('#1f2937')); rrect(c, -120, -255, 110, 130, 30); c.fill()
        if M[which] - .7 < t < M[which] + .2:
            c.set_source_rgba(.35, .4, 1, .5 + .5 * math.sin(t * 20)); c.set_line_width(10); rrect(c, -172, -307, 344, 614, 50); c.stroke()
    else:
        screen(c, which, t)
    c.restore()

def draw(c, t):
    c.set_source_rgb(*hexrgb(WOOD)); c.paint()
    c.set_source_rgb(*hexrgb(CLOTH)); rrect(c, 40, 150, 1000, 1420, 60); c.fill()
    c.set_source_rgba(*hexrgb(CLOTH2), .6)
    for i in range(9): c.rectangle(40 + i * 120, 150, 50, 1420); c.fill()
    c.set_source_rgba(*hexrgb(GOLD), .8); c.set_line_width(6); rrect(c, 70, 180, 940, 1360, 44); c.stroke()
    # runner, plates, centrepiece
    c.set_source_rgb(*hexrgb(GREEN)); c.rectangle(380, 150, 320, 1420); c.fill()
    c.set_source_rgba(*hexrgb(GOLD), .9); c.set_line_width(5); c.rectangle(398, 150, 284, 1420); c.stroke()
    for x, y in ((190, 760), (890, 740), (540, 1420)): plate(c, x, y)
    turkey(c, 540, 650, t)
    for i, (x, y) in enumerate(((380, 430), (700, 430), (380, 900), (700, 900))): candle(c, x, y, t, i)
    for x, y, r, ph in SPARK:
        c.set_source_rgba(1, .92, .6, .35 + .35 * math.sin(t * 3 + ph)); c.arc(x, y, r, 0, 7); c.fill()
    # who's at the table: name cards of the mods
    for (x, y, s) in ((190, 600, 'MOD: jay'), (890, 580, 'MOD: priya'), (540, 1300, 'MOD: sam')):
        c.set_source_rgb(*hexrgb(CREAM)); rrect(c, x - 95, y - 30, 190, 56, 10); c.fill(); text(c, s, x, y + 9, 28, INK)
    # phones, the focused one drawn last
    order = sorted(PHONES, key=lambda w: (M[w] <= t, M[w]))
    for w in order: phone(c, w, t)
    # hook on screen from frame 1
    dim = .0 if t < M['q'] else .25
    c.set_source_rgba(.07, .03, .05, .82); c.rectangle(0, 160, W, 230 if t >= M['q'] else 180); c.fill()
    if t < M['q']:
        text(c, 'every mod is at', W / 2, 238, 62, '#ffffff'); text(c, 'Christmas dinner', W / 2, 316, 72, GOLD)
    else:
        text(c, "so who's watching chat?", W / 2, 240, 64, '#ffffff')
        k = back(prog(t, M['q'] + .9, .35))
        if k > 0:
            c.save(); c.translate(W / 2, 328); c.scale(k, k); font(c, 50); w = tw(c, 'your own bot · free · no code') + 50
            c.set_source_rgb(*hexrgb('#22c55e')); rrect(c, -w / 2, -44, w, 66, 18); c.fill(); text(c, 'your own bot · free · no code', 0, 6, 50, '#052e16'); c.restore()
    # payoff: brand card
    if M['brand'] <= t < M['cta']:
        k = max(.001, back(prog(t, M['brand'], .45))); c.save(); c.translate(W / 2, 800); c.scale(k, k)
        c.set_source_rgba(0, 0, 0, .35); rrect(c, -420 + 10, -200 + 14, 840, 400, 40); c.fill()
        c.set_source_rgb(*hexrgb(CREAM)); rrect(c, -420, -200, 840, 400, 40); c.fill()
        c.set_source_rgb(*hexrgb('#5865f2')); c.arc(-260, -40, 90, 0, 7); c.fill(); text(c, 'YOUR', -260, -50, 34, '#ffffff'); text(c, 'BOT', -260, -6, 34, '#ffffff')
        text(c, 'your name', 90, -80, 54, INK); text(c, 'every module', 90, -10, 54, INK); text(c, 'free plan', 90, 60, 54, '#be123c')
        text(c, 'mods: still eating', 0, 160, 38, '#64748b', bold=False); c.restore()
    if t < M['cta']:
        captions(c, tl, t, y=1470, size=70, color='#ffffff', hi=GOLD, stroke='#000000', per=3, max_w=880)
    else:
        k = max(.001, back(prog(t, M['cta'], .5))); c.save(); c.translate(W / 2, 820); c.scale(k, k)
        c.set_source_rgba(0, 0, 0, .35); rrect(c, -470 + 10, -230 + 14, 940, 460, 40); c.fill()
        c.set_source_rgb(*hexrgb(CREAM)); rrect(c, -470, -230, 940, 460, 40); c.fill()
        c.set_source_rgba(*hexrgb(GOLD), 1); c.set_line_width(6); rrect(c, -445, -205, 890, 410, 30); c.stroke()
        text(c, 'Make your own Discord bot', 0, -90, 60, INK); text(c, 'kyrohosting.xyz', 0, 30, 104, '#be123c'); text(c, 'free plan  ·  no code', 0, 120, 48, '#334155'); c.restore()
    c.set_source_rgb(*hexrgb('#2a1a10')); c.rectangle(0, 1570, W, H); c.fill()

def bed(dur):
    """fireside jingle: celesta melody, sleigh bells, pizzicato bass, 116 BPM; drops out for the channel deletions"""
    n = int(dur * SR) + SR; out = np.zeros(n); b = 60 / 116; r = np.random.default_rng(9)
    ch = [[60, 64, 67], [57, 60, 64], [65, 69, 72], [67, 71, 74]]
    mel = [76, 0, 79, 0, 77, 76, 74, 0, 72, 0, 74, 76, 0, 0, 72, 0, 69, 0, 72, 0, 77, 76, 74, 0, 71, 0, 74, 0, 79, 0, 0, 0]
    bells = signal.lfilter(*signal.butter(2, 6000 / (SR / 2), 'high'), r.standard_normal(int(SR * .12))) * np.exp(-np.arange(int(SR * .12)) / SR * 26)
    for s in range(int(dur / (b / 2)) + 2):
        t0 = s * b / 2; k = ch[(s // 8) % 4]; L = int(SR * .8); T = np.arange(L) / SR
        if mel[s % 32]: f = note(mel[s % 32]); place(out, (np.sin(2 * np.pi * f * T) + .3 * np.sin(2 * np.pi * 3 * f * T) * np.exp(-T * 12)) * np.exp(-T * 5) * .14, t0)
        if s % 2 == 0: place(out, osc('tri', note(k[(s // 2) % 3] - 12), L) * np.exp(-T * 11) * .25, t0)
        if s % 8 == 0: place(out, osc('tri', note(k[0] - 24), L) * np.exp(-T * 4) * .3, t0)
        place(out, bells * (.26 if s % 2 == 0 else .12), t0)
        if s % 4 == 2: place(out, kick() * .25, t0)
    i, j, e = int((M['p2'] + .6) * SR), int((M['p2'] + .9) * SR), int((M['fix'] + .1) * SR); out[i:j] *= np.linspace(1, 0, j - i); out[j:e] *= .08
    return (out / np.max(np.abs(out)) * .6).astype(np.float32)

AUDIO = mixdown(tl, DUR, bed(DUR), 0.42)
if __name__ == '__main__':
    import sys
    if sys.argv[1] == 'stills': stills(draw, [0.05, 2.2, M['q'] + 1.6, M['p1'] + 2.6, M['p2'] + 1.6, M['fix'] + 1.2, M['p3'] + 1.4, M['brand'] + 1.2, M['cta'] + 1.5], sys.argv[2], scale=.25)
    else: render(draw, DUR, sys.argv[1], AUDIO)
    print(round(DUR, 2), {k: round(v, 1) for k, v in M.items()})
