"""Style 8: soft clay stop-motion (15 fps holds, squash and stretch, handmade jitter).
Hook: curiosity brag ('my bot earned its own upgrade'). Topic: bot rewards (20+ people, 100+ commands a day = free Pro tomorrow)."""
import math
import numpy as np
from core import *

V = 'af_bella'
tl = Timeline()
tl.wait(0.1)
tl.say("My bot earned its own upgrade.", V, 1.06, gap=0.25); tl.mark('deal')
tl.say("Here's the deal.", V, 1.05, gap=0.15); tl.mark('people')
tl.say("If twenty people use it,", V, 1.08, gap=0.1); tl.mark('cmds')
tl.say("and it runs a hundred commands in a day,", V, 1.1, gap=0.2); tl.mark('pro'); tl.sfx('powerup', gain=0.5)
tl.say("you get Pro free, the next day.", V, 1.05, gap=0.3); tl.mark('busy')
tl.say("Your server keeps it busy. It keeps itself upgraded.", V, 1.08, gap=0.25); tl.mark('cta'); tl.sfx('logo', at=tl.t + 0.2)
tl.say("Make yours free at Kyro hosting dot X Y Z.", V, 1.05, gap=0.2)
DUR = tl.t + 1.5; M = tl.marks
for i in range(20): tl.sfx('pop', at=M['people'] + 0.1 + i * 0.07, gain=0.35)

PAL = ['#fca5a5', '#fdba74', '#fde047', '#86efac', '#67e8f9', '#a5b4fc', '#f0abfc', '#fda4af']
rng = np.random.default_rng(5)
MEMBERS = [(rng.uniform(110, 970), rng.uniform(1110, 1400), PAL[i % 8], rng.uniform(0.8, 1.15)) for i in range(20)]
MEMBERS.sort(key=lambda m: m[1])
# clay surface texture, made once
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

def draw(c, t):
    tq = math.floor(t * 15) / 15           # stop-motion: everything moves in 15 fps steps
    jit = lambda k: math.sin(tq * 91 + k) * 1.6
    day = prog(t, M['pro'] - 0.3, 1.0)
    top = np.array(hexrgb('#fde68a')) * (1 - day) + np.array(hexrgb('#bfdbfe')) * day
    c.set_source_rgb(*top); c.paint()
    c.set_source_rgb(*hexrgb('#d6b48c')); c.rectangle(0, 1180, W, H); c.fill()  # clay table
    # sun moves across: 'the next day'
    sx = lerp(860, 180, prog(t, M['pro'] - 0.3, 1.2)) if t > M['pro'] - 0.3 else 860
    blob(c, sx + jit(1), 300 + jit(2), 70, '#facc15', tq, face=False)
    # members
    if t >= M['people']:
        for i, (x, y, col, s) in enumerate(MEMBERS):
            k = back(prog(tq, M['people'] + 0.1 + i * 0.07, 0.3))
            if k <= 0: continue
            hop = abs(math.sin(tq * 6 + i)) * 0.08 if t > M['cmds'] else 0
            blob(c, x + jit(i), y + jit(i + 3) - hop * 300 * (i % 2), 46 * s * k, col, tq, squash=0.06 * math.sin(tq * 6 + i), look=(540 - x) / 400, blink_seed=i)
    # the bot
    squash = 0.07 * math.sin(tq * 5)
    if M['pro'] <= t < M['pro'] + 0.5: squash = 0.25 * math.sin(prog(t, M['pro'], 0.5) * math.pi)
    crown = ease_out(prog(tq, M['pro'] + 0.3, 0.6)) if t >= M['pro'] + 0.3 else 0
    blob(c, 540 + jit(9), 830 + jit(8), 205, '#38bdf8', tq, squash=squash, antenna=True, blink_seed=3, crown=crown)
    plate(c, 'CRUMBS', 540, 1090, 44, '#ffffff', '#0369a1')
    # command sparks flying from members to the bot + counter
    if M['cmds'] <= t < M['pro'] + 0.5:
        n = min(100, int(100 * prog(t, M['cmds'], M['pro'] - M['cmds'])))
        for j in range(6):
            i = (int(tq * 15) + j * 3) % 20; x, y, col, _ = MEMBERS[i]; k = ((tq * 15 + j * 2.5) % 15) / 15
            c.set_source_rgb(*hexrgb(col)); c.arc(lerp(x, 540, k), lerp(y - 40, 830, k) - math.sin(k * math.pi) * 120, 10, 0, 7); c.fill()
        plate(c, f'{n} / 100 commands today', 540, 560, 50, '#3f2d20')
    if M['people'] <= t < M['cmds'] + 0.5:
        n = min(20, int((t - M['people'] - 0.1) / 0.07) + 1)
        plate(c, f'{n} / 20 people', 540, 560, 50, '#3f2d20')
    if M['pro'] + 0.4 <= t < M['cta']:
        plate(c, 'next day: free Pro', 540, 560, 56, '#ffffff', '#16a34a')
    # hook
    if t < M['people']:
        plate(c, 'my bot earned', 540, 380, 72); plate(c, 'its own upgrade', 540, 490, 72, '#ffffff', '#0369a1')
    if t >= M['cta']:
        k = back(prog(t, M['cta'], 0.5)); c.save(); c.translate(540, 500); c.scale(k, k)
        plate(c, 'kyrohosting.xyz', 0, 0, 80, '#ffffff', '#0369a1'); plate(c, 'free plan · $5 credit on sign-up', 0, 110, 38)
        c.restore()
    c.set_source_surface(tex, 0, 0); c.paint()
    if t < M['cta']:
        captions(c, tl, t, y=1520, size=66, color='#ffffff', hi='#fde047', stroke='#3f2d20', per=3)

AUDIO = mixdown(tl, DUR, music('marimba', DUR, bpm=112), 0.5)
if __name__ == '__main__':
    import sys
    render(draw, DUR, sys.argv[1], AUDIO)
    print(round(DUR, 2))
