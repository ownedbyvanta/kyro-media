"""Phone POV mock UI (style 3 family). Video 2026-12-22-one-bot-four-servers (foundation A, builds on legacy-6ca189b6,
'Nobody in my server knows my bot isn't mine': confession hooks had the best Instagram watch share in W52).
Hook: confession / curiosity gap ('all four of my servers share one bot'). Christmas-week dressing in the knitting server.
Facts: kyro_free, kyro_no_code, kyro_any_servers, kyro_modules (levels, welcome journeys, giveaways), kyro_branding."""
import math, random
import numpy as np
from core import *

V = 'af_bella'
tl = Timeline(); tl.wait(0.15)
tl.say("confession: all four of my discord servers share one bot.", V, 1.05, gap=0.2); tl.mark('free')
tl.say("it was free, and I didn't write a single line of code.", V, 1.08, gap=0.25); tl.mark('s1')
tl.say("the gaming server thinks it's theirs.", V, 1.05, gap=0.25); tl.mark('s2')
tl.say("the study server thinks it's theirs.", V, 1.05, gap=0.25); tl.mark('s3')
tl.say("my grandma's knitting server? also thinks it's theirs.", V, 1.05, gap=0.35); tl.mark('reveal')
tl.say("one bot can join as many servers as you want. no fee per server.", V, 1.08, gap=0.2); tl.mark('brand')
tl.say("and it's got my name and my picture, on all of them.", V, 1.05, gap=0.3); tl.mark('cta')
tl.say("make yours free, at Kyro hosting dot X Y Z.", V, 1.02, gap=0.2)
DUR = tl.t + 1.6; M = tl.marks
for k in ('s1', 's2', 's3'): tl.sfx('whoosh', at=M[k] - 0.1, gain=0.35); tl.sfx('ping', at=M[k] + 0.2, gain=0.45); tl.sfx('pop', at=M[k] + 1.15, gain=0.4)
tl.sfx('impact', at=M['reveal'] - 0.05, gain=0.45); tl.sfx('powerup', at=M['brand'], gain=0.35); tl.sfx('logo', at=M['cta'] + 0.15)
for i in range(4): tl.sfx('blip', at=0.35 + i * 0.22, gain=0.4)

BG, PANEL, RAIL, TXT, MUTED, ORANGE = '#313338', '#2b2d31', '#1e1f22', '#dbdee1', '#949ba4', '#f97316'
SERVERS = [('P', 'Pixel Raid', '#5865f2', 'gaming'), ('S', 'Study Hall', '#16a34a', 'study'), ('K', "Grandma's Knitting Club", '#db2777', 'knitting'), ('M', 'Meme Vault', '#eab308', 'memes')]
SCENES = [  # server index, channel, bot message, member reply
    (0, 'general', 'GG Alex, you hit level 5!', ('Alex', '#38bdf8', 'our bot is the best bot')),
    (1, 'welcome', 'Welcome to Study Hall, Sam! Good luck with finals.', ('Sam', '#a3e635', 'wait, this server has its own bot??')),
    (2, 'giveaways', 'Giveaway: one ball of festive yarn. Winner: Doris!', ('Doris', '#f9a8d4', 'what a lovely bot, dear')),
]
rng = random.Random(3); SNOW = [(rng.random() * W, rng.random() * H, rng.uniform(3, 8), rng.uniform(40, 110)) for _ in range(70)]

def avatar(c, x, y, r, col, letter, k=1):
    c.set_source_rgb(*hexrgb(col)); c.arc(x, y, r * k, 0, 7); c.fill(); text(c, letter, x, y + r * 0.38 * k, r * 1.05 * k, '#ffffff')

def bot_face(c, x, y, r):
    c.set_source_rgb(*hexrgb(ORANGE)); c.arc(x, y, r, 0, 7); c.fill(); c.set_source_rgb(*hexrgb('#431407'))
    rrect(c, x - r * .62, y - r * .42, r * 1.24, r * .78, r * .3); c.fill(); c.set_source_rgb(*hexrgb('#fed7aa'))
    for e in (-1, 1): c.arc(x + e * r * .28, y - r * .05, r * .13, 0, 7); c.fill()

