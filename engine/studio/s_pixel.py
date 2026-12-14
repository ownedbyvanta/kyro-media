"""Style 2: 8-bit pixel game. Hook: format twist ('X, but it's a video game'). Each step of making a bot is a level.
Topic: no code, free plan, your branding, 450+ commands."""
import math
import numpy as np
from core import *

PW, PH, S = 270, 480, 4          # pixel canvas, upscaled 4x with nearest-neighbour
PIX = 'Press Start 2P'
SKY = ['#5c94fc', '#2a1b5c', '#ff7b54', '#120c2a']

ROBOT = ["....XXXX....", "...X....X...", "..XWWWWWWX..", ".XWBBBBBBWX.", ".XWBCWWCBWX.", ".XWBBBBBBWX.", "..XWWWWWWX..",
         ".XXWWKKWWXX.", "XWXWWKKWWXWX", "XWXWWWWWWXWX", "..XWWWWWWX..", "..XW.XX.WX..", "..XX....XX.."]
BUG = ["..X......X..", "...X....X...", "..XXXXXXXX..", ".XXRRXXRRXX.", "XXXRRXXRRXXX", "XXXXXXXXXXXX", "X.XXXXXXXX.X", "X.X......X.X", "...XX..XX..."]
GHOST = ["...XXXXXX...", ".XXGGGGGGXX.", "XGGGGGGGGGGX", "XGGKGGGGKGGX", "XGGKGGGGKGGX", "XGGGGGGGGGGX", "XGGGGGGGGGGX", "XGXGGXXGGXGX", "X.X..X..X.X."]
COIN = [".XXX.", "XYYYX", "XYWYX", "XYYYX", ".XXX."]

def sprite(c, rows, x, y, pal, flip=False):
    for j, row in enumerate(rows):
        for i, ch in enumerate(row[::-1] if flip else row):
            if ch == '.': continue
            c.set_source_rgb(*hexrgb(pal.get(ch, '#ff00ff'))); c.rectangle(int(x) + i, int(y) + j, 1, 1); c.fill()

tl = Timeline()
V = 'am_fenrir'
tl.wait(0.3); tl.sfx('blip', at=0.3)
tl.say("Making a Discord bot, but it's a video game.", V, 1.08, gap=0.35); tl.mark('l1'); tl.sfx('powerup')
tl.say("Level one. The boss is: learning to code.", V, 1.1, gap=0.15); tl.mark('skip')
tl.say("Skip it. Everything's set up from a dashboard.", V, 1.1, gap=0.3); tl.mark('l2'); tl.sfx('powerup')
tl.say("Level two. The monthly hosting bill.", V, 1.1, gap=0.15); tl.mark('free')
tl.say("Free plan. One bot, every module.", V, 1.08, gap=0.3); tl.mark('l3'); tl.sfx('powerup')
tl.say("Level three. Give it your name and your face.", V, 1.1, gap=0.3); tl.mark('bonus'); tl.sfx('powerup')
tl.say("Bonus round. Four hundred fifty plus commands.", V, 1.1, gap=0.3); tl.mark('win')
tl.say("Bot online. Level complete.", V, 1.05, gap=0.35); tl.mark('cta'); tl.sfx('logo', at=tl.t + 0.2)
tl.say("Player two? Start free at Kyro hosting dot X Y Z.", V, 1.08, gap=0.2)
DUR = tl.t + 1.4; M = tl.marks
for k in ('skip', 'free'): tl.sfx('blip', at=M[k] + 0.4)
for i in range(10): tl.sfx('blip', at=M['bonus'] + 0.5 + i * 0.22, gain=0.5)
tl.sfx('ding', at=M['win'])

PAL = {'X': '#111111', 'W': '#f1f5f9', 'B': '#1e3a8a', 'C': '#38bdf8', 'K': '#0ea5e9', 'R': '#ef4444', 'G': '#e5e7eb', 'Y': '#facc15'}
BRAND = dict(PAL, W='#fde047', B='#7c2d12', C='#fb923c', K='#f97316')  # after 'your name and face': recoloured bot

def level_name(t):
    if t < M['l1']: return None
    for k, n in (('cta', None), ('win', 'COMPLETE'), ('bonus', 'BONUS'), ('l3', 'LEVEL 3'), ('l2', 'LEVEL 2'), ('l1', 'LEVEL 1')):
        if t >= M[k]: return n

