"""Style 23 (new, Dec 26 2026): TV game show stage (Bot News Network ep. 7, 'Game Night').
Hook: game-show parody ('tonight's contestant: a bored server on winter break'). Visual: curtain stage with chasing
marquee bulbs, sweeping spotlights, a contestant podium whose face goes from bored to grinning, a big board where
game tiles flip in round by round, a lightning round, then '18 mini-games' slams in with confetti.
Trend: winter break / holiday week (format only). Topic: mini-games under /play.
Facts: kyro_free, kyro_no_code, kyro_minigames, kyro_play_games."""
import math, random
import numpy as np
from core import *

V = 'am_puck'
tl = Timeline(); tl.wait(0.1)
tl.say("Bot News Network Game Night! Tonight's contestant: a bored server on winter break.", V, 1.12, gap=0.2); tl.mark('free')
tl.say("Its secret weapon? Its own bot. Made free, with no code.", V, 1.1, gap=0.3); tl.mark('r1')
tl.say("Round one: challenge a friend. Reversi, checkers, battleship.", V, 1.1, gap=0.3); tl.mark('r2')
tl.say("Round two: the whole server plays. Werewolf, bingo, crazy eights.", V, 1.1, gap=0.3); tl.mark('r3')
tl.say("Lightning round! Wordle, trivia, word chain!", V, 1.15, gap=0.3); tl.mark('big')
tl.say("That's eighteen mini-games, under slash play, with server leaderboards.", V, 1.1, gap=0.3); tl.mark('win')
tl.say("And the winner is... nobody's bored anymore.", V, 1.05, gap=0.4); tl.mark('cta')
tl.say("Play along: make your own bot free, at Kyro hosting dot X Y Z.", V, 1.05, gap=0.2)
DUR = tl.t + 1.5; M = tl.marks
tl.sfx('riser', at=0.0, gain=.3); tl.sfx('impact', at=0.15, gain=.4)
tl.sfx('powerup', at=M['free'] + .2, gain=.35)
ROUNDS = {'r1': ['REVERSI', 'CHECKERS', 'BATTLESHIP'], 'r2': ['WEREWOLF', 'BINGO', 'CRAZY 8s'], 'r3': ['WORDLE', 'TRIVIA', 'WORD CHAIN']}
LAB = {'r1': 'ROUND 1 · CHALLENGE A FRIEND', 'r2': 'ROUND 2 · THE WHOLE SERVER', 'r3': 'LIGHTNING ROUND'}
FLIP = {}
for r in ('r1', 'r2', 'r3'):
    st0, step = (.6, .4) if r == 'r3' else (1.2, .8)
    FLIP[r] = [M[r] + st0 + i * step for i in range(3)]
    tl.sfx('whistle' if r == 'r3' else 'impact', at=M[r], gain=.35)
    for a in FLIP[r]: tl.sfx('ping', at=a, gain=.5)
tl.sfx('impact', at=M['big'], gain=.6); tl.sfx('cheer', at=M['win'] + 1.3, gain=.7); tl.sfx('logo', at=M['cta'] + .15)

GOLD, PINK, CYAN, NAVY = '#fbbf24', '#f472b6', '#22d3ee', '#120a3a'
rng = random.Random(7)
CONF = [(rng.uniform(0, W), rng.uniform(-500, 0), rng.uniform(180, 360), rng.uniform(-3, 3), rng.choice([GOLD, PINK, CYAN, '#a3e635', '#ffffff'])) for _ in range(110)]

