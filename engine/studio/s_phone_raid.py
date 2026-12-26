"""Phone POV mock UI (style 3 family). Video 2026-12-26-nye-raid (foundation A, builds on legacy-1b2a0071,
'POV: it's 2 AM and your server is getting raided', IG watch share 33%, 3rd best in the last 7 days).
New situation: New Year's Eve, every mod at a party, a slow and disguised raid tries to sneak in at midnight.
Hook: relatable pain (POV). Trend: New Year's Eve (Dec 31). Topic: anti-raid (raid shield, raid mode).
Facts: kyro_free, kyro_no_code, kyro_raid_shield, kyro_raid_mode, kyro_branding."""
import math, random
import numpy as np
from core import *

V = 'af_heart'
tl = Timeline(); tl.wait(0.15)
tl.say("P O V: it's eleven fifty-eight on New Year's Eve, and every mod is at a party.", V, 1.15, gap=0.2); tl.mark('free')
tl.say("Good thing your own bot doesn't party. You made it free, with zero code.", V, 1.15, gap=0.25); tl.mark('s2')
tl.say("Eleven fifty-eight: someone drops one invite a minute, hoping nobody notices.", V, 1.15, gap=0.2); tl.mark('s3')
tl.say("Eleven fifty-nine: same link, spelled with spaces. Still caught.", V, 1.15, gap=0.25); tl.mark('s4')
tl.say("Midnight: a wave of brand new accounts joins at once.", V, 1.15, gap=0.3); tl.mark('pay')
tl.say("Raid mode turns on by itself. Invites paused, new joiners held until it's over.", V, 1.15, gap=0.35); tl.mark('mods')
tl.say("Twelve oh five. The mods are back: happy new year! Did we miss anything?", V, 1.15, gap=0.3); tl.mark('nope')
tl.say("Nope.", V, 1.0, gap=0.45); tl.mark('cta')
tl.say("Make your own bot free, at Kyro hosting dot X Y Z.", V, 1.02, gap=0.2)
DUR = tl.t + 1.6; M = tl.marks
for i in range(4): tl.sfx('blip', at=0.3 + i * 0.2, gain=0.35)
tl.sfx('shield', at=M['free'] + 0.3, gain=0.45)
for k in ('s2', 's3'): tl.sfx('ping', at=M[k] + 0.25, gain=0.45); tl.sfx('impact', at=M[k] + 1.6, gain=0.35)
for i in range(10): tl.sfx('pop', at=M['s4'] + 0.3 + i * 0.22, gain=0.3)
tl.sfx('impact', at=M['pay'] - 0.05, gain=0.55); tl.sfx('powerup', at=M['pay'] + 0.4, gain=0.35)
tl.sfx('ping', at=M['mods'] + 0.2, gain=0.45); tl.sfx('pop', at=M['nope'], gain=0.5); tl.sfx('logo', at=M['cta'] + 0.15)

BG, PANEL, RAIL, TXT, MUTED, ACC, RED, GREEN = '#313338', '#2b2d31', '#1e1f22', '#dbdee1', '#949ba4', '#a78bfa', '#ef4444', '#22c55e'
BOT = ('NOVA', ACC)
rng = random.Random(31)
CONF = [(rng.uniform(170, W), rng.uniform(-600, 0), rng.uniform(160, 340), rng.uniform(-3, 3), rng.choice(['#fde047', '#f472b6', '#60a5fa', '#34d399', '#ffffff'])) for _ in range(70)]
JOINS = ['new_acc_0192', 'freebies4u', 'xx_user_xx', 'acc_8841', 'join_now', 'user_00071', 'gg_free', 'acc_2219', 'newbie_77', 'acc_5530', 'not_a_bot', 'user_9124']

def box(c, x, y, w, h, r, col, sh=12):
    c.set_source_rgba(0, 0, 0, .4); rrect(c, x + sh * .5, y + sh, w, h, r); c.fill(); c.set_source_rgb(*hexrgb(col)); rrect(c, x, y, w, h, r); c.fill()

def bot_face(c, x, y, r):
    c.set_source_rgb(*hexrgb(ACC)); c.arc(x, y, r, 0, 7); c.fill(); c.set_source_rgb(*hexrgb('#1e1b4b'))
    rrect(c, x - r * .62, y - r * .42, r * 1.24, r * .78, r * .3); c.fill(); c.set_source_rgb(*hexrgb('#e0e7ff'))
    for e in (-1, 1): c.arc(x + e * r * .28, y - r * .05, r * .13, 0, 7); c.fill()

