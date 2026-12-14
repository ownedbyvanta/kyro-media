"""Style 5: hand-drawn notebook doodles that write themselves on. Hook: objection ('free? what's the catch').
Flow: honest maths, then the real catch said out loud (builds trust), then the offer. Topic: pricing, sleep, Pro."""
import math
import numpy as np
from core import *

HAND = 'Caveat'
INK, BLUE, RED, GREEN = '#1f2937', '#1d4ed8', '#dc2626', '#15803d'
V = 'am_michael'
tl = Timeline()
tl.wait(0.1)
tl.say("Free Discord bot maker? Okay. What's the catch?", V, 1.1, gap=0.3); tl.mark('math'); tl.sfx('scribble')
tl.mark('dev')
tl.say("Hiring a developer: seventy to three eighty bucks.", V, 1.12, gap=0.15); tl.mark('app')
tl.say("A desktop bot app: nine ninety-nine.", V, 1.1, gap=0.15); tl.mark('kyro')
tl.say("This one: zero.", V, 1.0, gap=0.3); tl.mark('catch'); tl.sfx('scribble')
tl.say("The actual catch? Free bots nap after five days nobody uses them.", V, 1.12, gap=0.15); tl.mark('wake')
tl.say("One click wakes them up.", V, 1.1, gap=0.25); tl.mark('pro')
tl.say("Want it never sleeping? Pro is five ninety-nine a month.", V, 1.12, gap=0.25); tl.mark('that')
tl.say("That's it. That's the catch.", V, 1.0, gap=0.35); tl.mark('cta'); tl.sfx('logo', at=tl.t + 0.3)
tl.say("Start free, and you get five dollars of credit. Kyro hosting dot X Y Z.", V, 1.1, gap=0.2)
DUR = tl.t + 1.6; M = tl.marks
for k in ('dev', 'app', 'kyro', 'wake', 'pro'): tl.sfx('scribble', at=M[k] + 0.1, gain=0.6)

paper = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
pc = cairo.Context(paper)
pc.set_source_rgb(*hexrgb('#fbf8ef')); pc.paint()
rng = np.random.default_rng(2)
for _ in range(9000):
    pc.set_source_rgba(0.4, 0.35, 0.2, rng.random() * 0.05); pc.rectangle(rng.random() * W, rng.random() * H, 2, 2); pc.fill()
pc.set_source_rgba(*hexrgb('#93c5fd'), 0.7); pc.set_line_width(2)
for y in range(260, H, 72): pc.move_to(0, y); pc.line_to(W, y); pc.stroke()
pc.set_source_rgba(*hexrgb('#f87171'), 0.8); pc.move_to(130, 0); pc.line_to(130, H); pc.stroke()
for y in (380, 860, 1340): pc.set_source_rgb(*hexrgb('#e7e2d3')); pc.arc(62, y, 26, 0, 7); pc.fill()

def write(c, s, x, y, size, col, t0, speed=18, align='left', rot=0.0):
    """write-on: reveal characters left to right with a wobbly baseline"""
    if c is None: return 0
    font(c, size, HAND); w = tw(c, s)
    k = prog(t_now, t0, max(0.25, len(s) / speed))
    if k <= 0: return w
    x0 = x - w / 2 if align == 'center' else x
    c.save(); c.translate(x0, y); c.rotate(rot)
    c.rectangle(-20, -size * 1.2, (w + 40) * k, size * 1.8); c.clip()
    c.set_source_rgb(*hexrgb(col)); c.move_to(0, 0); c.show_text(s); c.new_path()
    c.restore()
    if k < 1:  # pen tip
        c.set_source_rgb(*hexrgb('#111827')); c.save(); c.translate(x0 + w * k, y - size * 0.3); c.rotate(-0.6)
        c.rectangle(0, -6, 90, 12); c.fill(); c.set_source_rgb(*hexrgb(col)); c.move_to(0, -6); c.line_to(-16, 0); c.line_to(0, 6); c.fill(); c.restore()
    return w

def scrawl_ellipse(c, cx, cy, rx, ry, col, t0, dur=0.5, lw=7):
    k = prog(t_now, t0, dur)
    if k <= 0: return
    c.set_source_rgb(*hexrgb(col)); c.set_line_width(lw); c.set_line_cap(cairo.LINE_CAP_ROUND)
    n = int(80 * k * 1.15)
    for i in range(n):
        a = -0.5 + i / 80 * 2.25 * math.pi; r = 1 + 0.04 * math.sin(i * 0.7)
        x, y = cx + math.cos(a) * rx * r, cy + math.sin(a) * ry * r
        c.line_to(x, y) if i else c.move_to(x, y)
    c.stroke()

def strike(c, x, y, w, col, t0):
    k = prog(t_now, t0, 0.3)
    if k <= 0: return
    c.set_source_rgb(*hexrgb(col)); c.set_line_width(6); c.move_to(x - 10, y + 4); c.line_to(x - 10 + (w + 20) * k, y - 10); c.stroke()

def face(c, x, y, t0, mood):
    k = back(prog(t_now, t0, 0.4))
    if k <= 0: return
    c.save(); c.translate(x, y); c.scale(k, k)
    c.set_source_rgb(*hexrgb(INK)); c.set_line_width(6); c.arc(0, 0, 90, 0, 7); c.stroke()
    c.arc(-32, -20, 8, 0, 7); c.fill(); c.arc(32, -20, 8, 0, 7); c.fill()
    if mood == 'sus':
        c.move_to(-50, -48); c.line_to(-14, -40); c.stroke(); c.move_to(14, -52); c.line_to(52, -34); c.stroke()
        c.move_to(-30, 40); c.line_to(32, 34); c.stroke()
    else:
        c.arc(0, 20, 40, 0.2, math.pi - 0.2); c.stroke()
        c.move_to(-150, 0); c.line_to(-110, -30); c.stroke(); c.move_to(150, 0); c.line_to(110, -30); c.stroke()  # shrug arms
    c.restore()

