"""Style 8: soft clay stop-motion (15 fps holds, squash and stretch, handmade jitter). Video 2026-12-25-clay-birthday-confession.
Hook: confession ('I've never remembered a single member's birthday'), building on the confession reel 'Nobody in my server knows my
bot isn't mine' (best watch share in W52). Topic: birthdays (register once, announce, birthday role, private option).
Facts: kyro_free, kyro_no_code, kyro_birthdays, kyro_branding, kyro_signup_credit."""
import math
import numpy as np
from core import *

V = 'af_bella'
tl = Timeline()
tl.wait(0.1)
tl.say("Confession: I've never remembered a single member's birthday.", V, 1.08, gap=0.2); tl.mark('how')
HL = tl.say("They all think I do. The truth? My own Discord bot. Free, no code.", V, 1.1, gap=0.3); tl.mark('day')
tl.say("Everyone types their birthday once. Just the month and day.", V, 1.08, gap=0.25); tl.mark('ann'); tl.sfx('ding', gain=0.6)
tl.say("On the day, the bot announces it in our channel,", V, 1.08, gap=0.1); tl.mark('role'); tl.sfx('powerup', gain=0.45)
tl.say("and hands them the birthday role.", V, 1.05, gap=0.3); tl.mark('quiet')
tl.say("Shy? Anyone can keep theirs private.", V, 1.05, gap=0.35); tl.mark('thanks')
tl.say("Everyone thanks me. I just say: you're welcome.", V, 1.05, gap=0.35); tl.mark('cta'); tl.sfx('logo', at=tl.t + 0.2)
tl.say("Make your own bot free at Kyro hosting dot X Y Z.", V, 1.05, gap=0.2)
DUR = tl.t + 1.6; M = tl.marks
FREE = HL['words'][3][1]          # 'The truth?': the free, no-code card lands here
tl.sfx('pop', at=FREE, gain=0.6)
for i in range(10): tl.sfx('pop', at=M['thanks'] + 0.15 + i * 0.09, gain=0.3)

PAL = ['#fca5a5', '#fdba74', '#86efac', '#67e8f9', '#a5b4fc', '#f0abfc', '#fda4af', '#fde047', '#99f6e4', '#c4b5fd']
rng = np.random.default_rng(11)
CROWD = sorted([(rng.uniform(110, 960), rng.uniform(1200, 1380), PAL[i], rng.uniform(0.8, 1.1)) for i in range(10)], key=lambda m: m[1])
tex = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); tc = cairo.Context(tex)
for _ in range(14000):
    tc.set_source_rgba(0, 0, 0, rng.uniform(0.01, 0.05)); tc.arc(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(1, 4), 0, 7); tc.fill()

def blob(c, x, y, r, col, t, squash=0.0, face=True, look=0.0, blink_seed=0, antenna=False, crown=0.0):
    sx, sy = 1 + squash, 1 - squash
    c.save(); c.translate(x, y); c.scale(sx, sy)
    c.set_source_rgba(0, 0, 0, 0.18); c.save(); c.scale(1, 0.25); c.arc(0, r * 4.1 / sy, r * 0.95, 0, 7); c.restore(); c.fill()  # soft shadow
    base = np.array(hexrgb(col))
    g = cairo.RadialGradient(-r * 0.35, -r * 0.45, r * 0.1, 0, 0, r * 1.05)
    g.add_color_stop_rgb(0, *np.clip(base * 1.18 + 0.08, 0, 1)); g.add_color_stop_rgb(0.6, *base); g.add_color_stop_rgb(1, *(base * 0.7))
    c.move_to(r, 0)
    for i in range(1, 41):  # slightly lumpy outline, like hand-shaped clay
        a = i / 40 * 2 * math.pi; rr = r * (1 + 0.025 * math.sin(a * 5 + blink_seed))
        c.line_to(math.cos(a) * rr, math.sin(a) * rr * 0.95)
    c.close_path(); c.set_source(g); c.fill()
    if antenna:
        c.set_source_rgb(*(base * 0.8)); c.set_line_width(r * 0.08); c.move_to(0, -r * 0.92); c.line_to(0, -r * 1.3); c.stroke()
        c.set_source_rgb(*hexrgb('#fde047')); c.arc(0, -r * 1.38, r * 0.12, 0, 7); c.fill()
    if face:
        blink = (int(t * 15) + blink_seed * 7) % 45 < 2
        for ex in (-0.32, 0.32):
            c.set_source_rgb(1, 1, 1); c.save(); c.translate(ex * r, -r * 0.12); c.scale(1, 0.15 if blink else 1); c.arc(0, 0, r * 0.17, 0, 7); c.fill(); c.restore()
            if not blink: c.set_source_rgb(0.1, 0.1, 0.12); c.arc(ex * r + look * r * 0.06, -r * 0.1, r * 0.08, 0, 7); c.fill()
        c.set_source_rgb(0.25, 0.1, 0.1); c.set_line_width(r * 0.06); c.arc(0, r * 0.15, r * 0.25, 0.3, math.pi - 0.3); c.stroke()
    if crown > 0:
        c.save(); c.translate(0, -r * 1.0 - (1 - crown) * 400); c.rotate(-0.15); c.scale(1.7, 1.7)
        c.set_source_rgb(*hexrgb('#facc15'))
        c.move_to(-r * 0.45, 0); c.line_to(-r * 0.45, -r * 0.35); c.line_to(-r * 0.22, -r * 0.15); c.line_to(0, -r * 0.42); c.line_to(r * 0.22, -r * 0.15); c.line_to(r * 0.45, -r * 0.35); c.line_to(r * 0.45, 0); c.close_path(); c.fill()
        text(c, 'PRO', 0, -r * 0.06, r * 0.18, '#7c2d12'); c.restore()
    c.restore()