def status_bar(c):
    text(c, '9:41', 90, 80, 38, '#ffffff', align='left'); c.set_source_rgb(1, 1, 1)
    for i in range(4): c.rectangle(880 + i * 14, 70 - i * 7, 9, 10 + i * 7); c.fill()
    rrect(c, 950, 52, 64, 30, 8); c.set_line_width(3); c.stroke(); c.rectangle(955, 57, 40, 20); c.fill()

def rail(c, active, t):
    c.set_source_rgb(*hexrgb(RAIL)); c.rectangle(0, 110, 170, H); c.fill()
    for i, (l, name, col, _) in enumerate(SERVERS):
        y = 250 + i * 160
        if i == active: c.set_source_rgb(1, 1, 1); rrect(c, 0, y - 50, 12, 100, 6); c.fill()
        c.set_source_rgb(*hexrgb(col)); rrect(c, 40, y - 52, 104, 104, 34 if i == active else 52); c.fill(); text(c, l, 92, y + 18, 52, '#ffffff')

def msg(c, x, y, name, col, body, tag=False, k=1, face=False):
    if k <= 0: return y
    c.save(); c.translate(x, y + (1 - k) * 40)
    if face: bot_face(c, 40, 40, 40)
    else: avatar(c, 40, 40, 40, col, name[0])
    text(c, name, 105, 30, 42, col, align='left')
    if tag: font(c, 42); bx = 105 + tw(c, name) + 14; c.set_source_rgb(*hexrgb('#5865f2')); rrect(c, bx, 2, 76, 36, 8); c.fill(); text(c, 'BOT', bx + 38, 30, 24, '#ffffff')
    font(c, 44, 'Inter', False); lines = wrap(c, body, 700)
    for j, l in enumerate(lines): text(c, l, 105, 92 + j * 56, 44, TXT, bold=False, align='left')
    c.restore(); return y + 120 + 56 * len(lines)

def server(c, t, i):
    si, ch, body, (rn, rc, rb) = SCENES[i]; t0 = M[('s1', 's2', 's3')[i]]
    c.set_source_rgb(*hexrgb(BG)); c.paint(); rail(c, si, t); status_bar(c)
    c.set_source_rgb(*hexrgb(PANEL)); c.rectangle(170, 110, W - 170, 130); c.fill()
    text(c, '# ' + ch, 210, 172, 44, '#ffffff', align='left'); text(c, SERVERS[si][1], 210, 218, 30, MUTED, bold=False, align='left')
    if si == 2:  # Christmas week in grandma's server
        for x, y, r, v in SNOW: c.set_source_rgba(1, 1, 1, .5); c.arc(170 + (x + math.sin(t + y) * 20) % (W - 170), (y + t * v) % H, r, 0, 7); c.fill()
    y = 420
    y = msg(c, 200, y, 'BISCUIT', ORANGE, body, tag=True, k=back(prog(t, t0 + .15, .3)), face=True) + 30
    msg(c, 200, y, rn, rc, rb, k=back(prog(t, t0 + .7, .3)))
    k = back(prog(t, t0 + 1.15, .3))  # 'thinks it's theirs' sticker
    if k > 0: c.save(); c.translate(600, 1120); c.rotate(-.06); c.scale(k, k); box(c, -330, -70, 660, 140, 30, '#fde047'); text(c, "thinks it's THEIR bot", 0, 18, 54, '#111827'); c.restore()

def box(c, x, y, w, h, r, col, sh=12):
    c.set_source_rgba(0, 0, 0, .4); rrect(c, x + sh * .5, y + sh, w, h, r); c.fill(); c.set_source_rgb(*hexrgb(col)); rrect(c, x, y, w, h, r); c.fill()