t_now = 0.0
def draw(c, t):
    global t_now; t_now = t
    c.set_source_surface(paper, 0, 0); c.paint()
    # page 1: the question (hook)
    if t < M['math']:
        write(c, 'FREE?', W / 2 + 10, 520, 220, RED, 0.0, 14, 'center', -0.04)
        write(c, "ok... what's the catch", W / 2, 700, 96, INK, 0.7, 22, 'center')
        face(c, W / 2, 980, 1.3, 'sus')
    elif t < M['catch']:
        write(c, 'the math', 170, 400, 120, BLUE, M['math'] - 0.1, 20)
        c.set_source_rgb(*hexrgb(BLUE)); c.set_line_width(5)
        k = prog(t, M['math'] + 0.3, 0.3); c.move_to(170, 400); c.line_to(170 + 380 * k, 396); c.stroke()
        rows = [('dev', 'hire a dev', '$70-$380', INK, 'Fiverr guide, 2026'), ('app', 'desktop bot app', '$9.99', INK, 'Steam price'), ('kyro', 'Kyro free plan', '$0', GREEN, '')]
        for i, (k_, a, b, col, src) in enumerate(rows):
            y = 640 + i * 250
            write(c, a, 170, y, 96, col, M[k_], 24)
            write(c, b, 980, y, 92, col, M[k_] + 0.6, 14, 'right' if False else 'left') if False else None
            font(c, 92, HAND); bw = tw(c, b)
            write(c, b, 960 - bw, y, 92, col, M[k_] + 0.6, 14)
            if src: write(c, src, 170, y + 60, 40, '#6b7280', M[k_] + 0.9, 40)
        if t > M['kyro'] + 0.8:
            scrawl_ellipse(c, 880, 1110, 130, 78, RED, M['kyro'] + 0.8)
            for i, (k_, a, b, _, _) in enumerate(rows[:2]):
                font(c, 92, HAND); bw = tw(c, b); strike(c, 960 - bw, 640 + i * 250 - 28, bw, RED, M['kyro'] + 1.2 + i * 0.25)
        write(c, '^ this one', 880, 1260, 80, RED, M['kyro'] + 1.1, 24, 'center') if t > M['kyro'] + 1.1 else None
    elif t < M['cta']:
        write(c, 'the actual catch:', 170, 380, 100, RED, M['catch'] - 0.1, 22)
        write(c, 'free bots nap after', 170, 580, 100, INK, M['catch'] + 0.9, 26)
        write(c, '5 days of no use', 170, 690, 100, INK, M['catch'] + 1.8, 26)
        # sleeping bot doodle
        if t > M['catch'] + 1.2:
            k = back(prog(t, M['catch'] + 1.2, 0.4)); c.save(); c.translate(780, 930); c.scale(k, k)
            c.set_source_rgb(*hexrgb(INK)); c.set_line_width(6); rrect(c, -110, -80, 220, 160, 40); c.stroke()
            awake = t > M['wake'] + 0.4
            if awake: c.arc(-40, -10, 14, 0, 7); c.fill(); c.arc(40, -10, 14, 0, 7); c.fill()
            else:
                c.move_to(-60, -10); c.line_to(-20, -10); c.stroke(); c.move_to(20, -10); c.line_to(60, -10); c.stroke()
                for i in range(3): text(c, 'z', 140 + i * 40, -60 - i * 50 + math.sin(t * 3 + i) * 8, 50 + i * 16, BLUE, HAND)
            c.move_to(0, -80); c.line_to(0, -120); c.stroke(); c.arc(0, -130, 12, 0, 7); c.stroke()
            c.restore()
        write(c, '1 click = awake again', 170, 1150, 96, GREEN, M['wake'] + 0.2, 28)
        write(c, 'never sleeps? Pro $5.99/mo', 170, 1300, 90, BLUE, M['pro'] + 0.7, 30)
        if t > M['that']:
            face(c, 800, 1440, M['that'], 'happy')
            write(c, "that's it.", 170, 1470, 110, RED, M['that'] + 0.1, 18)
    else:
        write(c, 'start free', W / 2, 520, 150, INK, M['cta'] - 0.05, 16, 'center', -0.03)
        write(c, '+ $5 credit on sign-up', W / 2, 680, 84, GREEN, M['cta'] + 0.8, 26, 'center')
        write(c, 'kyrohosting.xyz', W / 2, 920, 140, BLUE, M['cta'] + 1.8, 18, 'center', 0.02)
        scrawl_ellipse(c, W / 2, 885, 480, 125, RED, M['cta'] + 2.8, 0.6)
        write(c, 'link in bio', W / 2, 1180, 90, INK, M['cta'] + 3.3, 20, 'center')
    captions(c, tl, t, y=1560, size=72, family=HAND, color=INK, hi=RED, stroke='#fbf8ef', per=4, pop=False)

AUDIO = mixdown(tl, DUR, music('lofi', DUR, bpm=84), 0.55)
if __name__ == '__main__':
    import sys
    render(draw, DUR, sys.argv[1], AUDIO)
    print(round(DUR, 2))