def plate(c, s, x, y, size, col='#3f2d20', bg='#fef3c7', a=1.0):
    font(c, size); w = tw(c, s) + size
    c.set_source_rgba(*hexrgb(bg), a); rrect(c, x - w / 2, y - size * 1.05, w, size * 1.5, size * 0.5); c.fill()
    text(c, s, x, y, size, col, alpha=a)


def cake(c, x, y, k, tq):
    if k <= 0: return
    c.save(); c.translate(x, y); c.scale(k, k)
    for (w, h, yy, col) in ((260, 90, 0, '#f9a8d4'), (200, 80, -90, '#fbcfe8')):
        c.set_source_rgba(0, 0, 0, .15); rrect(c, -w / 2 + 6, yy - h + 8, w, h, 20); c.fill(); c.set_source_rgb(*hexrgb(col)); rrect(c, -w / 2, yy - h, w, h, 20); c.fill()
    c.set_source_rgb(1, 1, 1)
    for i in range(7): c.arc(-90 + i * 30, -90, 16, 0, math.pi); c.fill()
    for i in (-50, 0, 50):
        c.set_source_rgb(*hexrgb('#60a5fa')); c.rectangle(i - 7, -230, 14, 60); c.fill()
        f = 1 + .15 * math.sin(tq * 20 + i); c.set_source_rgb(*hexrgb('#fb923c')); c.save(); c.translate(i, -248); c.scale(1, 1.5 * f); c.arc(0, 0, 11, 0, 7); c.restore(); c.fill()
    c.restore()

def bubble(c, s, x, y, size, k, bg='#ffffff', col='#3f2d20'):
    if k <= 0: return
    c.save(); c.translate(x, y); c.scale(k, k); font(c, size); w = tw(c, s) + size * 1.2
    c.set_source_rgba(0, 0, 0, .15); rrect(c, -w / 2 + 6, -size * 1.05 + 8, w, size * 1.6, size * .6); c.fill()
    c.set_source_rgb(*hexrgb(bg)); rrect(c, -w / 2, -size * 1.05, w, size * 1.6, size * .6); c.fill()
    c.move_to(-20, size * .5); c.line_to(0, size * 1.1); c.line_to(20, size * .5); c.close_path(); c.fill()
    text(c, s, 0, size * .05, size, col); c.restore()

