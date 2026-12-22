"""Style 19: late-night zodiac horoscope (Bot News Network). Night-sky gradient, twinkling stars, a slow gold zodiac wheel,
tarot cards that flip in one per sign with a constellation drawing itself on. Hook: horoscope / prediction.
Video 2026-12-21-bnn-horoscope (BNN ep. 4, Christmas week): busy holiday servers -> bot rewards (free Pro),
the honest catch (free bots nap after 5 days), lucky item = a bot with your server's name.
Facts: kyro_free, kyro_no_code, kyro_bot_rewards, kyro_sleep, kyro_branding."""
import math
import numpy as np
from core import *
from core import _env

GOLD, GOLD2, INK, NIGHT1, NIGHT2, RED = '#f5c96a', '#ffe7a8', '#1b1036', '#0b0626', '#341257', '#e11d48'
V = 'af_nova'
tl = Timeline()
# ElevenLabs take, cut into one clip per line (assets/vo_2026-12-21-bnn-horoscope_<n>.mp3 + .words.json)
_VO = iter(range(99))
def vo(_text, _voice=None, _speed=None, gap=0.12):
    i = next(_VO); base = os.path.join(HERE, 'assets', f'vo_2026-12-21-bnn-horoscope_{i}')
    return tl.say_file(base + '.mp3', base + '.words.json', gap=gap)
tl.wait(0.1)
vo("Bot News Network horoscope, Christmas week. What do the stars say about your Discord server?", V, 1.1, gap=0.3); tl.mark('aries'); tl.sfx('riser', at=tl.t - 0.5, gain=0.5)
vo("Aries. Everyone's home for the holidays. Your chat will be loud.", V, 1.08, gap=0.3); tl.mark('cancer')
vo("Cancer. Someone posts the same cat picture. Again. Let it happen.", V, 1.08, gap=0.3); tl.mark('leo')
vo("Leo. Big week for your bot. Twenty plus people using it, and a hundred plus commands in a day?", V, 1.1, gap=0.1)
tl.mark('pro'); vo("Free Pro, the next day.", V, 1.0, gap=0.3); tl.mark('cap')
vo("Capricorn. On the free plan, a bot nobody uses for five days takes a nap. One click wakes it.", V, 1.1, gap=0.45); tl.mark('lucky')
vo("Lucky item of the week: a bot with your server's name on it.", V, 1.05, gap=0.35); tl.mark('cta'); tl.sfx('logo', at=tl.t + 0.2)
vo("Make yours free, no code. Kyro hosting dot X Y Z.", V, 1.05, gap=0.2)
DUR = tl.t + 1.8; M = tl.marks
for k in ('aries', 'cancer', 'leo', 'cap', 'lucky'): tl.sfx('whoosh' if False else 'ping', at=M[k] - 0.05, gain=0.35)
tl.sfx('powerup', at=M['pro'] + 0.05, gain=0.5)

# ---------------------------------------------------------------- music: celestial bed (harp arps, warm pad, sleigh bells)
def celestial(dur, bpm=120, drop=None):
    n = int(dur * SR) + SR; out = np.zeros(n); beat = 60 / bpm
    chords = [[57, 60, 64, 69], [53, 57, 60, 65], [48, 52, 55, 60], [55, 59, 62, 67]]  # Am F C G
    bar = beat * 4; bars = int(dur / bar) + 2
    for b in range(bars):
        ch = chords[b % 4]; t0 = b * bar
        ln = int(bar * SR)
        pad = sum(osc('tri', note(m - 12), ln) * 0.05 + osc('sine', note(m), ln, 0.3) * 0.04 for m in ch[:3])
        env = np.minimum(1, np.arange(ln) / (0.3 * SR)) * np.minimum(1, (ln - np.arange(ln)) / (0.3 * SR))
        place(out, lowpass(pad * env, 1800), t0)
        place(out, osc('sine', note(ch[0] - 24), ln) * 0.12 * env, t0)  # soft bass
        for i in range(8):  # harp/glock arpeggio in eighths
            m = ch[[0, 1, 2, 3, 2, 1, 2, 3][i]] + 12
            k = int(0.6 * SR); x = (osc('sine', note(m), k) + 0.3 * osc('sine', note(m) * 2, k)) * _env(k, 0.003, 0.35)
            place(out, x * 0.10, t0 + i * beat / 2)
        for i in range(8):  # sleigh-bell shaker
            place(out, hat(i % 2 == 1) * (0.10 if i % 2 else 0.06), t0 + i * beat / 2)
        place(out, kick() * 0.18, t0); place(out, kick() * 0.14, t0 + 2 * beat)
    if drop is not None:
        a, b_ = int((drop - 0.4) * SR), int(drop * SR); out[a:b_] *= 0.05
    return out

