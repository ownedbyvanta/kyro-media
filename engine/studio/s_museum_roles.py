"""Style 16: museum audio tour (series 'Museum of Dead Servers', ep. 3: 'the hall of unused roles'). Hook: deadpan misdirect.
Video 2026-12-25-museum-unused-roles. Exhibits: the Trial Mod role (applications sent to DMs, never opened), the Millionaire role
(the economy was a spreadsheet), the 7-day streak role (nobody was counting). Payoff: applications, economy, streaks in one bot with
your name. Voice: Kokoro bm_george (ep. 1's voice). Facts: kyro_free, kyro_no_code, kyro_modules (applications, economy, streaks), kyro_branding."""
import math, os, random
from core import *

V = 'bm_george'
tl = Timeline(); tl.wait(0.1)
def wt(ln, i): return ln['words'][i][1]
tl.say("Welcome back to the museum of dead Discord servers. The hall of unused roles.", V, 1.1, gap=.15); tl.mark('adm')
A = tl.say("Still free to get in. So is making your own Discord bot. No code.", V, 1.12, gap=.3); tl.mark('e1')
T = tl.say("Exhibit one: the Trial Mod role. Applications went to the owner's DMs.", V, 1.1, gap=.5); tl.mark('not')
tl.say("Never opened.", V, 1.0, gap=.35); tl.mark('e2')
R = tl.say("Exhibit two: the Millionaire role. The economy was a spreadsheet.", V, 1.1, gap=.35); tl.mark('e3')
F = tl.say("Exhibit three: the seven day streak role. Nobody was counting.", V, 1.1, gap=.4); tl.mark('e4')
tl.say("And this wall is reserved, for your server.", V, 1.02, gap=.75); tl.mark('live')
tl.say("Unless it gets a bot of its own.", V, 1.1, gap=.2); tl.mark('mods')
L = tl.say("Applications. Economy. Streaks. One bot, with your name on it.", V, 1.1, gap=.25); tl.mark('cta')
tl.say("Make it free on Kyro. No code.", V, 1.05, gap=.3); tl.mark('shop')
tl.say("The gift shop is this way.", V, 1.05, gap=.2)
DUR = tl.t + 1.1; M = tl.marks
STOPS = [(0, 0), (M['e1'] - .15, 1), (M['e2'] - .15, 2), (M['e3'] - .15, 3), (M['e4'] - .15, 4)]
for a, _ in STOPS[1:]: tl.sfx('whoosh', at=a, gain=.35)
BOTF = 2.4; tl.sfx('pop', at=BOTF); tl.sfx('ding', at=wt(T, 7), gain=.25)
ENDED = wt(R, 9); OFF = wt(F, 7)
tl.sfx('impact', at=M['not'] - .05, gain=.35); tl.sfx('impact', at=ENDED, gain=.3); tl.sfx('riser', at=M['live'] - 1.2, gain=.35); tl.sfx('powerup', at=M['live'] + .1, gain=.35)
MT = [wt(L, i) for i in (0, 1, 2)]
for a in MT: tl.sfx('coin', at=a, gain=.7)
tl.sfx('logo', at=M['cta'] + .15)
for i in range(3): tl.sfx('pop', at=OFF + i * .12, gain=.3)
GOLD, CREAM, INK = '#c9a14a', '#f4ead2', '#20302a'
rng = random.Random(9); DUST = [(rng.random() * W, rng.random() * 1300, rng.uniform(2, 5), rng.uniform(8, 26)) for _ in range(45)]
SERIF = 'DejaVu Serif'

def box(c, x, y, w, h, r, col, sh=14, a=.45):
    c.set_source_rgba(0, 0, 0, a); rrect(c, x + sh * .5, y + sh, w, h, r); c.fill(); c.set_source_rgb(*hexrgb(col)); rrect(c, x, y, w, h, r); c.fill()

