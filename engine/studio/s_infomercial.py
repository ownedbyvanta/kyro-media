"""Style 18: late-night TV infomercial. Hook: 'has this ever happened to you?' (black-and-white struggle, then colour explodes).
Visual: 90s shopping channel on a CRT: sunbursts, starbursts, bevelled type, order bar. Topic: the 13 free tools page."""
import math, random
from core import *

P, S = 'am_puck', 'af_sky'
tl = Timeline(); tl.wait(0.08)
def wt(ln, i): return ln['words'][i][1]
tl.sfx('glitch', at=0, gain=.5)
tl.say("Has this ever happened to you?", P, 1.1, who='host', gap=.15); tl.mark('oops')
tl.say("It said it was a normal server!", S, 1.12, who='her', gap=.3); tl.mark('better')
tl.say("There's a better way! Thirteen free Discord tools!", P, 1.14, who='host', gap=.2); tl.mark('t1')
tl.say("Check an invite before you join.", P, 1.16, who='host', gap=.12); tl.mark('t2')
tl.say("See how old an account is.", P, 1.16, who='host', gap=.12); tl.mark('t3')
tl.say("Save any profile picture.", P, 1.16, who='host', gap=.25); tl.mark('price')
tl.say("All for three easy payments of", P, 1.08, who='host', gap=.65); tl.mark('zero')
tl.say("nothing.", P, .95, who='host', gap=.4); tl.mark('more')
B = tl.say("But wait, there's more! Your own Discord bot. Also free. No code.", P, 1.14, who='host', gap=.25); tl.mark('ops')
O = tl.say("Operators are standing by. They're bots.", P, 1.1, who='host', gap=.55); tl.mark('cta')
tl.say("Don't call. Just go to Kyro hosting dot X Y Z.", P, 1.1, who='host', gap=.2)
DUR = tl.t + 1.3; M = tl.marks; CARDS = (M['t1'], M['t2'], M['t3']); BOT = wt(B, 4); REV = wt(O, 4)
for i in range(7): tl.sfx('pop', at=M['oops'] - .25 + i * .17, gain=.45)
tl.sfx('riser', at=M['better'] - 1.2, gain=.4); tl.sfx('impact', at=M['better'], gain=.7); tl.sfx('cheer', at=M['better'] + .2, gain=.4)
for a in CARDS: tl.sfx('whoosh', at=a - .1, gain=.35); tl.sfx('ding', at=a + .25, gain=.4)
tl.sfx('coin', at=M['zero'] + .05, gain=.9); tl.sfx('cheer', at=M['zero'] + .5, gain=.45); tl.sfx('impact', at=M['more'], gain=.5); tl.sfx('powerup', at=BOT, gain=.4)
for i in range(3): tl.sfx('ping', at=M['ops'] + i * .45, gain=.35)
tl.sfx('logo', at=M['cta'] + .2)
INK, YEL, RED, MAG, TEAL, NAVY = '#1a103d', '#ffe02e', '#f0142f', '#e6138f', '#00b7b5', '#1c1a7a'

def src(c, col, a=1): c.set_source_rgba(*hexrgb(col), a)
def grad(c, y0, y1, *cols):
    g = cairo.LinearGradient(0, y0, 0, y1)
    for i, q in enumerate(cols): g.add_color_stop_rgb(i / (len(cols) - 1), *hexrgb(q))
    c.set_source(g)
def big(c, s, x, y, size, top='#fff9b0', bot='#ffb300', out=RED, maxw=880, fam='Archivo Black'):
    """bevelled shopping-channel lettering"""
    font(c, size, fam, False); w = tw(c, s)
    if w > maxw: size *= maxw / w; font(c, size, fam, False); w = tw(c, s)
    c.set_line_join(cairo.LINE_JOIN_ROUND); c.move_to(x - w / 2 + size * .06, y + size * .1); c.text_path(s); src(c, INK); c.set_line_width(size * .24); c.stroke()
    c.move_to(x - w / 2, y); c.text_path(s); src(c, '#ffffff'); c.set_line_width(size * .25); c.stroke_preserve(); src(c, out); c.set_line_width(size * .15); c.stroke_preserve(); grad(c, y - size * .75, y, top, bot); c.fill()
