"""Notebook doodle, video 2 (2026-12-21-just-code-it): objection hook built on the week's best Instagram post
("Just use Vercel, it's free." So is Kyro). Quote on screen in frame 1, two-column compare, payoff flips the quote:
"it IS easy". Topic: blocks or code. Facts: kyro_free, kyro_no_code, kyro_modules, kyro_blocks_code, kyro_commands,
kyro_signup_credit."""
import math
import numpy as np
from core import *

HAND = 'Caveat'
INK, BLUE, RED, GREEN, GREY = '#1f2937', '#1d4ed8', '#dc2626', '#15803d', '#6b7280'
V = 'am_michael'
tl = Timeline()
# ElevenLabs take, cut into one clip per line (assets/vo_2026-12-21-just-code-it_<n>.mp3 + .words.json)
_VO = iter(range(99))
def vo(_text, _voice=None, _speed=None, gap=0.12):
    i = next(_VO); base = os.path.join(HERE, 'assets', f'vo_2026-12-21-just-code-it_{i}')
    return tl.say_file(base + '.mp3', base + '.words.json', gap=gap)
tl.wait(0.1)
vo("\"Just code your own Discord bot,\" they said. \"It's easy.\"", V, 1.12, gap=0.2); tl.mark('two'); tl.sfx('scribble')
vo("Okay. Two ways to make the same bot.", V, 1.1, gap=0.15); tl.mark('one')
vo("Way one: learn to code, build the ticket system, fix the error. Fix the next error.", V, 1.14, gap=0.2); tl.mark('way2')
vo("Way two: Kyro. Free, no code. Tickets is already a module. Flip it on.", V, 1.12, gap=0.2); tl.mark('blocks')
vo("Want something custom? Snap blocks together, or write code. Switch any time.", V, 1.12, gap=0.15); tl.mark('cmds')
vo("Plus four hundred fifty commands, ready to go.", V, 1.1, gap=0.35); tl.mark('easy'); tl.sfx('scribble')
vo("So yeah. It is easy.", V, 1.0, gap=0.35); tl.mark('cta'); tl.sfx('logo', at=tl.t + 0.3)
vo("Start free, with five dollars of credit. Kyro hosting dot X Y Z.", V, 1.1, gap=0.2)
DUR = tl.t + 1.6; M = tl.marks
for k in ('one', 'way2', 'blocks', 'cmds'): tl.sfx('scribble', at=M[k] + 0.1, gain=0.6)

paper = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
pc = cairo.Context(paper)
pc.set_source_rgb(*hexrgb('#fbf8ef')); pc.paint()
rng = np.random.default_rng(7)
for _ in range(9000):
    pc.set_source_rgba(0.4, 0.35, 0.2, rng.random() * 0.05); pc.rectangle(rng.random() * W, rng.random() * H, 2, 2); pc.fill()
pc.set_source_rgba(*hexrgb('#93c5fd'), 0.7); pc.set_line_width(2)
for y in range(260, H, 72): pc.move_to(0, y); pc.line_to(W, y); pc.stroke()
pc.set_source_rgba(*hexrgb('#f87171'), 0.8); pc.move_to(130, 0); pc.line_to(130, H); pc.stroke()
for y in (380, 860, 1340): pc.set_source_rgb(*hexrgb('#e7e2d3')); pc.arc(62, y, 26, 0, 7); pc.fill()

def write(c, s, x, y, size, col, t0, speed=18, align='left', rot=0.0):
    """write-on: reveal characters left to right"""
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

def tick(c, x, y, col, t0):
    k = prog(t_now, t0, 0.25)
    if k <= 0: return
    c.set_source_rgb(*hexrgb(col)); c.set_line_width(9); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(x, y); c.line_to(x + 18 * min(1, k * 2), y + 18 * min(1, k * 2))
    if k > 0.5: c.line_to(x + 18 + 40 * (k - 0.5) * 2, y + 18 - 50 * (k - 0.5) * 2)
    c.stroke()