def frame(c, x, y, w, h, inner):
    box(c, x - 46, y - 46, w + 92, h + 92, 10, '#8a6a24', 24); c.set_source_rgb(*hexrgb(GOLD)); c.rectangle(x - 34, y - 34, w + 68, h + 68); c.fill()
    c.set_source_rgb(*hexrgb('#7a5c1d')); c.rectangle(x - 10, y - 10, w + 20, h + 20); c.fill(); c.set_source_rgb(*hexrgb(inner)); c.rectangle(x, y, w, h); c.fill()

def plaque(c, x, y, a, b, w=720):
    box(c, x - w / 2, y, w, 168, 12, CREAM, 10); text(c, a, x, y + 72, 48, INK, SERIF); text(c, b, x, y + 136, 46, '#6b5a35', SERIF, False)

def spot(c, x, t, warm=0, on=1):
    g = cairo.RadialGradient(x, 760, 60, x, 760, 780); r, gg, b = (1, .93, .74)
    g.add_color_stop_rgba(0, r, gg, b, (.34 + .22 * warm) * on); g.add_color_stop_rgba(1, r, gg, b, 0); c.set_source(g); c.rectangle(x - 800, 0, 1600, 1600); c.fill()
    c.set_source_rgb(.08, .09, .09); c.save(); c.translate(x, 70); rrect(c, -50, -70, 100, 110, 20); c.fill(); c.restore()

def pedestal(c, x, y, w=420):
    c.set_source_rgba(0, 0, 0, .35); c.save(); c.translate(x, 1330); c.scale(1, .12); c.arc(0, 0, w * .75, 0, 7); c.restore(); c.fill()
    for (ww, yy, hh, col) in ((w + 70, y, 46, '#efe9dc'), (w, y + 46, 1330 - y - 86, '#d9d1bf'), (w + 70, 1290, 40, '#efe9dc')): c.set_source_rgb(*hexrgb(col)); c.rectangle(x - ww / 2, yy, ww, hh); c.fill()
    c.set_source_rgba(0, 0, 0, .1); c.rectangle(x + w * .28, y + 46, w * .22, 1330 - y - 86); c.fill()

def rope(c, x0, x1, t):
    for x in (x0, x1): c.set_source_rgb(*hexrgb(GOLD)); c.rectangle(x - 9, 1150, 18, 250); c.fill(); c.arc(x, 1142, 24, 0, 7); c.fill(); rrect(c, x - 52, 1392, 104, 20, 8); c.fill()
    c.set_source_rgb(*hexrgb('#9f1239')); c.set_line_width(26); c.set_line_cap(cairo.LINE_CAP_ROUND); s = 120 + math.sin(t * 1.6) * 8; c.move_to(x0, 1165); c.curve_to(x0 + (x1 - x0) * .3, 1165 + s, x0 + (x1 - x0) * .7, 1165 + s, x1, 1165); c.stroke()

def msg(c, x, y, name, s, col, w=700, size=52, k=1):
    if k <= 0: return
    c.save(); c.translate(x, y); c.scale(k, k); c.set_source_rgb(*hexrgb(col)); c.arc(44, 0, 44, 0, 7); c.fill()
    text(c, name, 110, -22, 42, col, align='left'); text(c, s, 110, 46, size, '#f2f3f5', bold=False, align='left'); c.restore()

def role(c, x, y, name, col, k=1):
    c.save(); c.translate(x, y); c.scale(k, k); c.select_font_face('Inter', 0, 1); c.set_font_size(48); w = c.text_extents(name)[4] + 130
    box(c, -w / 2, -42, w, 84, 42, '#1e1f22', 8); c.set_source_rgb(*hexrgb(col)); c.arc(-w / 2 + 50, 0, 18, 0, 7); c.fill(); text(c, name, 30, 17, 48, col); c.restore()

def robot(c, x, y, s, t):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.set_source_rgb(*hexrgb('#64748b')); c.set_line_width(14); c.move_to(0, -150); c.line_to(0, -205); c.stroke(); c.set_source_rgb(*hexrgb('#fbbf24')); c.arc(0, -215, 24, 0, 7); c.fill()
    box(c, -170, -150, 340, 270, 80, '#0ea5e9'); c.set_source_rgb(*hexrgb('#0f172a')); rrect(c, -128, -100, 256, 160, 60); c.fill(); b = .12 if t % 2.3 < .1 else 1
    c.set_source_rgb(*hexrgb('#fde68a'))
    for e in (-58, 58): c.save(); c.translate(e, -28); c.scale(1, b); c.arc(0, 0, 25, 0, 7); c.restore(); c.fill()
    c.set_line_width(10); c.arc(0, 0, 32, .4, math.pi - .4); c.stroke(); c.restore()