def rays(c, x, y, a, b, t, n=14):
    src(c, a); c.paint(); src(c, b)
    for i in range(n): q = i * 2 * math.pi / n + t * .35; c.move_to(x, y); c.line_to(x + math.cos(q) * 2400, y + math.sin(q) * 2400); c.line_to(x + math.cos(q + math.pi / n) * 2400, y + math.sin(q + math.pi / n) * 2400); c.close_path(); c.fill()
    g = cairo.RadialGradient(x, y, 40, x, y, 900); g.add_color_stop_rgba(0, 1, 1, 1, .5); g.add_color_stop_rgba(1, 1, 1, 1, 0); c.set_source(g); c.paint()
def star(c, x, y, r, col, rot=0, n=16):
    for dr, q in ((16, '#ffffff'), (0, col)):
        for i in range(2 * n): z = rot + i * math.pi / n; rr = (r + dr) * (1 if i % 2 else .8); c.line_to(x + math.cos(z) * rr, y + math.sin(z) * rr)
        c.close_path(); src(c, q); c.fill()
def card(c, x, y, w, h, r=34, col='#ffffff', edge=YEL):
    src(c, INK, .45); rrect(c, x + 14, y + 18, w, h, r); c.fill(); src(c, edge); rrect(c, x - 10, y - 10, w + 20, h + 20, r + 8); c.fill(); src(c, col); rrect(c, x, y, w, h, r); c.fill()

def host(c, x, y, s, t, point=0, who='host'):
    """our salesman: quiff, moustache, purple blazer, headset"""
    m = tl.talk(t, who); c.save(); c.translate(x, y + math.sin(t * 7) * 5); c.scale(s, s); sk, hair = '#f2b184', '#3b1d10'
    src(c, '#7a22c9'); c.move_to(-270, 520); c.curve_to(-270, 250, -180, 190, 0, 180); c.curve_to(180, 190, 270, 250, 270, 520); c.close_path(); c.fill()
    src(c, '#ffffff'); c.move_to(-80, 190); c.line_to(80, 190); c.line_to(0, 420); c.close_path(); c.fill(); src(c, YEL)
    c.move_to(-30, 215); c.line_to(30, 215); c.line_to(42, 400); c.line_to(0, 450); c.line_to(-42, 400); c.close_path(); c.fill()
    src(c, '#5c14a0'); c.move_to(-90, 188); c.line_to(-150, 290); c.line_to(-10, 480); c.close_path(); c.fill(); c.move_to(90, 188); c.line_to(150, 290); c.line_to(10, 480); c.close_path(); c.fill()
    src(c, sk); rrect(c, -55, 90, 110, 125, 40); c.fill(); c.save(); c.rotate(math.sin(t * 3.4) * .05); rrect(c, -165, -190, 330, 350, 140); c.fill()
    for e in (-168, 168): c.arc(e, -10, 34, 0, 7); c.fill()
    src(c, hair); c.move_to(-180, -70); c.curve_to(-220, -290, -60, -350, 60, -320); c.curve_to(230, -330, 220, -160, 178, -70); c.curve_to(160, -150, 90, -170, 20, -160); c.curve_to(-60, -150, -150, -150, -180, -70); c.close_path(); c.fill()
    src(c, '#ffffff', .25); c.set_line_width(16); c.set_line_cap(cairo.LINE_CAP_ROUND); c.move_to(-100, -240); c.curve_to(-40, -300, 60, -300, 120, -260); c.stroke()
    bl = .1 if (t + 1) % 2.1 < .1 else 1
    for e in (-66, 66): c.save(); c.translate(e, -45); c.scale(1, bl); src(c, '#ffffff'); c.arc(0, 0, 36, 0, 7); c.fill(); src(c, INK); c.arc(6, 2, 18, 0, 7); c.fill(); c.restore()
    src(c, hair); c.set_line_width(17)
    for e in (-1, 1): c.move_to(e * 104, -104 - m * 14); c.line_to(e * 34, -112 - m * 22); c.stroke()
    src(c, '#7a1022'); o = 14 + m * 46; rrect(c, -62, 72, 124, o + 18, 30); c.fill(); src(c, '#ffffff'); rrect(c, -52, 72, 104, 18, 8); c.fill()
    src(c, hair)
    for e in (-1, 1): c.move_to(0, 30); c.curve_to(e * 40, 14, e * 100, 30, e * 128, 72); c.curve_to(e * 90, 74, e * 40, 80, 0, 62); c.close_path(); c.fill()
    src(c, '#222222'); c.set_line_width(12); c.arc(0, -40, 205, math.pi * 1.06, math.pi * 1.94); c.stroke(); rrect(c, -205, -50, 50, 92, 20); c.fill(); c.move_to(-180, 40); c.curve_to(-180, 140, -130, 150, -80, 132); c.stroke(); c.arc(-76, 130, 15, 0, 7); c.fill(); c.restore()
    if point: c.save(); c.translate(225, 300); c.rotate(-.5 - .5 * point + math.sin(t * 9) * .06); src(c, '#7a22c9'); rrect(c, -10, -55, 250, 100, 46); c.fill(); src(c, '#ffffff'); rrect(c, 222, -50, 32, 90, 8); c.fill(); src(c, sk); rrect(c, 245, -52, 90, 94, 40); c.fill(); rrect(c, 300, -48, 100, 34, 17); c.fill(); c.restore()
    c.restore()