def avatar(c, x, y, r, col, letter):
    c.set_source_rgb(*hexrgb(col)); c.arc(x, y, r, 0, 7); c.fill(); text(c, letter, x, y + r * .38, r * 1.05, '#ffffff')

def party_hat(c, x, y, s=1):
    c.save(); c.translate(x, y); c.scale(s, s); c.set_source_rgb(*hexrgb('#f472b6')); c.move_to(-26, 0); c.line_to(26, 0); c.line_to(0, -64); c.close_path(); c.fill()
    c.set_source_rgb(*hexrgb('#fde047')); c.arc(0, -66, 10, 0, 7); c.fill(); c.restore()

def status_bar(c, clock):
    text(c, clock, 90, 80, 38, '#ffffff', align='left'); c.set_source_rgb(1, 1, 1)
    for i in range(4): c.rectangle(880 + i * 14, 70 - i * 7, 9, 10 + i * 7); c.fill()
    rrect(c, 950, 52, 64, 30, 8); c.set_line_width(3); c.stroke(); c.rectangle(955, 57, 40, 20); c.fill()

def clock_for(t):
    if t < M['s3']: return '11:58 PM'
    if t < M['s4']: return '11:59 PM'
    if t < M['mods']: return '12:00 AM'
    return '12:05 AM'

def frame(c, t, ch='general'):
    c.set_source_rgb(*hexrgb(BG)); c.paint(); status_bar(c, clock_for(t))
    c.set_source_rgb(*hexrgb(RAIL)); c.rectangle(0, 110, 170, H); c.fill()
    for i, col in enumerate(('#5865f2', '#eab308', '#16a34a')):
        y = 250 + i * 160; c.set_source_rgb(*hexrgb(col)); rrect(c, 40, y - 52, 104, 104, 34 if i == 0 else 52); c.fill()
        if i == 0: c.set_source_rgb(1, 1, 1); rrect(c, 0, y - 50, 12, 100, 6); c.fill()
    c.set_source_rgb(*hexrgb(PANEL)); c.rectangle(170, 110, W - 170, 130); c.fill()
    text(c, '# ' + ch, 210, 172, 44, '#ffffff', align='left'); text(c, 'Night Owls', 210, 218, 30, MUTED, bold=False, align='left')
    clk = clock_for(t); col = RED if clk == '12:00 AM' else '#4b5563'
    font(c, 40); w = tw(c, clk) + 40; box(c, W - 60 - w, 140, w, 66, 33, col, 6); text(c, clk, W - 60 - w / 2, 187, 40, '#ffffff')

def msg(c, x, y, name, col, body, tag=False, k=1, face=False, strike=0.0, size=44):
    if k <= 0: return y
    c.save(); c.translate(x, y + (1 - k) * 40)
    if face: bot_face(c, 40, 40, 40)
    else: avatar(c, 40, 40, 40, col, name[0].upper())
    text(c, name, 105, 30, 42, col, align='left')
    if tag: font(c, 42); bx = 105 + tw(c, name) + 14; c.set_source_rgb(*hexrgb('#5865f2')); rrect(c, bx, 2, 76, 36, 8); c.fill(); text(c, 'BOT', bx + 38, 30, 24, '#ffffff')
    font(c, size, 'Inter', False); lines = wrap(c, body, 700)
    for j, l in enumerate(lines):
        a = 1 - .55 * strike; text(c, l, 105, 92 + j * 56, size, TXT, bold=False, align='left', alpha=a)
        if strike > 0: lw = tw(c, l) * strike; c.set_source_rgb(*hexrgb(RED)); c.set_line_width(6); c.move_to(105, 78 + j * 56); c.line_to(105 + lw, 78 + j * 56); c.stroke()
    c.restore(); return y + 120 + 56 * len(lines)

def sticker(c, x, y, s, k, col='#fde047', fg='#111827', size=50, rot=-.04):
    if k <= 0: return
    font(c, size); w = tw(c, s) + 70; c.save(); c.translate(x, y); c.rotate(rot); c.scale(k, k); box(c, -w / 2, -size * 1.2, w, size * 2.1, 28, col); text(c, s, 0, size * .3, size, fg); c.restore()