def room(c, i, t, warm):
    """exhibit i, drawn around x = 0 .. 1080; text stays left of x = 960"""
    X = 510
    if i == 0:
        spot(c, X, t); box(c, 70, 400, 880, 480, 16, '#7f1d1d', 22); c.set_source_rgb(*hexrgb(GOLD)); c.set_line_width(10); rrect(c, 94, 424, 832, 432, 10); c.stroke()
        text(c, 'THE MUSEUM OF', X, 530, 72, CREAM, SERIF); text(c, 'DEAD DISCORD', X, 675, 142, '#fbe7a8', 'Anton', False); text(c, 'SERVERS', X, 820, 142, '#fbe7a8', 'Anton', False)
        kw = back(prog(t, 3.3, .4))
        if kw > 0: c.save(); c.translate(700, 400); c.rotate(.1); c.scale(kw, kw); box(c, -230, -52, 460, 104, 14, '#fde047', 10); text(c, 'HALL OF UNUSED ROLES', 0, 20, 50, '#7f1d1d', 'Anton', False); c.restore()
        for j, (a, b, col, t0) in enumerate((('ADMISSION', 'still free', CREAM, -1), ('YOUR OWN DISCORD BOT', 'free, no code: Kyro bot maker', '#fde047', BOTF))):
            k = 1 if t0 < 0 else back(prog(t, t0, .35))
            if k <= 0: continue
            c.save(); c.translate(X, 1000 + j * 190); c.rotate((-.025, .02)[j]); c.scale(k, k); box(c, -430, -80, 860, 165, 18, col, 12)
            c.set_source_rgb(*hexrgb('#223a31'))
            for s in (-430, 430): c.arc(s, 0, 26, 0, 7); c.fill()
            text(c, a, 0, -8, 62, INK, 'Anton', False); text(c, b, 0, 58, 52, '#7f1d1d'); c.restore()
    elif i == 1:
        spot(c, X, t); frame(c, 140, 440, 740, 560, '#313338'); role(c, X, 530, 'Trial Mod', '#22c55e', 1.15)
        c.set_source_rgba(1, 1, 1, .12); c.rectangle(140, 600, 740, 4); c.fill(); text(c, 'DIRECT MESSAGES', 180, 660, 38, '#949ba4', align='left')
        for j, (n, col) in enumerate((('mia_07', '#38bdf8'), ('sam.exe', '#f472b6'), ('nightowl', '#a78bfa'))):
            y = 740 + j * 88; c.set_source_rgb(*hexrgb(col)); c.arc(220, y - 14, 32, 0, 7); c.fill(); text(c, n, 272, y - 2, 44, '#f2f3f5', align='left')
            text(c, 'Application', 272, y + 36, 32, '#949ba4', bold=False, align='left'); c.set_source_rgb(*hexrgb('#f23f43')); c.arc(820, y - 6, 20, 0, 7); c.fill()
        plaque(c, X, 1090, 'Exhibit 1: Trial Mod', 'given to: nobody')
        k = prog(t, M['not'], .2)
        if k > 0: s = lerp(2.2, 1, ease_out(k)); c.save(); c.translate(X + 30, 820); c.rotate(-.12); c.scale(s, s); c.set_source_rgba(.86, .15, .15, k); c.set_line_width(14); rrect(c, -360, -100, 720, 190, 18); c.stroke(); text(c, 'NEVER OPENED', 0, 45, 118, '#ef4444', 'Anton', False, alpha=k); c.restore()
    elif i == 2:
        spot(c, X, t); pedestal(c, X, 1010)
        bob = math.sin(t * 1.5) * 6; c.save(); c.translate(X, 790 + bob)   # the spreadsheet, under glass
        box(c, -230, -170, 460, 330, 8, '#f8fafc', 14); c.set_source_rgb(*hexrgb('#16a34a')); c.rectangle(-230, -170, 460, 56); c.fill(); text(c, 'economy_FINAL(3).xlsx', 0, -130, 30, '#ffffff')
        c.set_source_rgb(*hexrgb('#cbd5e1')); c.set_line_width(2)
        for r in range(5): c.move_to(-230, -60 + r * 52); c.line_to(230, -60 + r * 52); c.stroke()
        c.move_to(-40, -114); c.line_to(-40, 160); c.stroke()
        for r, (n, v) in enumerate((('user', 'coins'), ('mia_07', '#REF!'), ('sam.exe', '#REF!'), ('you', '#REF!'))):
            text(c, n, -210, -72 + r * 52, 30, '#0f172a', bold=(r == 0), align='left'); text(c, v, 10, -72 + r * 52, 30, '#0f172a' if r == 0 else '#dc2626', bold=(r == 0), align='left')
        c.restore()
        c.set_source_rgba(1, 1, 1, .12); c.move_to(X - 330, 1010); c.line_to(X - 330, 690); c.curve_to(X - 330, 320, X + 330, 320, X + 330, 690); c.line_to(X + 330, 1010); c.close_path(); c.fill_preserve(); c.set_source_rgba(1, 1, 1, .65); c.set_line_width(7); c.stroke()
        c.set_line_width(16); c.set_line_cap(cairo.LINE_CAP_ROUND); c.move_to(X - 280, 900); c.line_to(X - 280, 690); c.stroke()
        role(c, X, 440, 'Millionaire', '#eab308', 1.1)
        plaque(c, X, 1110, 'Exhibit 2: Millionaire', 'the economy: a spreadsheet')
        k = back(prog(t, ENDED, .3))
        if k > 0: c.save(); c.translate(720, 560); c.rotate(.1); c.scale(k, k); box(c, -230, -62, 460, 124, 62, '#b91c1c', 10); text(c, 'LAST EDITED 2023', 0, 22, 52, '#ffffff', 'Anton', False); c.restore()
    elif i == 3:
        spot(c, X, t); frame(c, 130, 440, 760, 580, '#2b2d31'); role(c, X, 530, '7-Day Streak', '#f97316', 1.1)
        for d in range(7):
            x = 205 + d * 102; y = 700; c.set_source_rgb(*hexrgb('#383a40')); rrect(c, x, y, 86, 120, 12); c.fill()
            text(c, 'MTWTFSS'[d], x + 43, y + 44, 34, '#949ba4'); text(c, str(d + 1), x + 43, y + 100, 44, '#f2f3f5')
        c.set_source_rgb(*hexrgb('#ef4444')); c.set_line_width(10); c.move_to(215, 712); c.line_to(281, 808); c.move_to(281, 712); c.line_to(215, 808); c.stroke()
        text(c, 'day 2: ?', 510, 920, 46, '#949ba4', bold=False)
        plaque(c, X, 1110, 'Exhibit 3: 7-Day Streak', 'held by: nobody', w=760)
        k = back(prog(t, OFF, .3))
        if k > 0: c.save(); c.translate(560, 640); c.rotate(-.08); c.scale(k, k); box(c, -330, -58, 660, 116, 58, '#4e5058', 10); text(c, 'NOBODY WAS COUNTING', 0, 22, 58, '#ffffff', 'Anton', False); c.restore()
    else:
        flick = 1 if t >= M['live'] else (.25 + .75 * (math.sin(t * 23) * math.sin(t * 7.3) > -.35))
        spot(c, X, t, warm, flick)
        if warm < .5:
            pedestal(c, X, 930); rope(c, 130, 890, t); box(c, X - 330, 980, 660, 150, 12, CREAM, 10); text(c, 'RESERVED', X, 1050, 66, '#7f1d1d', SERIF); text(c, 'for your roles', X, 1110, 48, INK, SERIF, False)
            c.set_source_rgba(1, 1, 1, .55); c.set_line_width(6); c.set_dash([22, 18], t * 20); rrect(c, X - 200, 520, 400, 390, 40); c.stroke(); c.set_dash([]); text(c, '?', X, 800, 250, '#ffffff', SERIF, alpha=.6)
        else:
            k = back(prog(t, M['live'] + .35, .5)); robot(c, X, 585, .9 * k, t)
            kn = back(prog(t, wt(L, 6), .3))
            if kn > 0: c.save(); c.translate(X, 725); c.scale(kn, kn); box(c, -290, -55, 580, 110, 55, '#ffffff', 10); text(c, "your bot's name", 0, 18, 56, '#111827'); c.restore()
            for a, s, s2, y, col in zip(MT, ('APPLICATIONS', 'ECONOMY', 'STREAKS'), ('no more DMs', 'no spreadsheet', 'counted for you'), (860, 1030, 1200), ('#16a34a', '#ca8a04', '#ea580c')):
                kk = back(prog(t, a, .35))
                if kk > 0: c.save(); c.translate(X, y); c.scale(kk, kk); box(c, -440, -74, 880, 148, 30, col, 12); text(c, s, -400, 24, 70, '#ffffff', 'Anton', False, 'left'); text(c, s2, 400, 16, 42, '#ffffff', align='right'); c.restore()