def bot(c, x, y, s, t, col='#23a6f0'):
    c.save(); c.translate(x, y + math.sin(t * 4 + x) * 6); c.scale(s, s); src(c, '#475569'); c.set_line_width(13); c.move_to(0, -120); c.line_to(0, -185); c.stroke(); src(c, YEL); c.arc(0, -195, 24, 0, 7); c.fill()
    src(c, col); rrect(c, -165, -130, 330, 260, 80); c.fill(); src(c, '#0f172a'); rrect(c, -125, -85, 250, 165, 60); c.fill(); src(c, '#baf7ff'); b = .1 if (t + x * .01 + .5) % 2.2 < .1 else 1
    for e in (-55, 55): c.save(); c.translate(e, -15); c.scale(1, b); c.arc(0, 0, 24, 0, 7); c.restore(); c.fill()
    c.set_line_width(10); c.arc(0, 12, 30, .4, math.pi - .4); c.stroke(); c.restore()

def oops(c, t):
    """black-and-white: she opens one invite and the popups win"""
    grad(c, 0, 1500, '#8f8f8f', '#4d4d4d'); c.paint(); n = clamp((t - M['oops'] + .5) / .17, 0, 9); pan = prog(t, M['oops'] - .2, .2)
    src(c, '#333333'); c.rectangle(0, 1190, W, 400); c.fill(); c.save(); c.translate(510, 830 + math.sin(t * 26) * 7 * pan); c.rotate(math.sin(t * 13) * .05 * pan)
    src(c, '#b9b9b9'); c.move_to(-250, 420); c.curve_to(-240, 220, -150, 190, 0, 190); c.curve_to(150, 190, 240, 220, 250, 420); c.close_path(); c.fill()
    src(c, '#222222'); c.arc(0, -60, 235, 0, 7); c.fill(); rrect(c, -236, -60, 120, 270, 50); c.fill(); rrect(c, 116, -60, 120, 270, 50); c.fill(); src(c, '#dddddd'); rrect(c, -155, -150, 310, 330, 140); c.fill()
    src(c, '#222222'); c.move_to(-160, -60); c.curve_to(-150, -220, 150, -220, 160, -60); c.curve_to(60, -130, -60, -130, -160, -60); c.close_path(); c.fill()
    for e in (-64, 64): src(c, '#ffffff'); c.arc(e, 0, 40, 0, 7); c.fill(); src(c, '#111111'); c.arc(e + math.sin(t * 19) * 12 * pan, 4, 16, 0, 7); c.fill(); c.set_line_width(12); c.move_to(e - 34, -62 + (14 if e < 0 else -10)); c.line_to(e + 34, -62 - (10 if e < 0 else -14)); c.stroke()
    m = max(.35, tl.talk(t, 'her')) if pan else .2; c.save(); c.translate(0, 100); c.scale(1, m * 1.3); src(c, '#333333'); c.arc(0, 0, 42, 0, 7); c.restore(); c.fill(); c.restore()
    src(c, '#d8d8d8'); rrect(c, 235, 1060, 550, 320, 26); c.fill(); src(c, '#9a9a9a'); c.arc(510, 1210, 30, 0, 7); c.fill()
    r = random.Random(8); T = ('YOU WON!!', 'VERIFY NOW', 'JOIN 46 MORE', 'FREE STUFF', 'CLICK ME', 'TOTALLY REAL')
    for i in range(int(n)):
        x, y = ((270, 520), (740, 620), (250, 1010), (770, 1060), (480, 470), (770, 830), (240, 760), (520, 1150), (510, 640))[i]; k = back(prog(t, M['oops'] - .5 + i * .17, .2))
        c.save(); c.translate(x, y); c.rotate(r.uniform(-.1, .1)); c.scale(k, k); src(c, '#000000', .4); c.rectangle(-190, -70, 400, 180); c.fill(); src(c, '#f2f2f2'); c.rectangle(-205, -85, 410, 180); c.fill(); src(c, '#555555'); c.rectangle(-205, -85, 410, 46); c.fill(); text(c, 'x', 182, -50, 40, '#ffffff'); text(c, T[i % 6], 0, 50, 50, '#111111'); c.restore()

