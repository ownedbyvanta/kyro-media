"""Style 3: phone-screen POV with mock UI (lock screen, chat, slash command), ending on a real dashboard screenshot.
Hook: relatable pain ('POV: 2 AM, your server is getting spammed'). First-person, casual, whispered energy.
Topic: moderation with your own branded bot."""
import math, os
import numpy as np
from core import *

V = 'af_bella'
tl = Timeline()
tl.sfx('ping', at=0.0); tl.sfx('ping', at=0.35); tl.sfx('ping', at=0.6)
tl.wait(0.2)
tl.say("it's two A M. why is my phone exploding?", V, 1.05, gap=0.2); tl.mark('chat')
tl.say("oh no. someone's spamming every channel.", V, 1.08, gap=0.2); tl.mark('mods')
tl.say("my mods are asleep. so, my bot it is.", V, 1.05, gap=0.15); tl.mark('type')
tl.wait(1.5); tl.mark('ban'); tl.sfx('ding')
tl.say("done. gone. back to bed.", V, 1.0, gap=0.3); tl.mark('reveal'); tl.sfx('whoosh')
tl.say("and yes, that's my bot. my name, my logo.", V, 1.05, gap=0.2); tl.mark('cta'); tl.sfx('logo', at=tl.t + 0.2)
tl.say("made it free on Kyro hosting dot X Y Z.", V, 1.05, gap=0.2)
DUR = tl.t + 1.6; M = tl.marks
for i in range(14): tl.sfx('ping', at=0.9 + i * 0.28, gain=0.35 if i % 2 else 0.5)
for i in range(4): tl.sfx('type', at=M['type'] + i * 0.3, gain=0.6)

BG, PANEL, TXT, MUTED = '#0f1117', '#1a1d26', '#e6e8ee', '#8b90a0'
SPAM = [('free_nitro_bot', '@everyone FREE NITRO >> claim-gift.link'), ('xX_raid_Xx', 'JOIN NOW discord.gg/totallyreal'), ('free_nitro_bot', '@everyone you won a giveaway click fast'),
        ('xX_raid_Xx', 'dm me for free robux'), ('free_nitro_bot', '@everyone FREE NITRO >> claim-gift.link'), ('spam2009', 'hello hello hello hello hello'), ('xX_raid_Xx', 'this server is mine now lol')]
NOTIF = [('#general', 'free_nitro_bot: @everyone FREE NITRO'), ('#memes', 'xX_raid_Xx: JOIN NOW discord.gg/...'), ('#art', 'free_nitro_bot: you won a giveaway'),
         ('#clips', 'spam2009: hello hello hello'), ('#welcome', 'xX_raid_Xx: dm me for free robux'), ('#general', '12 new mentions')]
ICON = load_png(os.path.join(ENGINE, 'assets', 'kyro-icon.png')) if os.path.exists(os.path.join(ENGINE, 'assets', 'kyro-icon.png')) else None

def avatar(c, x, y, r, col, letter):
    c.set_source_rgb(*hexrgb(col)); c.arc(x, y, r, 0, 7); c.fill()
    text(c, letter, x, y + r * 0.38, r * 1.05, '#ffffff')

def status_bar(c, t):
    text(c, '2:14', 90, 80, 38, '#ffffff', align='left')
    c.set_source_rgb(1, 1, 1)
    for i in range(4): c.rectangle(880 + i * 14, 70 - i * 7, 9, 10 + i * 7); c.fill()
    rrect(c, 950, 52, 64, 30, 8); c.set_line_width(3); c.stroke(); c.rectangle(955, 57, 28, 20); c.fill()