def camx(t):
    x = 0
    for a, i in STOPS[1:]: x += ease_io(prog(t, a, .65))
    return x

def draw(c, t):
    warm = ease_io(prog(t, M['live'], .6)); cx = camx(t)
    g = cairo.LinearGradient(0, 0, 0, 1400)
    for o, a, b in ((0, '#14241e', '#7c2d12'), (1, '#2c4a3e', '#c2571a')): g.add_color_stop_rgb(o, *[lerp(p, q, warm) for p, q in zip(hexrgb(a), hexrgb(b))])
    c.set_source(g); c.paint(); off = cx * 1080
    c.set_source_rgba(1, 1, 1, .035)
    for i in range(-1, 14): x = i * 90 - off % 180 + 0; (c.rectangle(x, 0, 45, 1340), c.fill())
    c.set_source_rgb(*hexrgb('#0d1714' if warm < .5 else '#5b210c')); c.rectangle(0, 1330, W, 30); c.fill()
    c.set_source_rgb(*hexrgb('#4a3322')); c.rectangle(0, 1360, W, H); c.fill(); c.set_source_rgba(0, 0, 0, .25); c.set_line_width(5)
    for i in range(-14, 15): x = W / 2 + i * 170 - off % 170; c.move_to(x, 1360); c.line_to(W / 2 + (x - W / 2) * 2.4, H); c.stroke()
    for i in range(5):
        if abs(i - cx) < 1: c.save(); c.translate((i - cx) * 1080, 0); room(c, i, t, warm if i == 4 else 0); c.restore()
    for x, y, r, v in DUST: c.set_source_rgba(1, .95, .8, .35); c.arc((x + math.sin(t * .6 + y) * 40 - off * 1.2) % W, (y + t * v) % 1300, r, 0, 7); c.fill()
    if t < M['cta']:
        if cx > .3:  # header keeps the promise visible
            k = clamp((cx - .3) * 3); c.set_source_rgba(*hexrgb('#7f1d1d'), k); rrect(c, 60, 190, 900, 150, 18); c.fill(); text(c, 'HALL OF UNUSED ROLES' if warm < .5 else 'NOT DEAD YET', 510, 264, 72, '#fbe7a8', 'Anton', False, alpha=k); text(c, 'Kyro: free, no-code Discord bot maker', 510, 320, 42, CREAM, alpha=k)
        if tl.line_at(t): c.set_source_rgba(0, 0, 0, .72); rrect(c, 90, 1400, 900, 140, 26); c.fill()
        captions(c, tl, t, y=1492, size=68, hi='#fde047', stroke=None, per=4, max_w=830)
    else:
        c.set_source_rgba(.05, .08, .07, .6 * prog(t, M['cta'], .3)); c.paint(); sw = math.sin(t * 2.2) * .02 * math.exp(-(t - M['cta']) * .4); k = ease_out(prog(t, M['cta'], .35))
        c.save(); c.translate(510, lerp(-700, 0, k)); c.rotate(sw); c.set_source_rgb(*hexrgb(GOLD)); c.set_line_width(10)
        for s in (-330, 330): c.move_to(s, -400); c.line_to(s, 560); c.stroke()
        box(c, -460, 560, 920, 560, 26, '#166534', 24); c.set_source_rgb(1, 1, 1); c.set_line_width(8); rrect(c, -434, 586, 868, 508, 16); c.stroke()
        text(c, 'EXIT  ·  GIFT SHOP', 0, 690, 66, '#bbf7d0', 'Anton', False); text(c, 'Make your own Discord bot', 0, 800, 58, '#ffffff'); text(c, 'kyrohosting.xyz', 0, 925, 100, '#fde047'); text(c, 'free plan  ·  no code', 0, 1030, 60, '#ffffff'); c.restore()