# ---------------------------------------------------------------- static layers
sky = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); sc = cairo.Context(sky)
g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *hexrgb(NIGHT1)); g.add_color_stop_rgb(1, *hexrgb(NIGHT2))
sc.set_source(g); sc.paint()
rng = np.random.default_rng(21)
STARS = [(rng.random() * W, rng.random() * H, rng.random() * 2.4 + 0.6, rng.random() * 6.28) for _ in range(260)]
SIGNS = '♈♉♊♋♌♍♎♏♐♑♒♓'

def stars(c, t):
    for x, y, r, ph in STARS:
        a = 0.35 + 0.65 * (0.5 + 0.5 * math.sin(t * 2.2 + ph))
        c.set_source_rgba(1, 0.96, 0.85, a); c.new_path(); c.arc(x, (y + t * 6) % H, r, 0, 7); c.fill()

def wheel(c, t, alpha):
    cx, cy, R = W / 2, 820, 430
    c.save(); c.translate(cx, cy); c.rotate(t * 0.12)
    c.set_source_rgba(*hexrgb(GOLD), 0.45 * alpha); c.set_line_width(3)
    for r in (R, R - 90, R - 300): c.new_path(); c.arc(0, 0, r, 0, 7); c.stroke()
    for i in range(12):
        a = i / 12 * 2 * math.pi
        c.move_to(math.cos(a) * (R - 90), math.sin(a) * (R - 90)); c.line_to(math.cos(a) * R, math.sin(a) * R); c.stroke()
        a2 = a + math.pi / 12
        c.save(); c.translate(math.cos(a2) * (R - 45), math.sin(a2) * (R - 45)); c.rotate(a2 + math.pi / 2)
        text(c, SIGNS[i], 0, 20, 54, GOLD, 'DejaVu Sans', alpha=0.8 * alpha); c.restore()
    c.restore()

def lower_third(c, t):
    k = ease_out(prog(t, 0.9, 0.35))
    if k <= 0: return
    y = 1330; x = -900 * (1 - k) + 40
    c.set_source_rgb(*hexrgb(RED)); rrect(c, x, y, 170, 120, 10); c.fill()
    text(c, 'BNN', x + 85, y + 80, 56, '#ffffff', 'Archivo Black')
    c.set_source_rgba(1, 1, 1, 0.95); rrect(c, x + 160, y, 760, 120, 10); c.fill()
    text(c, 'sponsored by your own bot', x + 182, y + 44, 30, '#6b21a8', 'Inter', align='left')
    text(c, 'Kyro: free, no-code Discord bot maker', x + 182, y + 94, 35, INK, 'Inter', align='left')