def face(c, x, y, t0, mood, s=1.0):
    k = back(prog(t_now, t0, 0.4)) * s
    if k <= 0: return
    c.save(); c.translate(x, y); c.scale(k, k)
    c.set_source_rgb(*hexrgb(INK)); c.set_line_width(6); c.arc(0, 0, 90, 0, 7); c.stroke()
    if mood == 'sweat':  # stressed coder: spiral eyes and a sweat drop
        for ex in (-32, 32):
            c.new_path()
            for i in range(40):
                a = i / 40 * 4 * math.pi; r = 2 + i * 0.4
                c.line_to(ex + math.cos(a) * r, -20 + math.sin(a) * r)
            c.stroke()
        c.new_path(); c.move_to(-30, 44); c.curve_to(-10, 30, 10, 58, 30, 44); c.stroke()
        c.set_source_rgb(*hexrgb('#60a5fa')); c.move_to(80, -70); c.curve_to(100, -40, 96, -20, 80, -20); c.curve_to(64, -20, 60, -40, 80, -70); c.fill()
    elif mood == 'sus':
        c.arc(-32, -20, 8, 0, 7); c.fill(); c.arc(32, -20, 8, 0, 7); c.fill()
        c.move_to(-50, -48); c.line_to(-14, -40); c.stroke(); c.move_to(14, -52); c.line_to(52, -34); c.stroke()
        c.move_to(-30, 40); c.line_to(32, 34); c.stroke()
    else:
        c.arc(-32, -20, 8, 0, 7); c.fill(); c.arc(32, -20, 8, 0, 7); c.fill()
        c.arc(0, 20, 40, 0.2, math.pi - 0.2); c.stroke()
    c.restore()

def toggle(c, x, y, on_t):
    k = ease_out(prog(t_now, on_t, 0.25))
    col = hexrgb('#9ca3af') if k < 0.5 else hexrgb(GREEN)
    c.set_source_rgb(*col); rrect(c, x, y, 150, 76, 38); c.fill()
    c.set_source_rgb(1, 1, 1); c.arc(x + 38 + 74 * k, y + 38, 28, 0, 7); c.fill()

def block(c, x, y, w, label, col, t0):
    k = back(prog(t_now, t0, 0.35))
    if k <= 0: return
    c.save(); c.translate(x, y - (1 - k) * 120)
    c.set_source_rgb(*hexrgb(col)); rrect(c, 0, 0, w, 84, 14); c.fill()
    c.rectangle(40, -12, 50, 14); c.fill()  # the puzzle notch
    text(c, label, w / 2, 58, 52, '#ffffff', 'Inter')
    c.restore()