def draw(c, t):
    tq = math.floor(t * 15) / 15
    jit = lambda k: math.sin(tq * 91 + k) * 1.6
    c.set_source_rgb(*hexrgb('#fbcfe8' if t < M['ann'] else '#fde68a')); c.paint()
    for i in range(9):   # bunting
        x = 60 + i * 120; c.set_source_rgb(*hexrgb(PAL[i])); c.move_to(x, 120 + jit(i)); c.line_to(x + 100, 120 + jit(i + 1)); c.line_to(x + 50, 210); c.close_path(); c.fill()
    c.set_source_rgb(*hexrgb('#d6b48c')); c.rectangle(0, 1160, W, H); c.fill()
    sweat = M['how'] - .1 > t > .3
    # me (pink), sweating at the confession, smug at the end
    smug = t >= M['thanks']
    blob(c, 260 + jit(1), 930 + jit(2), 140, '#f472b6', tq, squash=0.05 * math.sin(tq * 4), look=1.0, blink_seed=2)
    if sweat: c.set_source_rgb(*hexrgb('#7dd3fc')); c.arc(370, 830 + (tq * 60) % 60, 16, 0, 7); c.fill()
    plate(c, 'me', 260, 1120, 40, '#ffffff', '#be185d')
    # the bot (blue), with the server's own name
    sq = 0.07 * math.sin(tq * 5)
    if M['ann'] <= t < M['ann'] + 0.5: sq = 0.22 * math.sin(prog(t, M['ann'], 0.5) * math.pi)
    blob(c, 780 + jit(9), 900 + jit(8), 170, '#38bdf8', tq, squash=sq, antenna=True, blink_seed=3, look=-1.0)
    plate(c, 'CRUMBS', 780, 1120, 42, '#ffffff', '#0369a1')
    # Mia, the birthday member
    if M['day'] <= t < M['thanks']:
        k = back(prog(tq, M['day'], .35)); blob(c, 540 + jit(5), 1300, 80 * k, '#fde047', tq, blink_seed=5, look=0)
        plate(c, 'Mia', 540, 1440, 36, '#3f2d20', '#fef9c3', a=min(1, k))
        if t >= M['role']:
            kk = back(prog(tq, M['role'] + .2, .4)); c.save(); c.translate(540, 1170 - (1 - min(1, kk)) * 300); bubble(c, 'Birthday', 0, 0, 40, kk, '#f472b6', '#ffffff'); c.restore()
    # hook and steps
    if t < M['how']:
        plate(c, 'confession:', 540, 380, 64); plate(c, "I never remember birthdays", 540, 490, 60, '#ffffff', '#be185d'); plate(c, 'in my Discord server', 540, 590, 46)
    elif t < M['day']:
        plate(c, 'they think I do', 540, 380, 64)
        k = back(prog(tq, FREE, .35))
        if k > 0: c.save(); c.translate(540, 500); c.scale(k, k); plate(c, 'my own Discord bot', 0, 0, 60, '#ffffff', '#0369a1'); plate(c, 'free, no-code bot maker: Kyro', 0, 95, 44); c.restore()
    elif t < M['ann']:
        plate(c, '1. type it once', 540, 380, 64)
        k = back(prog(tq, M['day'] + .5, .35)); bubble(c, '/birthday  ·  Mar 14', 540, 520, 54, k, '#1e293b', '#f8fafc')
    elif t < M['quiet']:
        plate(c, '2. on the day', 540, 360, 64)
        bubble(c, 'Happy birthday, Mia!', 540, 500, 56, back(prog(tq, M['ann'] + .1, .35)), '#1e293b', '#f8fafc')
        cake(c, 540, 820, back(prog(tq, M['ann'] + .4, .4)) * .8, tq)
        if t >= M['role']: plate(c, '+ birthday role', 540, 640, 46, '#ffffff', '#be185d')
    elif t < M['thanks']:
        plate(c, '3. shy? keep it private', 540, 380, 60)
        k = back(prog(tq, M['quiet'] + .2, .35)); bubble(c, 'Mia: private', 540, 520, 52, k, '#1e293b', '#f8fafc')
    elif t < M['cta']:
        for i, (x, y, col, s) in enumerate(CROWD):
            k = back(prog(tq, M['thanks'] + .15 + i * .09, .3))
            if k > 0: blob(c, x + jit(i), y - abs(math.sin(tq * 6 + i)) * 20, 50 * s * k, col, tq, look=(260 - x) / 400, blink_seed=i)
        bubble(c, 'thank you!!', 700, 640, 52, back(prog(tq, M['thanks'] + .3, .3)))
        bubble(c, "you're welcome", 330, 520, 56, back(prog(tq, M['thanks'] + 1.6, .35)), '#be185d', '#ffffff')
    if t >= M['cta']:
        k = back(prog(t, M['cta'], 0.5)); c.save(); c.translate(540, 480); c.scale(k, k)
        plate(c, 'Make your own Discord bot', 0, -120, 50); plate(c, 'kyrohosting.xyz', 0, 0, 84, '#ffffff', '#0369a1'); plate(c, 'free plan · no code · $5 credit', 0, 115, 40)
        c.restore()
    c.set_source_surface(tex, 0, 0); c.paint()
    if t < M['cta']:
        captions(c, tl, t, y=1530, size=64, color='#ffffff', hi='#fde047', stroke='#3f2d20', per=3)

AUDIO = mixdown(tl, DUR, music('marimba', DUR, bpm=116), 0.45)
if __name__ == '__main__':
    import sys
    if sys.argv[1] == 'stills': stills(draw, [0.05, 2.0, FREE + .6, M['day'] + 1.5, M['ann'] + 1, M['role'] + 1, M['quiet'] + 1, M['thanks'] + 2.2, M['cta'] + 1], sys.argv[2], scale=.25)
    else: render(draw, DUR, sys.argv[1], AUDIO)
    print(round(DUR, 2), {k: round(v, 1) for k, v in M.items()})