def scene(c, t):
    # sky + parallax
    lvl = 0 if t < M['l2'] else (1 if t < M['l3'] else (2 if t < M['bonus'] else 3))
    c.set_source_rgb(*hexrgb(SKY[lvl % 4])); c.paint()
    scroll = t * 40
    for i in range(6):  # pixel clouds / stars
        x = (i * 61 - scroll * 0.3) % (PW + 40) - 20
        c.set_source_rgb(*hexrgb('#ffffff' if lvl in (0, 2) else '#fde68a'))
        if lvl in (0, 2): c.rectangle(int(x), 60 + i * 23 % 70, 18, 4); c.rectangle(int(x) + 3, 57 + i * 23 % 70, 10, 3); c.fill()
        else: c.rectangle(int(x), 40 + i * 37 % 120, 1, 1); c.fill()
    for i in range(8):  # hills
        x = (i * 50 - scroll * 0.6) % (PW + 60) - 30
        c.set_source_rgb(*hexrgb(['#3a8a3a', '#3b2a7a', '#b4503a', '#2a2050'][lvl]))
        for k in range(14): c.rectangle(int(x) + k, 330 - min(k, 14 - k) * 3, 1, 60); c.fill()
    # ground
    for i in range(PW // 8 + 2):
        x = (i * 8 - scroll) % (PW + 8) - 8
        c.set_source_rgb(*hexrgb('#c84c0c')); c.rectangle(int(x), 360, 8, 120); c.fill()
        c.set_source_rgb(*hexrgb('#fca044')); c.rectangle(int(x), 360, 7, 1); c.rectangle(int(x), 368, 1, 7); c.fill()
    # player
    branded = t >= M['l3'] + 1.0
    px, py = 40, 360 - 39
    if M['skip'] + 0.2 <= t < M['skip'] + 1.6:  # jump over the boss
        k = prog(t, M['skip'] + 0.2, 1.4); py -= math.sin(k * math.pi) * 90; px = lerp(40, 200, k)
    elif t >= M['skip'] + 1.6 and t < M['l2']: px = 200 - 160 * prog(t, M['skip'] + 1.6, 0.6)
    bob = int(math.sin(t * 12) * 1) if t > M['l1'] else 0
    c.save(); c.translate(px, py + bob); c.scale(3, 3)
    sprite(c, ROBOT, 0, 0, BRAND if branded else PAL)
    c.restore()
    # boss: learning to code
    if M['l1'] <= t < M['l2']:
        hit = t >= M['skip'] + 1.0
        a = 1 - prog(t, M['skip'] + 1.0, 0.5)
        if a > 0:
            c.save(); c.translate(150, 300); c.scale(5, 5)
            if not hit or int(t * 20) % 2: sprite(c, BUG, 0, 0, PAL)
            c.restore()
    if M['l2'] <= t < M['l3']:
        a = 1 - prog(t, M['free'] + 0.4, 0.5)
        if a > 0 and (t < M['free'] + 0.4 or int(t * 20) % 2):
            c.save(); c.translate(160, 250 + math.sin(t * 3) * 10); c.scale(3, 3); sprite(c, GHOST, 0, 0, PAL); c.restore()
    if M['bonus'] <= t < M['win']:
        for i in range(10):
            k = prog(t, M['bonus'] + 0.4 + i * 0.22, 0.8)
            if 0 < k < 1:
                c.save(); c.translate(80 + (i * 37) % 160, lerp(80, 300, k)); c.scale(2, 2); sprite(c, COIN, 0, 0, PAL); c.restore()
    if t >= M['win']:  # fireworks
        for b in range(4):
            k = (t - M['win'] - b * 0.35) % 1.4 / 1.4
            cx, cy = 50 + b * 60, 90 + (b % 2) * 50
            for i in range(10):
                a = i / 10 * 6.283; r = k * 40
                c.set_source_rgb(*hexrgb(['#facc15', '#38bdf8', '#f472b6', '#4ade80'][b])); c.rectangle(int(cx + math.cos(a) * r), int(cy + math.sin(a) * r), 2, 2); c.fill()

small = cairo.ImageSurface(cairo.FORMAT_ARGB32, PW, PH)

def hud_box(c, x, y, w, h):
    c.set_source_rgb(0, 0, 0); c.rectangle(x - 6, y - 6, w + 12, h + 12); c.fill()
    c.set_source_rgb(1, 1, 1); c.rectangle(x, y, w, h); c.fill()
    c.set_source_rgb(0, 0, 0); c.rectangle(x + 6, y + 6, w - 12, h - 12); c.fill()

def draw(c, t):
    sc = cairo.Context(small); sc.set_antialias(cairo.ANTIALIAS_NONE); scene(sc, t); small.flush()
    pat = cairo.SurfacePattern(small); pat.set_filter(cairo.FILTER_NEAREST)
    c.save(); c.scale(S, S); c.set_source(pat); c.paint(); c.restore()
    # title screen (hook): readable in frame 1
    if t < M['l1']:
        hud_box(c, 90, 250, 900, 380)
        text(c, 'MAKING A', W / 2, 360, 52, '#ffffff', PIX, False)
        text(c, 'DISCORD BOT', W / 2, 450, 66, '#facc15', PIX, False)
        text(c, "BUT IT'S A GAME", W / 2, 540, 46, '#38bdf8', PIX, False)
        if int(t * 2.5) % 2 == 0: text(c, 'PRESS START', W / 2, 760, 40, '#ffffff', PIX, False)
    # HUD
    if t >= M['l1']:
        text(c, 'BOT 1UP', 60, 230, 30, '#ffffff', PIX, False, 'left')
        coins = 0 if t < M['bonus'] else min(450, int(450 * prog(t, M['bonus'] + 0.4, 2.4)))
        text(c, f'CMDS {coins:03d}+' if coins else 'CMDS 000', W - 120, 230, 30, '#facc15', PIX, False, 'right')
    ln = level_name(t)
    banner = {'LEVEL 1': ('LEVEL 1', 'BOSS: LEARN TO CODE'), 'LEVEL 2': ('LEVEL 2', 'BOSS: HOSTING BILL'),
              'LEVEL 3': ('LEVEL 3', 'YOUR NAME + FACE'), 'BONUS': ('BONUS', '450+ COMMANDS'), 'COMPLETE': ('LEVEL', 'COMPLETE!')}.get(ln)
    if banner:
        c.set_source_rgba(0, 0, 0, 0.55); c.rectangle(0, 320, W, 190); c.fill()
        text(c, banner[0], W / 2, 400, 64, '#ffffff', PIX, False)
        text(c, banner[1], W / 2, 480, 36, '#facc15', PIX, False)
    # power-up labels
    for key, lab in (('skip', 'NO CODE NEEDED'), ('free', 'FREE PLAN: $0')):
        if M[key] + 0.4 <= t < M[key] + 2.4:
            k = prog(t, M[key] + 0.4, 2.0); text(c, lab, W / 2, 1000 - 120 * k, 40, '#4ade80', PIX, False, alpha=1 - k ** 3)
    if M['l3'] + 1.0 <= t < M['bonus']:
        text(c, 'CRUMBS', 58 * S + 18, 1230, 30, '#fde047', PIX, False, 'center')
        text(c, '<- your bot', 58 * S + 120, 1330, 24, '#ffffff', PIX, False, 'left')
    if t >= M['cta']:
        hud_box(c, 90, 520, 900, 420)
        text(c, 'PLAYER 2?', W / 2, 640, 60, '#ffffff', PIX, False)
        text(c, 'kyrohosting.xyz', W / 2, 750, 46, '#facc15', PIX, False)
        text(c, 'FREE PLAN', W / 2, 840, 30, '#4ade80', PIX, False)
        text(c, '+ $5 CREDIT ON SIGN-UP', W / 2, 890, 26, '#38bdf8', PIX, False)
    else:
        captions(c, tl, t, y=1560, size=40, family=PIX, hi='#facc15', per=3, pop=False, max_w=940)

AUDIO = mixdown(tl, DUR, music('chip', DUR, bpm=150), 0.45)
if __name__ == '__main__':
    import sys
    render(draw, DUR, sys.argv[1], AUDIO)
    print(round(DUR, 2))