def bed(dur):
    """deserted-gallery waltz: harpsichord and bowed pad, 96 BPM; jumps to a bright double-time groove when the server wakes up"""
    n = int(dur * SR) + SR; out = np.zeros(n); b = 60 / 96; ch = [[57, 60, 64], [53, 57, 60], [50, 53, 57], [52, 56, 59]]; cut = M['live']
    mel = [76, 0, 72, 69, 0, 0, 77, 76, 74, 72, 0, 0, 74, 0, 69, 65, 0, 0, 71, 72, 71, 68, 0, 0]
    def harp(m, g, d=6): L = int(SR * .9); T = np.arange(L) / SR; return lowpass(osc('saw', note(m), L) + .6 * osc('saw', note(m + 12), L), 4200) * np.exp(-T * d) * g
    for s in range(int(cut / (b / 2))):
        t0 = s * b / 2; k = ch[(s // 6) % 4]
        if s % 6 == 0: L = int(SR * b * 3); T = np.arange(L) / SR; place(out, lowpass(sum(osc('saw', note(m), L) for m in k), 700) * np.minimum(1, T * 2) * np.minimum(1, (L / SR - T) * 2) * .05, t0); place(out, harp(k[0] - 12, .12, 4), t0)
        if s % 6 in (2, 4): place(out, harp(k[1], .06), t0); place(out, harp(k[2], .06), t0)
        if mel[s % 24]: place(out, harp(mel[s % 24], .09), t0)
    i, j = int((cut - .9) * SR), int((cut - .6) * SR); out[i:j] *= np.linspace(1, 0, j - i); out[j:] = 0
    b = 60 / 124; maj = [[60, 64, 67], [65, 69, 72], [57, 60, 64], [55, 59, 62]]
    for s in range(int((dur - cut) / (b / 2)) + 2):
        t0 = cut + s * b / 2; k = maj[(s // 8) % 4]; L = int(SR * .3); T = np.arange(L) / SR
        place(out, harp(k[s % 3] + 12, .09, 12), t0)
        if s % 2 == 0: place(out, kick() * .5, t0); place(out, osc('tri', note(k[0] - 24), L) * np.exp(-T * 6) * .3, t0)
        else: place(out, hat(True) * .25, t0)
        if s % 4 == 2: place(out, snare() * .35, t0)
    return (out / np.max(np.abs(out)) * .6).astype(np.float32)

AUDIO = mixdown(tl, DUR, bed(DUR), 0.42)
if __name__ == '__main__':
    import sys
    if sys.argv[1] == 'stills': stills(draw, [0.05, M['e1'] - .5, M['e1'] + 2.5, M['not'] + .6, M['e2'] + 3.2, M['e3'] + 2.8, M['e4'] + 1.5, M['mods'] + .9, M['cta'] - .3, M['cta'] + 1], sys.argv[2], scale=.25)
    else: render(draw, DUR, sys.argv[1], AUDIO)
    print(round(DUR, 2), {k: round(v, 1) for k, v in M.items()})