def toolcard(c, i, t):
    """big mock result for tool i"""
    card(c, 70, 440, 880, 520); u = t - CARDS[i]; k = ease_out(prog(u, .35, .3))
    text(c, ('INVITE CHECKER', 'ACCOUNT AGE', 'PROFILE PICTURES')[i], 110, 530, 56, MAG, 'Archivo Black', False, 'left')
    if i == 0:
        src(c, '#313338'); rrect(c, 110, 575, 800, 110, 22); c.fill(); text(c, 'discord.gg/not-sus', 150, 648, 56, '#ffffff', 'Inter', False, 'left')
        if k: src(c, '#ffe3e6'); rrect(c, 110, 715, 800, 200, 22); c.fill(); text(c, 'Cool Server', 150, 795, 62, INK, align='left', alpha=k); text(c, 'look first, join second', 150, 870, 56, RED, align='left', alpha=k)
    elif i == 1:
        src(c, TEAL); c.arc(210, 730, 90, 0, 7); c.fill(); text(c, '?', 210, 770, 120, '#ffffff', 'Archivo Black', False); text(c, '"trust me, im staff"', 335, 690, 52, INK, 'Inter', True, 'left')
        big(c, '2 DAYS OLD', 620, 840, 100 * (.6 + .4 * back(k)) if k else 1, maxw=560) if k else None
    else:
        s = lerp(90, 185, back(k)) if k else 90; src(c, '#ffb3d9'); c.arc(290, 750, s, 0, 7); c.fill(); c.save(); c.arc(290, 750, s, 0, 7); c.clip(); bot(c, 290, 775, s / 150, t, '#7a22c9'); c.restore()
        src(c, '#16a34a'); rrect(c, 520, 690, 390, 130, 30); c.fill(); text(c, 'Download', 715, 775, 64, '#ffffff')

def bar(c, t, l='13 FREE DISCORD TOOLS', r='$0', l2='kyrohosting.xyz/tools  ·  no login'):
    grad(c, 1425, 1560, '#2a27b5', NAVY); c.rectangle(0, 1425, W, 135); c.fill(); src(c, YEL); c.rectangle(0, 1419, W, 9); c.fill()
    text(c, l, 50, 1484, 46, '#ffffff', align='left'); text(c, l2, 50, 1540, 46, YEL, align='left'); big(c, r, 890, 1530, 100)
def top(c, s='Kyro: free, no-code Discord bot maker', bw=False):
    grad(c, 170, 260, '#777777' if bw else '#ff3da6', '#444444' if bw else '#b3006b'); rrect(c, 40, 170, 940, 92, 20); c.fill(); text(c, s, 510, 233, 47, '#ffffff')