def stage(c, t):
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *hexrgb('#2a0b4a')); g.add_color_stop_rgb(1, *hexrgb('#0a0420')); c.set_source(g); c.paint()
    for i in range(14):  # curtain folds
        x = i * W / 13; c.set_source_rgba(0, 0, 0, .22 if i % 2 else .05); c.rectangle(x, 0, W / 26, 1300); c.fill()
    for j, ph in enumerate((0, 2.1)):  # sweeping spotlights
        ang = math.sin(t * .9 + ph) * .35; x0 = 200 if j == 0 else W - 200
        c.save(); c.translate(x0, -40); c.rotate(ang + (.25 if j == 0 else -.25))
        gl = cairo.LinearGradient(0, 0, 0, 1500); gl.add_color_stop_rgba(0, 1, .95, .8, .32); gl.add_color_stop_rgba(1, 1, .95, .8, 0); c.set_source(gl)
        c.move_to(-30, 0); c.line_to(30, 0); c.line_to(260, 1500); c.line_to(-260, 1500); c.close_path(); c.fill(); c.restore()
    c.set_source_rgb(*hexrgb('#1b0f3d')); c.rectangle(0, 1300, W, 260); c.fill()  # stage floor
    for i in range(9): c.set_source_rgba(1, 1, 1, .05); c.rectangle(0, 1300 + i * 30, W, 2); c.fill()