def card(c, t, t0, sign, name, lines, consts, hi=None, t_out=None):
    """tarot card flips in (x-scale), constellation draws itself, prediction text below"""
    k = prog(t, t0, 0.4)
    if k <= 0: return
    if t_out is not None and t > t_out - 0.25: k = max(0.0, (t_out - t) / 0.25)
    if k <= 0: return
    sx = ease_out(k)
    cw, ch, cx, cy = 680, 900, W / 2, 800
    c.save(); c.translate(cx, cy); c.scale(max(0.02, sx), 1); c.rotate((1 - sx) * 0.08)
    c.set_source_rgba(0, 0, 0, 0.35); rrect(c, -cw / 2 + 14, -ch / 2 + 18, cw, ch, 34); c.fill()
    g2 = cairo.LinearGradient(0, -ch / 2, 0, ch / 2); g2.add_color_stop_rgb(0, *hexrgb('#2b145a')); g2.add_color_stop_rgb(1, *hexrgb('#120a2e'))
    c.set_source(g2); rrect(c, -cw / 2, -ch / 2, cw, ch, 34); c.fill()
    c.set_source_rgb(*hexrgb(GOLD)); c.set_line_width(6); rrect(c, -cw / 2 + 16, -ch / 2 + 16, cw - 32, ch - 32, 26); c.stroke()
    c.set_line_width(2); rrect(c, -cw / 2 + 30, -ch / 2 + 30, cw - 60, ch - 60, 20); c.stroke()
    text(c, sign, 0, -ch / 2 + 170, 130, GOLD2, 'DejaVu Sans')
    text(c, name.upper(), 0, -ch / 2 + 250, 58, GOLD, 'Cinzel' if False else 'Archivo Black')
    # constellation
    kc = prog(t, t0 + 0.35, 0.9)
    pts = [(x * 1.0, y * 1.0) for x, y in consts]
    c.set_source_rgba(*hexrgb(GOLD2), 0.8); c.set_line_width(3)
    nseg = (len(pts) - 1) * kc
    for i in range(len(pts) - 1):
        f = clamp(nseg - i)
        if f <= 0: break
        (x1, y1), (x2, y2) = pts[i], pts[i + 1]
        c.move_to(x1, y1 - 80); c.line_to(x1 + (x2 - x1) * f, y1 - 80 + (y2 - y1) * f); c.stroke()
    for i, (x, y) in enumerate(pts):
        if kc * (len(pts) - 1) >= i - 0.01:
            tw_ = 0.7 + 0.3 * math.sin(t * 6 + i)
            c.set_source_rgba(1, 0.95, 0.8, tw_); c.new_path(); c.arc(x, y - 80, 9, 0, 7); c.fill()
    # prediction text
    for j, (s, col, size) in enumerate(lines):
        kk = prog(t, t0 + 0.6 + j * 0.45, 0.3)
        if kk <= 0: continue
        text(c, s, 0, 230 + j * 78 + (1 - ease_out(kk)) * 20, size, col, 'Inter', alpha=kk)
    c.restore()

def lucky(c, t, t0):
    k = back(prog(t, t0, 0.45))
    if k <= 0: return
    c.save(); c.translate(W / 2, 800); c.scale(k, k)
    text(c, 'LUCKY ITEM', 0, -420, 64, GOLD, 'Archivo Black')
    text(c, 'of the week', 0, -350, 44, GOLD2, 'Inter')
    # Discord-style member card for the server's own bot
    c.set_source_rgb(*hexrgb('#232428')); rrect(c, -380, -260, 760, 520, 30); c.fill()
    c.set_source_rgb(*hexrgb('#f5c96a')); rrect(c, -380, -260, 760, 150, 30); c.fill(); c.rectangle(-380, -150, 760, 40); c.fill()
    c.set_source_rgb(*hexrgb('#232428')); c.arc(-230, -100, 92, 0, 7); c.fill()
    c.set_source_rgb(*hexrgb('#7c3aed')); c.arc(-230, -100, 78, 0, 7); c.fill()
    text(c, '★', -230, -72, 84, GOLD2, 'DejaVu Sans')
    text(c, 'YOUR SERVER', -340, 70, 54, '#ffffff', 'Archivo Black', align='left')
    c.set_source_rgb(*hexrgb('#5865f2')); rrect(c, 180, 26, 110, 52, 10); c.fill()
    text(c, 'BOT', 235, 64, 34, '#ffffff', 'Inter')
    text(c, 'your name · your picture', -340, 150, 40, '#b5bac1', 'Inter', align='left')
    text(c, 'your banner · your bio', -340, 205, 40, '#b5bac1', 'Inter', align='left')
    c.restore()
    c.new_path()
    for i in range(10):  # sparkle burst
        a = i / 10 * 6.28 + t; r = 470 + 40 * math.sin(t * 3 + i)
        c.set_source_rgba(*hexrgb(GOLD2), 0.7); c.new_path(); c.arc(W / 2 + math.cos(a) * r, 800 + math.sin(a) * r * 0.8, 6, 0, 7); c.fill()

ARIES = [(-170, 40), (-60, -10), (60, 0), (170, 60)]
CANCER = [(-150, 60), (-40, 10), (0, -60), (60, 20), (160, 80)]
LEO = [(-180, 40), (-110, -40), (-20, -60), (40, -10), (0, 50), (110, 60), (180, 10)]
CAPR = [(-170, -40), (-60, 30), (40, 70), (150, 20), (170, -60), (60, -30)]