def lock(c, t):
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *hexrgb('#1e1b4b')); g.add_color_stop_rgb(1, *hexrgb('#020617')); c.set_source(g); c.paint()
    status_bar(c, t)
    text(c, 'Monday, December 14', W / 2, 250, 40, '#c7d2fe', bold=False)
    text(c, '2:14', W / 2, 470, 220, '#ffffff', 'Inter Display')
    n = int(clamp((t - 0.0) / 0.28 + 1, 0, len(NOTIF)))
    for i in range(n):
        ch, msg = NOTIF[n - 1 - i]
        k = back(prog(t, (n - 1 - i) * 0.28 if i == 0 else 0, 0.3)) if i == 0 else 1
        y = 600 + i * 175 + (1 - k) * -80
        c.set_source_rgba(1, 1, 1, 0.16); rrect(c, 50, y, W - 100, 155, 36); c.fill()
        c.set_source_rgb(*hexrgb('#5865f2')); rrect(c, 80, y + 30, 64, 64, 16); c.fill()
        text(c, '#', 112, y + 78, 44, '#ffffff')
        text(c, f'My Server  {ch}', 170, y + 58, 32, '#ffffff', align='left')
        text(c, 'now', W - 90, y + 58, 26, '#c7d2fe', bold=False, align='right')
        font(c, 30, 'Inter', False); m = msg if tw(c, msg) < 760 else msg[:44] + '...'
        text(c, m, 170, y + 108, 30, '#e2e8f0', bold=False, align='left')

def chat(c, t, typing, banned):
    c.set_source_rgb(*hexrgb(BG)); c.paint(); status_bar(c, t)
    c.set_source_rgb(*hexrgb(PANEL)); c.rectangle(0, 110, W, 120); c.fill()
    text(c, '# general', 60, 190, 44, '#ffffff', align='left')
    text(c, 'My Server', W - 60, 190, 32, MUTED, bold=False, align='right')
    # messages scroll in fast; after the ban they're replaced by the bot's reply
    shown = int(clamp((t - M['chat']) / 0.32, 0, 40))
    msgs = [SPAM[i % len(SPAM)] for i in range(shown)]
    y = 1260
    items = []
    if banned:
        k = prog(t, M['ban'], 0.6)
        items.append(('CRUMBS', 'BOT', 'Banned xX_raid_Xx, free_nitro_bot and spam2009. Messages cleared.', '#f97316'))
        items.append(('you', None, '/ban xX_raid_Xx free_nitro_bot spam2009', '#22c55e'))
        msgs = msgs[-5:] if k < 1 else []
        for m in reversed(msgs): items.append((m[0], None, m[1], '#ef4444'))
    else:
        for m in reversed(msgs[-7:]): items.append((m[0], None, m[1], '#ef4444' if 'raid' in m[0] else '#a855f7'))
    for name, tag, msg, col in items:
        font(c, 34, 'Inter', False); lines = wrap(c, msg, 780)
        h = 70 + 46 * len(lines)
        y -= h
        if y < 240: break
        avatar(c, 100, y + 44, 38, col, name[0].upper())
        text(c, name, 160, y + 36, 34, col if name != 'you' else '#ffffff', align='left')
        if tag:
            font(c, 34); x = 160 + tw(c, name) + 14
            c.set_source_rgb(*hexrgb('#5865f2')); rrect(c, x, y + 8, 74, 36, 8); c.fill(); text(c, 'BOT', x + 37, y + 36, 24, '#ffffff')
        for j, l in enumerate(lines): text(c, l, 160, y + 84 + j * 46, 34, TXT, bold=False, align='left')
    # input box
    c.set_source_rgb(*hexrgb(PANEL)); rrect(c, 40, 1290, W - 80, 100, 50); c.fill()
    if typing is None:
        text(c, 'Message #general', 90, 1353, 34, MUTED, bold=False, align='left')
    else:
        s = '/ban xX_raid_Xx free_nitro_bot spam2009'[:typing]
        text(c, s + ('|' if int(t * 3) % 2 else ''), 90, 1353, 34, '#ffffff', bold=False, align='left')
        if typing > 3:  # slash command picker
            c.set_source_rgb(*hexrgb('#232733')); rrect(c, 40, 1110, W - 80, 160, 24); c.fill()
            avatar(c, 100, 1190, 34, '#f97316', 'C')
            text(c, '/ban', 160, 1180, 36, '#ffffff', align='left'); text(c, 'CRUMBS · ban members from the server', 160, 1228, 28, MUTED, bold=False, align='left')