def draw(c, t):
    cap = dict(y=1362, size=74, per=4, max_w=860, hi=YEL, stroke=INK)
    if t < M['better']:
        oops(c, t); top(c, bw=True); z = 1 + .03 * math.sin(t * 6); c.save(); c.translate(510, 350); c.scale(z, z)
        if t < M['oops'] - .1: big(c, 'HAS THIS EVER', 0, 0, 108, '#ffffff', '#cccccc', '#222222'); big(c, 'HAPPENED TO YOU?', 0, 110, 108, '#ffffff', '#cccccc', '#222222')
        c.restore(); captions(c, tl, t, **{**cap, 'hi': '#ffffff'}) if t >= M['oops'] - .1 else None
    elif t < M['t1'] - .08:
        rays(c, 510, 800, '#ff2f92', '#ff7a1f', t); u = t - M['better']; top(c); k = back(prog(u, .05, .3)); host(c, 510, 1010, 1.0, t)
        c.save(); c.translate(510, 480); c.scale(k, k); c.rotate(-.04)
        if t < wt(tl.lines[2], 4): big(c, "THERE'S A", 0, -50, 120); big(c, 'BETTER WAY!', 0, 85, 135)
        else: big(c, '13 FREE', 0, -20, 190); big(c, 'DISCORD TOOLS', 0, 120, 115)
        c.restore(); bar(c, t); captions(c, tl, t, **cap)
    elif t < M['price'] - .08:
        i = max([j for j in range(3) if t >= CARDS[j] - .08] or [0]); rays(c, 510, 700, (TEAL, '#6d28d9', '#ff7a1f')[i], ('#22d3ee', '#9333ea', '#ffb020')[i], t); top(c); k = ease_out(prog(t, CARDS[i] - .08, .25))
        host(c, 300, 1230, .62, t, 1); c.save(); c.translate((1 - k) * 1100, 0); toolcard(c, i, t); c.restore(); star(c, 820, 1120, 135, RED, t * .4); text(c, f'{i + 1} of 13', 820, 1142, 62, '#ffffff'); bar(c, t); captions(c, tl, t, **cap)
    elif t < M['more'] - .08:
        rays(c, 510, 760, '#2a27b5', '#4c48e0', t); top(c); u = t - M['price']; z = prog(t, M['zero'], .2)
        big(c, '3 EASY PAYMENTS', 510, 400, 110); big(c, 'OF JUST', 510, 515, 100) if not z else None; host(c, 250, 1170, .7, t, .4)
        c.save(); c.translate(640, 790); s = 1 + .04 * math.sin(t * 20) * (1 - z) + (.35 * back(z) if z else 0); c.scale(s, s); star(c, 0, 0, 235, RED if not z else '#16a34a', t * .5)
        big(c, '$???' if not z else '$0', 0, 70, 190, maxw=340); c.restore()
        if z: text(c, '+ $0 shipping', 690, 1190, 64, '#ffffff')
        bar(c, t, r='$?' if not z else '$0'); captions(c, tl, t, **cap)
    elif t < M['ops'] - .08:
        rays(c, 510, 800, '#e6138f', '#ff4fb5', t); top(c); u = t - M['more']; sh = math.exp(-u * 4) * 20
        if t < BOT - .1: host(c, 510, 1010, 1.05, t); c.save(); c.translate(510 + math.sin(t * 70) * sh, 480); c.scale(*[back(prog(u, 0, .3))] * 2); big(c, 'BUT WAIT,', 0, -50, 140); big(c, "THERE'S MORE!", 0, 90, 140); c.restore()
        else:
            k = back(prog(t, BOT - .1, .35)); big(c, 'YOUR OWN', 510, 400, 125); big(c, 'DISCORD BOT', 510, 530, 125); bot(c, 510, 870, 1.15 * k, t)
            for (wi, s, x, y, col) in ((8, 'ALSO FREE', 270, 1150, '#16a34a'), (10, 'NO CODE', 760, 1150, RED)):
                kk = back(prog(t, wt(B, wi) - .25, .25))
                if kk > 0: c.save(); c.translate(x, y); c.rotate(-.04 if x < 500 else .04); c.scale(kk, kk); card(c, -215, -70, 430, 140, 30, col); text(c, s, 0, 24, 66, '#ffffff', 'Archivo Black', False); c.restore()
        bar(c, t, '+ YOUR OWN DISCORD BOT', l2='kyrohosting.xyz  ·  free plan'); captions(c, tl, t, **cap)
    elif t < M['cta'] - .05:
        grad(c, 0, 1500, '#0e7490', '#164e63'); c.paint(); top(c); big(c, 'OPERATORS', 510, 400, 125); big(c, 'STANDING BY', 510, 525, 110); rv = prog(t, REV - .1, .25)
        for i in range(6):
            x, y = 215 + (i % 3) * 295, 760 + (i // 3) * 300; src(c, '#083344'); rrect(c, x - 135, y - 160, 270, 285, 24); c.fill(); sw = abs(math.cos(math.pi * clamp(rv * 1.0))) ; on = rv >= .5
            c.save(); rrect(c, x - 135, y - 160, 270, 285, 24); c.clip(); c.translate(x, y); c.scale(max(.05, sw), 1)
            if on: bot(c, 0, 25, .66, t + i, ('#23a6f0', '#f97316', '#22c55e', '#e6138f', '#a855f7', '#eab308')[i])
            else: src(c, '#020617'); c.arc(0, -20, 72, 0, 7); c.fill(); rrect(c, -110, 55, 220, 160, 70); c.fill(); text(c, '?', 0, 12, 90, '#38bdf8', 'Archivo Black', False)
            c.restore()
        bar(c, t, 'CALLS TAKEN TODAY: 0'); captions(c, tl, t, **cap)
    else:
        rays(c, 510, 700, '#ff7a1f', '#ffb020', t); u = t - M['cta']; k = back(prog(u, 0, .35)); c.save(); c.translate(510, 640); c.scale(k, k); card(c, -450, -330, 900, 690, 40, NAVY)
        big(c, '13 FREE TOOLS', 0, -195, 115, maxw=800); big(c, '+ YOUR OWN BOT', 0, -70, 105, maxw=800); src(c, '#ffffff'); rrect(c, -415, -10, 830, 150, 30); c.fill(); text(c, 'kyrohosting.xyz', 0, 97, 100, RED); text(c, 'free plan  ·  no code', 0, 222, 66, '#ffffff'); text(c, 'tools: no login', 0, 306, 58, YEL); c.restore(); host(c, 330, 1290, .72, t, 1); bot(c, 780, 1350, .8, t)

def post(buf, t):
    """CRT: scanlines, a rolling bar and a channel-change flash; black and white before the better way"""
    import cv2
    b = buf.astype(np.float32); 
    if t < M['better']: g = b[..., :3].mean(2, keepdims=True); b[..., :3] = g * np.array([.86, .98, 1.04], np.float32)
    b[::4] *= .86; y = int((t * 260) % (H + 300)) - 300; b[max(0, y):max(0, y + 260)] *= 1.05; d = t - M['better']
    if 0 <= d < .16: b += (1 - d / .16) * 190
    b = np.clip(b, 0, 255).astype(np.uint8); return grain(b, t, 12 if t < M['better'] else 5)

def bed(dur):
    """shopping-channel slap pop in F, 118 BPM; a sad solo clarinet before the better way, and a drum-roll gap before the price"""
    n = int(dur * SR) + SR; out = np.zeros(n); b = 60 / 118; t0 = 0; go = M['better']
    for i, m in enumerate((64, 63, 62, 57, 61, 60, 59, 52)): L = int(SR * .55); T = np.arange(L) / SR; place(out, lowpass(osc('square', note(m) * 1, L), 1500) * np.minimum(1, T * 20) * np.exp(-T * 3) * .16, i * .5) if i * .5 < go - .3 else None
    ch = [[65, 69, 72, 76], [62, 65, 69, 72], [58, 62, 65, 69], [60, 64, 67, 70]]
    for s in range(int((dur - go) / (b / 4)) + 2):
        t0 = go + s * b / 4; k = ch[(s // 16) % 4]; L = int(SR * .22); T = np.arange(L) / SR; q = s % 16
        if q in (0, 3, 6, 8, 11, 14): place(out, lowpass(osc('saw', note(k[0] - 24 + (12 if q in (3, 11) else 0)), L), 1500) * np.exp(-T * 14) * .32, t0)
        if q in (2, 5, 10, 13): place(out, lowpass(sum(osc('saw', note(m) * d, L) for m in k for d in (1, 1.004)), 4200) * np.exp(-T * 13) * .045, t0)
        if q in (0, 8, 10): place(out, kick() * .6, t0)
        if q in (4, 12): place(out, (snare() + hat(True) * .4) * .5, t0)
        if s % 2 == 0: place(out, hat() * .35, t0)
    i, j = int((M['zero'] - .6) * SR), int(M['zero'] * SR); out[i:j] *= .0; r = np.random.default_rng(2)
    for z in range(11): place(out, snare() * (.08 + z * .015), M['zero'] - .6 + z * .05)
    i, j = int((REV - .12) * SR), int((REV + .8) * SR); out[i:j] *= .12
    return (out / np.max(np.abs(out)) * .6).astype(np.float32)

AUDIO = mixdown(tl, DUR, bed(DUR), 0.4)
if __name__ == '__main__':
    import sys
    print(round(DUR, 2), {k: round(v, 1) for k, v in M.items()})
    if sys.argv[1] == 'stills': stills(draw, [0.03, M['oops'] + 1.2, M['better'] + .6, M['better'] + 2.3, M['t1'] + 1.2, M['t2'] + 1.2, M['t3'] + 1.2, M['zero'] - .4, M['zero'] + .6, M['more'] + .7, M['ops'] - .5, M['ops'] + .8, M['cta'] - .4, M['cta'] + 1.2], sys.argv[2], post, scale=.25)
    else: render(draw, DUR, sys.argv[1], AUDIO, post)