t_now = 0.0
def draw(c, t):
    global t_now; t_now = t
    c.set_source_surface(paper, 0, 0); c.paint()
    if t < M['two']:
        # hook: the quote, already half-written in frame 1 (motion from the first frame)
        write(c, '"just code your own', W / 2 + 20, 470, 110, INK, -0.6, 26, 'center', -0.03)
        write(c, 'Discord bot.."', W / 2 + 20, 600, 110, INK, 0.2, 26, 'center', -0.03)
        write(c, "it's easy", W / 2, 840, 190, RED, 1.6, 14, 'center', -0.05)
        face(c, W / 2, 1110, 0.4, 'sus')
    elif t < M['blocks']:
        # two columns: code it yourself vs Kyro (free, no-code bot maker named on screen by ~3.5 s)
        write(c, '2 ways, same bot', W / 2, 360, 104, BLUE, M['two'] - 0.1, 26, 'center')
        c.set_source_rgb(*hexrgb(INK)); c.set_line_width(5)
        kk = prog(t, M['two'] + 0.2, 0.4); c.move_to(W / 2, 430); c.line_to(W / 2, 430 + 1050 * kk); c.stroke()
        write(c, 'code it yourself', 160, 520, 66, INK, M['two'] + 0.3, 30)
        write(c, 'Kyro', 600, 520, 84, GREEN, M['two'] + 0.3, 24)
        write(c, 'free, no-code', 600, 590, 58, GREEN, M['two'] + 0.5, 45)
        write(c, 'Discord bot maker', 600, 650, 58, GREEN, M['two'] + 0.8, 45)
        steps = [('learn to code', 0.95), ('build tickets', 1.8), ('fix the error', 3.05), ('fix the NEXT', 5.1), ('error...', 5.5)]
        for i, (s, d) in enumerate(steps):
            write(c, s, 160, 790 + i * 110, 70, INK, M['one'] + d, 26)
        if t > M['one'] + 5.9: face(c, 330, 1400, M['one'] + 5.9, 'sweat', 0.9)
        if t > M['way2']:
            write(c, 'tickets', 600, 820, 80, INK, M['way2'] + 3.25, 24)
            toggle(c, 780, 860, M['way2'] + 4.75)
            tick(c, 640, 1010, GREEN, M['way2'] + 5.0)
            write(c, 'done.', 720, 1040, 90, GREEN, M['way2'] + 5.1, 20)
    elif t < M['easy']:
        write(c, 'want custom stuff?', 170, 380, 100, BLUE, M['blocks'] - 0.1, 26)
        block(c, 170, 520, 380, 'when /hello', '#f59e0b', M['blocks'] + 1.3)
        block(c, 170, 620, 380, 'reply "hi!"', '#8b5cf6', M['blocks'] + 1.6)
        write(c, 'blocks', 250, 820, 90, INK, M['blocks'] + 1.4, 24)
        # code side
        c.set_source_rgb(*hexrgb('#111827')); rrect(c, 610, 500, 330, 220, 18); c.fill()
        font(c, 38, 'DejaVu Sans Mono')
        for i, ln in enumerate(['on /hello:', '  reply "hi!"']):
            k = prog(t, M['blocks'] + 2.45 + i * 0.3, 0.3)
            if k > 0: text(c, ln[:int(len(ln) * k)], 640, 580 + i * 70, 38, '#86efac', 'DejaVu Sans Mono', align='left')
        write(c, 'or code', 650, 820, 90, INK, M['blocks'] + 2.5, 24)
        # swap arrows
        if t > M['blocks'] + 3.4:
            c.set_source_rgb(*hexrgb(RED)); c.set_line_width(6)
            c.arc(590, 620, 60, math.pi * 1.1, math.pi * 1.9); c.stroke()
            write(c, 'switch any time', W / 2, 980, 80, RED, M['blocks'] + 3.45, 26, 'center')
        if t > M['cmds']:
            write(c, '+ 450+ commands', W / 2, 1240, 130, GREEN, M['cmds'] - 0.05, 18, 'center', -0.02)
            scrawl_ellipse(c, W / 2, 1200, 440, 110, RED, M['cmds'] + 1.2, 0.5)
    elif t < M['cta']:
        write(c, '"just code your own', W / 2 + 20, 470, 100, GREY, M['easy'] - 1, 999, 'center', -0.03)
        write(c, 'Discord bot.."', W / 2 + 20, 590, 100, GREY, M['easy'] - 1, 999, 'center', -0.03)
        write(c, "it's easy", W / 2, 820, 190, RED, M['easy'] - 1, 999, 'center', -0.05)
        font(c, 190, HAND); ew = tw(c, "it's easy")
        strike(c, W / 2 - ew / 2, 770, ew, INK, M['easy'] + 0.9)
        write(c, 'it IS easy.', W / 2, 1060, 180, GREEN, M['easy'] + 1.6, 14, 'center', 0.03)
        write(c, '(just not like that)', W / 2, 1200, 74, INK, M['easy'] + 2.4, 26, 'center')
        face(c, W / 2, 1410, M['easy'] + 1.7, 'happy', 0.8)
    else:
        write(c, 'start free', W / 2, 520, 150, INK, M['cta'] - 0.05, 16, 'center', -0.03)
        write(c, 'no code · + $5 credit', W / 2, 680, 84, GREEN, M['cta'] + 0.8, 26, 'center')
        write(c, 'kyrohosting.xyz', W / 2, 920, 140, BLUE, M['cta'] + 1.8, 18, 'center', 0.02)
        scrawl_ellipse(c, W / 2, 885, 480, 125, RED, M['cta'] + 2.8, 0.6)
        write(c, 'link in bio', W / 2, 1180, 90, INK, M['cta'] + 3.3, 20, 'center')
    captions(c, tl, t, y=1560, size=72, family=HAND, color=INK, hi=RED, stroke='#fbf8ef', per=4, pop=False)

AUDIO = mixdown(tl, DUR, music('lofi', DUR, bpm=88), 0.55)
if __name__ == '__main__':
    import sys
    if len(sys.argv) > 2 and sys.argv[1] == 'stills':
        stills(draw, [float(x) for x in sys.argv[3].split(',')], sys.argv[2]); print(round(DUR, 2), {k: round(v, 2) for k, v in M.items()})
    else:
        render(draw, DUR, sys.argv[1], AUDIO)
        print(round(DUR, 2))