def hook(c, t):
    frame(c, t, 'mods-only')
    y = 330; text(c, 'MODS', 210, y, 34, MUTED, align='left')
    for i, (n, col) in enumerate((('Sam', '#38bdf8'), ('Priya', '#f472b6'), ('Leo', '#fb923c'))):
        k = back(prog(t, .1 + i * .18, .3)); yy = y + 60 + i * 140
        if k <= 0: continue
        c.save(); c.translate(250, yy + 50); c.scale(k, k); avatar(c, 0, 0, 52, col, n[0]); party_hat(c, 6, -44, .8)
        c.set_source_rgb(*hexrgb('#f59e0b')); c.arc(38, 38, 16, 0, 7); c.fill(); c.restore()
        text(c, n, 330, yy + 44, 46, col, align='left'); text(c, 'away: at a party', 330, yy + 96, 36, MUTED, bold=False, align='left')
    if t >= M['free'] - .1:
        k = back(prog(t, M['free'], .4)); c.save(); c.translate(W / 2 + 85, 960); c.scale(k, k)
        box(c, -380, -120, 760, 240, 40, '#1e1b4b'); bot_face(c, -250, 0, 80)
        text(c, 'NOVA', -40, -20, 64, '#ffffff', align='left'); text(c, 'your bot · on duty', -40, 50, 42, '#c4b5fd', bold=False, align='left'); c.restore()

def chat_slow(c, t):
    frame(c, t)
    t0 = M['s2']; y = 330
    y = msg(c, 200, y, 'ellie', '#a3e635', 'counting down with you all!!', k=1) + 20
    st = ease_out(prog(t, t0 + 1.5, .5))
    y = msg(c, 200, y, 'freebies4u', '#94a3b8', 'free nitro, join my server: discord.gg/xxxxxx', k=back(prog(t, t0 + .2, .3)), strike=st) + 20
    y = msg(c, 200, y, BOT[0], BOT[1], 'Slow spam caught. Message removed.', tag=True, face=True, k=back(prog(t, t0 + 1.6, .3)))
    sticker(c, W / 2 + 85, 1180, 'one invite a minute: caught', back(prog(t, t0 + 2.2, .35)), '#22c55e', '#ffffff', 48)

def chat_disguised(c, t):
    frame(c, t)
    t0 = M['s3']; y = 330
    y = msg(c, 200, y, 'freebies4u', '#94a3b8', 'free nitro, join my server: discord.gg/xxxxxx', strike=1) + 20
    y = msg(c, 200, y, BOT[0], BOT[1], 'Slow spam caught. Message removed.', tag=True, face=True) + 20
    st = ease_out(prog(t, t0 + 1.4, .5))
    y = msg(c, 200, y, 'gg_free', '#94a3b8', 'd i s c o r d . g g / x x x x x x', k=back(prog(t, t0 + .2, .3)), strike=st) + 20
    y = msg(c, 200, y, BOT[0], BOT[1], 'Disguised invite caught.', tag=True, face=True, k=back(prog(t, t0 + 1.5, .3)))

def joins(c, t):
    frame(c, t, 'welcome')
    t0 = M['s4']; q = t - t0
    for x, y0, v, sw, col in CONF:
        yy = y0 + v * q * 1.4
        if 0 < yy < 1560: c.save(); c.translate(x + math.sin(q * 3 + sw) * 30, yy); c.rotate(q * sw); c.set_source_rgb(*hexrgb(col)); c.rectangle(-9, -5, 18, 10); c.fill(); c.restore()
    n = int(clamp((q - .3) / .22, 0, len(JOINS)))
    for i in range(n):
        yy = 330 + (i - max(0, n - 9)) * 118
        if yy < 300: continue
        avatar(c, 250, yy, 40, '#64748b', JOINS[i][0].upper())
        text(c, JOINS[i], 310, yy - 6, 40, '#e2e8f0', align='left'); text(c, 'joined the server', 310, yy + 40, 32, MUTED, bold=False, align='left')
    text(c, 'HAPPY NEW YEAR', W / 2 + 85, 1440, 76, '#fde047', 'Anton', False, alpha=clamp(q / .4))

def raidmode(c, t):
    joins(c, t)
    c.set_source_rgba(0.04, 0.02, 0.1, .72); c.rectangle(0, 0, W, H); c.fill()
    k = back(prog(t, M['pay'], .45)); c.save(); c.translate(W / 2, 760); c.scale(k, k)
    box(c, -440, -330, 880, 660, 44, '#1e1b4b')
    c.set_source_rgba(*hexrgb(RED), .55 + .45 * math.sin(t * 8)); c.arc(-330, -230, 20, 0, 7); c.fill()
    text(c, 'RAID MODE: ON', 30, -205, 78, '#ffffff', 'Anton', False)
    text(c, 'turned on by itself', 0, -130, 40, '#c4b5fd', bold=False)
    rows = [('invites', 'paused'), ('new joiners', 'held'), ('until', 'the raid ends')]
    for i, (a, b) in enumerate(rows):
        kk = back(prog(t, M['pay'] + .6 + i * .55, .3))
        if kk <= 0: continue
        yy = -20 + i * 120; c.save(); c.translate(0, yy); c.scale(kk, kk)
        c.set_source_rgb(*hexrgb('#312e81')); rrect(c, -380, -50, 760, 100, 24); c.fill()
        text(c, a, -340, 16, 48, '#e0e7ff', align='left'); text(c, b, 340, 16, 48, '#86efac', align='right'); c.restore()
    c.restore()