def reveal(c, t):
    c.set_source_rgb(*hexrgb('#0b0d12')); c.paint()
    k = back(prog(t, M['reveal'], 0.5))
    c.save(); c.translate(W / 2, 760); c.scale(k, k); c.translate(-W / 2, -760)
    c.set_source_rgb(*hexrgb('#151922')); rrect(c, 70, 330, 940, 860, 40); c.fill()
    text(c, 'Your bot', 130, 430, 46, '#ffffff', align='left')
    # avatar + name, big
    c.set_source_rgb(*hexrgb('#f97316')); c.arc(230, 600, 110, 0, 7); c.fill(); text(c, 'C', 230, 640, 120, '#ffffff')
    text(c, 'CRUMBS', 380, 590, 92, '#ffffff', align='left')
    text(c, 'name · picture · banner · bio', 380, 650, 34, '#94a3b8', bold=False, align='left')
    # live preview of a message it sends
    c.set_source_rgb(*hexrgb('#0b0d12')); rrect(c, 120, 760, 840, 360, 28); c.fill()
    avatar(c, 200, 850, 46, '#f97316', 'C')
    text(c, 'CRUMBS', 270, 845, 42, '#fb923c', align='left')
    font(c, 42); x = 270 + tw(c, 'CRUMBS') + 16
    c.set_source_rgb(*hexrgb('#5865f2')); rrect(c, x, 812, 80, 40, 9); c.fill(); text(c, 'BOT', x + 40, 842, 26, '#ffffff')
    text(c, 'Banned 3 accounts.', 270, 925, 40, TXT, bold=False, align='left')
    text(c, 'Messages cleared. Sleep well.', 270, 985, 40, TXT, bold=False, align='left')
    text(c, 'your branding on every message', 540, 1080, 30, '#64748b', bold=False)
    c.restore()
    if t >= M['cta']:
        k2 = back(prog(t, M['cta'], 0.5))
        c.save(); c.translate(W / 2, 1300); c.scale(k2, k2)
        text(c, 'kyrohosting.xyz', 0, 0, 84, '#f97316')
        text(c, 'free plan · $5 credit on sign-up', 0, 70, 36, '#cbd5e1', bold=False)
        c.restore()

def draw(c, t):
    shake = 0
    if t < M['chat']:
        shake = 7 * math.sin(t * 70) * (1 if (t * 3.5) % 1 < 0.25 else 0)  # buzzing phone
    c.save(); c.translate(shake, 0)
    if t < M['chat']: lock(c, t)
    elif t < M['reveal']:
        typing = None
        if M['type'] <= t < M['ban']: typing = int(prog(t, M['type'], 1.3) * 41)
        chat(c, t, typing, t >= M['ban'])
    else: reveal(c, t)
    c.restore()
    if t < 2.4:  # text hook, readable with the sound off
        text(c, 'POV: 2 AM and your', W / 2, 1460, 58, '#ffffff', alpha=1 - prog(t, 2.0, 0.4))
        text(c, 'server is getting raided', W / 2, 1530, 58, '#f87171', alpha=1 - prog(t, 2.0, 0.4))
    elif t < M['cta']:
        captions(c, tl, t, y=1520, size=56, hi='#fb923c', box=('#000000', 0.55), stroke=None, per=4, pop=True)

AUDIO = mixdown(tl, DUR, music('tension', DUR, bpm=96, drop=M['ban']), 0.5)
if __name__ == '__main__':
    import sys
    render(draw, DUR, sys.argv[1], AUDIO)
    print(round(DUR, 2))