def hub(c, t, after=False):
    """one bot in the middle, wired to all four servers"""
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *hexrgb('#1e1b4b')); g.add_color_stop_rgb(1, *hexrgb('#0b0d12')); c.set_source(g); c.paint(); status_bar(c)
    cx, cy = W / 2, 700
    pos = [(cx - 300, cy - 300), (cx + 300, cy - 300), (cx - 300, cy + 300), (cx + 300, cy + 300)]
    for i, ((l, name, col, _), (x, y)) in enumerate(zip(SERVERS, pos)):
        k = back(prog(t, 0.05 + i * 0.2, .3))
        if k <= 0.02: continue
        dash = (t * 160) % 60; c.set_source_rgba(1, .6, .2, .8 * min(1, k)); c.set_line_width(8); c.set_dash([30, 30], -dash); c.move_to(cx, cy); c.line_to(x, y); c.stroke(); c.set_dash([])
        c.save(); c.translate(x, y); c.scale(k, k); c.set_source_rgb(*hexrgb(col)); rrect(c, -85, -85, 170, 170, 52); c.fill(); text(c, l, 0, 30, 90, '#ffffff'); c.restore()
        font(c, 30); text(c, name if len(name) < 16 else 'Grandma\u2019s Knitting', x, y + 130, 30, '#e2e8f0', bold=False)
    pulse = 1 + .04 * math.sin(t * 6); bot_face(c, cx, cy, 130 * pulse)
    c.set_source_rgb(1, 1, 1); rrect(c, cx - 150, cy + 150, 300, 70, 35); c.fill(); text(c, 'BISCUIT', cx, cy + 200, 44, '#111827')

def reveal(c, t):
    hub(c, t + 5)
    k = back(prog(t, M['reveal'], .45)); c.save(); c.translate(W / 2, 1300); c.scale(k, k)
    box(c, -440, -130, 880, 260, 34, '#ffffff'); text(c, '1 bot · any number of servers', 0, -45, 52, '#111827'); text(c, 'no fee per server', 0, 25, 52, ORANGE)
    text(c, 'free plan: $0', 0, 95, 46, '#475569'); c.restore()
    if t >= M['brand']:
        k2 = back(prog(t, M['brand'], .4)); c.save(); c.translate(W / 2, 205); c.scale(k2, k2); box(c, -380, -60, 760, 120, 60, '#16a34a'); text(c, 'my name · my picture', 0, 20, 54, '#ffffff'); c.restore()

def cta(c, t):
    c.set_source_rgb(*hexrgb('#0b0d12')); c.paint(); k = back(prog(t, M['cta'], .45))
    bot_face(c, W / 2, 560, 150 * k)
    c.save(); c.translate(W / 2, 900); c.scale(k, k)
    text(c, 'Make your own Discord bot', 0, 0, 60, '#ffffff'); text(c, 'kyrohosting.xyz', 0, 130, 100, ORANGE); text(c, 'free plan · no code', 0, 230, 56, '#cbd5e1', bold=False); c.restore()

def draw(c, t):
    if t < M['s1']: hub(c, t)
    elif t < M['reveal']: server(c, t, 0 if t < M['s2'] else 1 if t < M['s3'] else 2)
    elif t < M['cta']: reveal(c, t)
    else: cta(c, t)
    if t < M['s1']:  # hook on screen from frame 1 (mute test), then the free/no-code line
        c.set_source_rgba(0, 0, 0, .6); rrect(c, 70, 1360, 940, 230, 30); c.fill()
        text(c, 'confession: my 4 Discord servers', W / 2, 1440, 54, '#ffffff'); text(c, 'share ONE bot', W / 2, 1520, 70, '#fdba74')
        k = back(prog(t, M['free'] - .1, .35))
        if k > 0: c.save(); c.translate(W / 2, 230); c.rotate(-.03); c.scale(k, k); box(c, -440, -62, 880, 124, 30, '#fde047'); text(c, 'Kyro: free, no-code Discord bot maker', 0, 18, 44, '#111827'); c.restore()
    elif t < M['cta']:
        captions(c, tl, t, y=1520, size=58, hi='#fdba74', box=('#000000', 0.6), stroke=None, per=4, pop=True)

AUDIO = mixdown(tl, DUR, music('pluck', DUR, bpm=116, drop=M['reveal']), 0.45)
if __name__ == '__main__':
    import sys
    if sys.argv[1] == 'stills': stills(draw, [0.05, 1.5, M['free'] + .8, M['s1'] + 1.6, M['s2'] + 1.6, M['s3'] + 2.4, M['reveal'] + 1, M['brand'] + 1, M['cta'] + 1.2], sys.argv[2], scale=.25)
    else: render(draw, DUR, sys.argv[1], AUDIO)
    print(round(DUR, 2), {k: round(v, 1) for k, v in M.items()})