def back_mods(c, t):
    frame(c, t)
    t0 = M['mods']; y = 330
    y = msg(c, 200, y, 'Sam', '#38bdf8', 'HAPPY NEW YEAR!! did we miss anything?', k=back(prog(t, t0 + .1, .3)), size=48) + 30
    y = msg(c, 200, y, BOT[0], BOT[1], 'Nope.', tag=True, face=True, k=back(prog(t, M['nope'] - .05, .3)), size=64)
    if t > M['nope'] + .3: sticker(c, W / 2 + 85, 1100, 'raid shield · raid mode · your bot', back(prog(t, M['nope'] + .3, .35)), '#a78bfa', '#ffffff', 46)

def cta(c, t):
    c.set_source_rgb(*hexrgb('#0b0a1a')); c.paint(); k = back(prog(t, M['cta'], .45))
    bot_face(c, W / 2, 560, 150 * k)
    c.save(); c.translate(W / 2, 900); c.scale(k, k)
    text(c, 'Make your own Discord bot', 0, 0, 60, '#ffffff'); text(c, 'kyrohosting.xyz', 0, 130, 100, ACC); text(c, 'free plan · no code', 0, 230, 56, '#cbd5e1', bold=False); c.restore()

def draw(c, t):
    if t < M['s2']: hook(c, t)
    elif t < M['s3']: chat_slow(c, t)
    elif t < M['s4']: chat_disguised(c, t)
    elif t < M['pay']: joins(c, t)
    elif t < M['mods']: raidmode(c, t)
    elif t < M['cta']: back_mods(c, t)
    else: cta(c, t)
    if t < M['free']:  # hook on screen from frame 1 (mute test)
        c.set_source_rgba(0, 0, 0, .65); rrect(c, 70, 1310, 940, 240, 30); c.fill()
        text(c, "POV: 11:58 PM on New Year's Eve", W / 2, 1400, 56, '#ffffff'); text(c, 'every mod is at a party', W / 2, 1490, 66, '#c4b5fd')
    if t < M['s2']: sticker(c, W / 2 + 85, 1200, 'Kyro: free, no-code Discord bot maker', back(prog(t, 2.4, .35)), size=40)
    elif t < M['cta']:
        captions(c, tl, t, y=1500, size=58, hi='#c4b5fd', box=('#000000', 0.6), stroke=None, per=4, pop=True)

def bed(dur):
    """party synth-pop under the chat, 124 BPM, cut dead for the 'Nope.' and back for the CTA"""
    n = int(dur * SR) + SR; out = np.zeros(n); b = 60 / 124
    ch = [[57, 60, 64], [53, 57, 60], [55, 59, 62], [52, 55, 59]]
    for s in range(int(dur / (b / 2)) + 2):
        t0 = s * b / 2; k = ch[(s // 8) % 4]; L = int(SR * b * .45); T = np.arange(L) / SR
        if s % 2 == 0: place(out, kick() * .5, t0)
        place(out, hat(s % 2 == 1) * (.2 if s % 2 else .08), t0)
        place(out, lowpass(osc('saw', note(k[0] - 24 + (12 if s % 2 else 0)), L), 600) * np.exp(-T * 6) * .3, t0)
        if s % 8 in (2, 5): place(out, lowpass(sum(osc('saw', note(m), L) for m in k), 2400) * np.exp(-T * 9) * .06, t0)
    i, e = int((M['nope'] - .35) * SR), int((M['cta']) * SR); out[i:e] *= 0.0
    return (out / np.max(np.abs(out)) * .6).astype(np.float32)

AUDIO = mixdown(tl, DUR, bed(DUR), 0.42)
if __name__ == '__main__':
    import sys
    if sys.argv[1] == 'stills': stills(draw, [0.05, M['free'] + 1, M['s2'] + 2.6, M['s3'] + 2.2, M['s4'] + 2.0, M['pay'] + 2.2, M['nope'] + .8, M['cta'] + 1.2], sys.argv[2], scale=.25)
    else: render(draw, DUR, sys.argv[1], AUDIO)
    print(round(DUR, 2), {k: round(v, 1) for k, v in M.items()})