def draw(c, t):
    c.set_source_surface(sky, 0, 0); c.paint()
    stars(c, t)
    in_cards = t > M['aries'] - 0.2
    wheel(c, t, 0.35 if in_cards else 1.0)
    if t < M['aries']:
        k = back(prog(t, -0.25, 0.5))
        c.save(); c.translate(W / 2, 760); c.scale(k, k)
        text(c, "YOUR SERVER'S", 0, -40, 88, GOLD2, 'Archivo Black')
        text(c, 'HOROSCOPE', 0, 70, 112, GOLD, 'Archivo Black')
        c.restore()
        text(c, 'for your Discord server', W / 2, 590, 56, '#ffffff', 'Inter', alpha=prog(t, -0.2, 0.3))
        text(c, 'Christmas week edition', W / 2, 1000, 54, GOLD2, 'Inter', alpha=prog(t, 0.4, 0.4))
    else:
        text(c, 'BNN HOROSCOPE · CHRISTMAS WEEK', W / 2, 250, 40, GOLD, 'Inter', alpha=0.9)
    card(c, t, M['aries'] - 0.15, '♈', 'Aries', [("everyone's home", '#ffffff', 52), ('chat gets LOUD', GOLD2, 60)], ARIES, t_out=M['cancer'])
    card(c, t, M['cancer'] - 0.15, '♋', 'Cancer', [('the same cat pic.', '#ffffff', 52), ('again.', GOLD2, 60), ('let it happen', '#ffffff', 44)], CANCER, t_out=M['leo'])
    card(c, t, M['leo'] - 0.15, '♌', 'Leo', [('20+ people use your bot', '#ffffff', 46), ('+ 100+ commands a day', '#ffffff', 46)], LEO, t_out=M['cap'])
    if M['pro'] - 0.1 < t < M['cap']:
        k = back(prog(t, M['pro'] - 0.05, 0.35))
        c.save(); c.translate(W / 2, 1210); c.scale(k, k); c.rotate(-0.04)
        c.set_source_rgb(*hexrgb(GOLD)); rrect(c, -360, -70, 720, 120, 24); c.fill()
        text(c, '= FREE PRO next day', 0, 12, 50, INK, 'Archivo Black'); c.restore()
    card(c, t, M['cap'] - 0.15, '♑', 'Capricorn', [('free bot, unused 5 days?', '#ffffff', 46), ('it naps. zzz', GOLD2, 58), ('1 click wakes it', '#ffffff', 46)], CAPR, t_out=M['lucky'])
    if M['lucky'] - 0.1 < t < M['cta']: lucky(c, t, M['lucky'])
    if t >= M['cta']:
        k = back(prog(t, M['cta'], 0.45))
        c.save(); c.translate(W / 2, 700); c.scale(k, k)
        text(c, 'Make your own', 0, -120, 70, '#ffffff', 'Inter')
        text(c, 'Discord bot', 0, -20, 110, GOLD, 'Archivo Black')
        text(c, 'free · no code', 0, 80, 64, GOLD2, 'Inter')
        c.set_source_rgb(*hexrgb(GOLD)); rrect(c, -380, 170, 760, 140, 70); c.fill()
        text(c, 'kyrohosting.xyz', 0, 262, 72, INK, 'Archivo Black')
        text(c, 'link in bio', 0, 410, 50, '#ffffff', 'Inter', alpha=prog(t, M['cta'] + 1.0, 0.4))
        c.restore()
    elif t > 0.9:
        lower_third(c, t)
    captions(c, tl, t, y=1530, size=70, color='#ffffff', hi=GOLD, stroke=INK, per=3)

AUDIO = mixdown(tl, DUR, celestial(DUR, 120, drop=M['lucky'] - 0.05), 0.5)
if __name__ == '__main__':
    import sys
    if len(sys.argv) > 2 and sys.argv[1] == 'stills':
        stills(draw, [float(x) for x in sys.argv[3].split(',')], sys.argv[2]); print(round(DUR, 2), {k: round(v, 2) for k, v in M.items()})
    else:
        render(draw, DUR, sys.argv[1], AUDIO)
        print(round(DUR, 2))