def bulbs(c, t, x, y, w, h, n=22):
    pts = []
    for i in range(n): pts.append((x + w * i / n, y))
    for i in range(n // 3): pts.append((x + w, y + h * i / (n // 3)))
    for i in range(n): pts.append((x + w - w * i / n, y + h))
    for i in range(n // 3): pts.append((x, y + h - h * i / (n // 3)))
    for i, (px, py) in enumerate(pts):
        on = (i + int(t * 10)) % 3 == 0
        c.set_source_rgba(*hexrgb(GOLD), 1 if on else .3); c.arc(px, py, 9 if on else 7, 0, 7); c.fill()

def board(c, t, r):
    x, y, w, h = 70, 330, 940, 560
    c.set_source_rgb(*hexrgb(NAVY)); rrect(c, x, y, w, h, 30); c.fill(); bulbs(c, t, x, y, w, h)
    text(c, LAB[r], W / 2, y + 90, 52 if r != 'r3' else 70, GOLD, 'Anton', False)
    for i, name in enumerate(ROUNDS[r]):
        tx = x + 50 + i * 290; ty = y + 150; tw_, th = 260, 360
        k = prog(t, FLIP[r][i], .35); sx = abs(math.cos(k * math.pi))
        front = k >= .5
        c.save(); c.translate(tx + tw_ / 2, ty + th / 2); c.scale(max(sx, .02), 1)
        c.set_source_rgb(*hexrgb('#1d4ed8' if not front else '#f8fafc')); rrect(c, -tw_ / 2, -th / 2, tw_, th, 22); c.fill()
        if not front: text(c, '?', 0, 50, 160, GOLD, 'Anton', False)
        else:
            icon(c, name, 0, -50, t)
            font(c, 40, 'Anton', False); s = 40 if tw(c, name) < 230 else 32
            text(c, name, 0, 130, s, '#0f172a', 'Anton', False)
        c.restore()

def icon(c, name, x, y, t):
    c.save(); c.translate(x, y)
    if name == 'REVERSI':
        for i in range(4):
            c.set_source_rgb(*((.05, .05, .08) if i in (0, 3) else (1, 1, 1))); c.arc(-40 + (i % 2) * 80, -40 + (i // 2) * 80, 34, 0, 7); c.fill()
            c.set_source_rgb(.3, .3, .35); c.set_line_width(3); c.arc(-40 + (i % 2) * 80, -40 + (i // 2) * 80, 34, 0, 7); c.stroke()
    elif name == 'CHECKERS':
        for i in range(16):
            c.set_source_rgb(*hexrgb('#111827' if (i + i // 4) % 2 else '#ef4444')); c.rectangle(-80 + (i % 4) * 40, -80 + (i // 4) * 40, 40, 40); c.fill()
        c.set_source_rgb(*hexrgb('#fbbf24')); c.arc(-20, -20, 16, 0, 7); c.fill(); c.set_source_rgb(1, 1, 1); c.arc(20, 20, 16, 0, 7); c.fill()
    elif name == 'BATTLESHIP':
        c.set_source_rgb(*hexrgb('#0ea5e9')); rrect(c, -90, -80, 180, 160, 14); c.fill()
        c.set_source_rgb(*hexrgb('#475569')); c.move_to(-60, 10); c.line_to(60, 10); c.line_to(40, 40); c.line_to(-40, 40); c.close_path(); c.fill(); c.rectangle(-15, -20, 30, 30); c.fill()
        c.set_source_rgb(*hexrgb('#ef4444')); c.set_line_width(8); c.move_to(30, -60); c.line_to(60, -30); c.move_to(60, -60); c.line_to(30, -30); c.stroke()
    elif name == 'WEREWOLF':
        c.set_source_rgb(*hexrgb('#1e1b4b')); rrect(c, -90, -80, 180, 160, 14); c.fill()
        c.set_source_rgb(*hexrgb('#fef3c7')); c.arc(0, -10, 50, 0, 7); c.fill()
        c.set_source_rgb(*hexrgb('#1e1b4b')); c.move_to(-50, 80); c.line_to(-30, 20); c.line_to(-10, 50); c.line_to(10, 50); c.line_to(30, 20); c.line_to(50, 80); c.close_path(); c.fill()
    elif name == 'BINGO':
        c.set_source_rgb(*hexrgb('#f472b6')); rrect(c, -80, -80, 160, 160, 12); c.fill()
        for i in range(9):
            cx_, cy_ = -50 + (i % 3) * 50, -50 + (i // 3) * 50; c.set_source_rgb(1, 1, 1); c.arc(cx_, cy_, 18, 0, 7); c.fill()
            if i in (0, 4, 8): c.set_source_rgb(*hexrgb('#7c3aed')); c.arc(cx_, cy_, 12, 0, 7); c.fill()
    elif name == 'CRAZY 8s':
        for k, rot in ((0, -.2), (1, .15)):
            c.save(); c.rotate(rot); c.set_source_rgb(1, 1, 1); rrect(c, -55 + k * 20, -80, 110, 160, 12); c.fill(); c.set_source_rgb(.6, .6, .65); c.set_line_width(3); rrect(c, -55 + k * 20, -80, 110, 160, 12); c.stroke()
            text(c, '8', k * 20, 30, 90, '#dc2626' if k else '#111827', 'Anton', False); c.restore()
    elif name == 'WORDLE':
        cols = ['#16a34a', '#ca8a04', '#64748b', '#16a34a', '#16a34a']
        for i, col in enumerate(cols): c.set_source_rgb(*hexrgb(col)); rrect(c, -95 + i * 39, -20, 34, 40, 4); c.fill()
    elif name == 'TRIVIA':
        c.set_source_rgb(*hexrgb('#7c3aed')); c.arc(0, 0, 75, 0, 7); c.fill(); text(c, '?', 0, 45, 120, '#ffffff', 'Anton', False)
    else:  # WORD CHAIN
        for i in range(3):
            c.set_source_rgb(*hexrgb(['#f59e0b', '#22c55e', '#3b82f6'][i])); c.set_line_width(14); c.save(); c.translate(-60 + i * 60, 0); c.scale(1, .7); c.arc(0, 0, 40, 0, 7); c.restore(); c.stroke()
    c.restore()

def podium(c, t, happy):
    x, y = W / 2, 1180
    c.set_source_rgb(*hexrgb('#be185d')); c.move_to(x - 170, y); c.line_to(x + 170, y); c.line_to(x + 140, y + 230); c.line_to(x - 140, y + 230); c.close_path(); c.fill()
    c.set_source_rgb(*hexrgb(GOLD)); c.rectangle(x - 170, y, 340, 16); c.fill()
    text(c, 'YOUR SERVER', x, y + 110, 46, '#ffffff', 'Anton', False)
    # the contestant: a server icon with a face
    bob = math.sin(t * (6 if happy else 1.5)) * (10 if happy else 3)
    c.set_source_rgb(*hexrgb('#5865f2')); rrect(c, x - 110, y - 230 + bob, 220, 220, 70); c.fill()
    c.set_source_rgb(1, 1, 1); ey = y - 140 + bob
    if happy:
        c.set_line_width(10); c.set_line_cap(cairo.LINE_CAP_ROUND)
        for e in (-1, 1): c.arc(x + e * 45, ey + 10, 18, math.pi, 2 * math.pi); c.stroke()
        c.arc(x, ey + 40, 45, 0.15, math.pi - 0.15); c.stroke()
    else:
        for e in (-1, 1): c.rectangle(x + e * 45 - 22, ey, 44, 10); c.fill()
        c.set_line_width(10); c.move_to(x - 35, ey + 70); c.line_to(x + 35, ey + 70); c.stroke()
        text(c, 'z', x + 140, y - 230 + bob - (t * 40) % 60, 54, '#c4b5fd', 'Anton', False)

def chip(c, x, y, s, k, bg, fg='#111827', size=46, rot=-.03):
    if k <= 0: return
    font(c, size); w = tw(c, s) + 60; c.save(); c.translate(x, y); c.rotate(rot); c.scale(max(k, .001), max(k, .001))
    c.set_source_rgba(0, 0, 0, .4); rrect(c, -w / 2 + 6, -size * 1.05 + 10, w, size * 1.8, 24); c.fill()
    c.set_source_rgb(*hexrgb(bg)); rrect(c, -w / 2, -size * 1.05, w, size * 1.8, 24); c.fill(); text(c, s, 0, size * .3, size, fg); c.restore()

def header(c, t):
    c.set_source_rgb(*hexrgb('#dc2626')); rrect(c, 60, 160, 150, 80, 14); c.fill(); text(c, 'BNN', 135, 220, 58, '#ffffff', 'Anton', False)
    text(c, 'GAME NIGHT', 235, 223, 70, GOLD, 'Anton', False, 'left')

def draw(c, t):
    stage(c, t); header(c, t)
    happy = t >= M['r1'] + .6
    if t < M['r1']:
        x, y, w, h = 70, 330, 940, 560
        c.set_source_rgb(*hexrgb(NAVY)); rrect(c, x, y, w, h, 30); c.fill(); bulbs(c, t, x, y, w, h)
        if t < M['free']:
            k = back(prog(t, -.25, .35)); c.save(); c.translate(W / 2, 540); c.scale(max(k, .001), max(k, .001))
            text(c, "TONIGHT'S CONTESTANT", 0, -80, 56, '#ffffff', 'Anton', False)
            text(c, 'a bored server', 0, 30, 92, GOLD, 'Anton', False); text(c, 'on winter break', 0, 130, 72, PINK, 'Anton', False); c.restore()
        else:
            k = back(prog(t, M['free'], .35)); c.save(); c.translate(W / 2, 540); c.scale(max(k, .001), max(k, .001))
            text(c, 'SECRET WEAPON:', 0, -40, 64, '#ffffff', 'Anton', False); text(c, 'its own bot', 0, 90, 110, CYAN, 'Anton', False); c.restore()
        podium(c, t, False)
        chip(c, W / 2, 800, 'Kyro: free, no-code Discord bot maker', back(prog(t, 2.3, .4)), '#fde047', size=42, rot=0)
    elif t < M['big']:
        r = 'r1' if t < M['r2'] else 'r2' if t < M['r3'] else 'r3'
        board(c, t, r); podium(c, t, happy)
    elif t < M['cta']:
        x, y, w, h = 70, 330, 940, 760
        c.set_source_rgb(*hexrgb(NAVY)); rrect(c, x, y, w, h, 30); c.fill(); bulbs(c, t, x, y, w, h, 26)
        k = prog(t, M['big'], .3); s = lerp(2.4, 1, ease_out(k))
        c.save(); c.translate(W / 2, 640); c.scale(s, s); text(c, '18', 0, 110, 300, GOLD, 'Anton', False, alpha=k); c.restore()
        text(c, 'MINI-GAMES', W / 2, 850, 96, '#ffffff', 'Anton', False, alpha=k)
        chip(c, W / 2, 990, '/play  ·  server leaderboards', back(prog(t, M['big'] + 1.4, .35)), CYAN, size=48, rot=0)
        if t >= M['win']:
            k2 = elastic(prog(t, M['win'] + 1.2, .7))
            c.save(); c.translate(W / 2, 1180); c.scale(max(k2, .001), max(k2, .001)); text(c, "NOBODY'S BORED", 0, 0, 100, PINK, 'Anton', False); c.restore()
            q = t - M['win'] - 1.2
            if q > 0:
                for cx_, y0, v, sw, col in CONF:
                    yy = y0 + v * q * 1.5
                    if yy < 1560: c.save(); c.translate(cx_ + math.sin(q * 3 + sw) * 30, yy); c.rotate(q * sw); c.set_source_rgb(*hexrgb(col)); c.rectangle(-10, -6, 20, 12); c.fill(); c.restore()
    else:
        k = back(prog(t, M['cta'], .45)); c.save(); c.translate(W / 2, 760); c.scale(max(k, .001), max(k, .001))
        c.set_source_rgb(*hexrgb(NAVY)); rrect(c, -470, -260, 940, 520, 40); c.fill(); bulbs(c, t, -470, -260, 940, 520)
        text(c, 'Make your own Discord bot', 0, -90, 62, '#ffffff'); text(c, 'kyrohosting.xyz', 0, 50, 102, GOLD); text(c, 'free plan · no code · 18 games', 0, 150, 46, '#e2e8f0', bold=False); c.restore()
    if t < M['cta']:
        captions(c, tl, t, y=1500, size=58, hi=GOLD, box=('#000000', 0.6), stroke=None, per=4, pop=True)

def bed(dur):
    """game-show swing, 140 BPM: shuffle hats, walking bass, bright square-wave brass stabs; stops dead before the winner"""
    n = int(dur * SR) + SR; out = np.zeros(n); b = 60 / 140
    ch = [[60, 64, 67, 70], [65, 69, 72, 75], [60, 64, 67, 70], [67, 71, 74, 77]]
    walk = [0, 4, 7, 9]
    for s in range(int(dur / (b / 2)) + 2):
        t0 = s * b / 2 + (b * .08 if s % 2 else 0); k = ch[(s // 8) % 4]; L = int(SR * b * .4); T = np.arange(L) / SR
        if s % 4 == 0: place(out, kick() * .45, t0)
        if s % 4 == 2: place(out, snare()[:int(SR * .12)] * .35, t0)
        place(out, hat(False) * (.16 if s % 2 else .08), t0)
        if s % 2 == 0: place(out, lowpass(osc('tri', note(k[0] - 24 + walk[(s // 2) % 4]), L), 900) * np.exp(-T * 4) * .45, t0)
        if s % 8 in (3, 6): place(out, lowpass(sum(osc('square', note(m), L) for m in k[:3]), 3000) * np.exp(-T * 7) * .05, t0)
        if s % 16 == 15: place(out, np.sin(2 * np.pi * note(k[3] + 12) * T) * np.exp(-T * 8) * .12, t0)
    i, e = int((M['win'] + .9) * SR), int((M['win'] + 1.25) * SR); out[i:e] *= 0.0
    return (out / np.max(np.abs(out)) * .6).astype(np.float32)

AUDIO = mixdown(tl, DUR, bed(DUR), 0.42)
if __name__ == '__main__':
    import sys
    if sys.argv[1] == 'stills': stills(draw, [0.05, 2.9, M['free'] + 1.2, FLIP['r1'][2] + .6, FLIP['r2'][2] + .6, FLIP['r3'][2] + .5, M['big'] + 2, M['win'] + 2.2, M['cta'] + 1.2], sys.argv[2], scale=.25)
    else: render(draw, DUR, sys.argv[1], AUDIO)
    print(round(DUR, 2), {k: round(v, 1) for k, v in M.items()})
