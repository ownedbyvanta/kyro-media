"""Style 9: paper cut-out stop-motion (12 fps boil), ransom-note letters. Hook: creepy misdirect
('we know when your birthday is') that flips into something wholesome. Topic: the birthdays module."""
import math, random
import numpy as np
from core import *

tl = Timeline()
tl.wait(0.2)
tl.say("We know when your birthday is.", 'am_onyx', 0.92, gap=0.3); tl.mark('tell')
tl.say("And we're going to tell everyone.", 'am_onyx', 0.95, gap=0.2); tl.mark('flip'); tl.sfx('glitch'); tl.sfx('pop', at=tl.t + 0.2)
tl.wait(0.25)
tl.say("Relax. It's the birthday module.", 'af_heart', 1.06, gap=0.2); tl.mark('once')
tl.say("Members set their birthday once.", 'af_heart', 1.08, gap=0.15); tl.mark('day')
tl.say("On the day, your bot announces it, and can hand out a birthday role.", 'af_heart', 1.1, gap=0.2); tl.mark('private')
tl.say("Rather keep it quiet? Make it private.", 'af_heart', 1.06, gap=0.25); tl.mark('cta'); tl.sfx('logo', at=tl.t + 0.2)
tl.say("Add it to your own bot, free. Kyro hosting dot X Y Z.", 'af_heart', 1.05, gap=0.2)
DUR = tl.t + 1.5; M = tl.marks

FONTS = ['Anton', 'Bungee', 'Caveat', 'Inter', 'DejaVu Serif', 'Press Start 2P']
PAPERS = ['#fefce8', '#ffffff', '#fde68a', '#fecaca', '#111111', '#bfdbfe', '#e9d5ff']
LINES1 = ['WE KNOW', 'WHEN', 'YOUR', 'BIRTHDAY', 'IS.']
LINES2 = ['AND', 'WE WILL', 'TELL', 'EVERYONE.']
rnd = random.Random(4)
def letters(lines, y0, size, t0, step):
    out = []; n = 0
    for li, line in enumerate(lines):
        x = 0; row = []
        for ch in line:
            if ch == ' ': x += size * 0.45; continue
            f = rnd.choice(FONTS); p = rnd.choice(PAPERS); s = size * rnd.uniform(0.8, 1.15)
            row.append({'ch': ch, 'x': x, 'f': f, 'p': p, 's': s, 'rot': rnd.uniform(-0.18, 0.18), 't': t0 + n * step, 'seed': rnd.random() * 9}); x += s * 0.95; n += 1
        for r in row: r['x'] += (W - x) / 2; r['y'] = y0 + li * size * 1.35
        out += row
    return out
L1 = letters(LINES1, 470, 112, 0.25, 0.06)
L2 = letters(LINES2, 560, 112, M['tell'] + 0.1, 0.06)

def paper_piece(c, x, y, w, h, col, rot, seed):
    c.save(); c.translate(x, y); c.rotate(rot)
    j = lambda i: 0.035 * math.sin(seed * 3 + i * 2.3)
    hw, hh = w / 2, h / 2  # rough scissor-cut rectangle: jittered corners and edge midpoints
    pts = [(-hw * (1 + j(0)), -hh * (1 + j(1))), (0, -hh * (1 + j(2))), (hw * (1 + j(3)), -hh * (1 + j(4))), (hw * (1 + j(5)), 0),
           (hw * (1 + j(6)), hh * (1 + j(7))), (0, hh * (1 + j(8))), (-hw * (1 + j(9)), hh * (1 + j(10))), (-hw * (1 + j(11)), 0)]
    c.set_source_rgba(0, 0, 0, 0.35); c.move_to(pts[0][0] + 6, pts[0][1] + 8); [c.line_to(px + 6, py + 8) for px, py in pts[1:]]; c.close_path(); c.fill()
    c.set_source_rgb(*hexrgb(col)); c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.close_path(); c.fill()
    c.restore()

def ransom_letter(c, L, tq):
    k = back(prog(tq, L['t'], 0.15))
    if k <= 0: return
    boil = math.sin(tq * 12 * 1.7 + L['seed'] * 5) * 0.025
    s = L['s']; cx, cy = L['x'] + s * 0.4, L['y'] - s * 0.35
    c.save(); c.translate(cx, cy); c.scale(k, k); c.rotate(L['rot'] + boil); c.translate(-cx, -cy)
    paper_piece(c, cx, cy, s * 0.95, s * 1.15, L['p'], 0, L['seed'])
    ink = '#ffffff' if L['p'] == '#111111' else rnd.choice(['#111111']) if False else ('#ffffff' if L['p'] == '#111111' else '#111111')
    fs = s * (0.55 if L['f'] == 'Press Start 2P' else 0.9)
    font(c, fs, L['f'], L['f'] == 'Inter')
    w = tw(c, L['ch'])
    text(c, L['ch'], cx, cy + fs * 0.35, fs, ink, L['f'], L['f'] == 'Inter')
    c.restore()

def tape(c, x, y, rot):
    c.save(); c.translate(x, y); c.rotate(rot); c.set_source_rgba(1, 0.97, 0.8, 0.7); c.rectangle(-70, -22, 140, 44); c.fill(); c.restore()

CONF = [(rnd.uniform(0, W), rnd.uniform(-H, 0), rnd.choice(['#f472b6', '#facc15', '#38bdf8', '#4ade80', '#a78bfa']), rnd.uniform(0, 6), rnd.uniform(250, 500)) for _ in range(60)]

def cake(c, x, y, k):
    c.save(); c.translate(x, y); c.scale(k, k)
    paper_piece(c, 0, 60, 380, 120, '#f9a8d4', 0.02, 1); paper_piece(c, 0, -40, 300, 110, '#fef08a', -0.02, 2); paper_piece(c, 0, -130, 220, 90, '#bfdbfe', 0.03, 3)
    for i in range(3):
        cx = -60 + i * 60; c.set_source_rgb(*hexrgb('#ffffff')); c.rectangle(cx - 8, -250, 16, 70); c.fill()
        fl = 1 + 0.15 * math.sin(c_t * 20 + i); c.set_source_rgb(*hexrgb('#f97316')); c.save(); c.translate(cx, -268); c.scale(1, fl); c.arc(0, 0, 14, 0, 7); c.fill(); c.restore()
    c.restore()
c_t = 0.0

def embed(c, k, private):
    c.save(); c.translate(W / 2, 1000); c.rotate(-0.025); c.scale(k * 1.08, k * 1.08)
    paper_piece(c, 0, 0, 860, 330, '#ffffff', 0, 7)
    c.set_source_rgb(*hexrgb('#ec4899')); c.rectangle(-400, -140, 14, 280); c.fill()
    c.set_source_rgb(*hexrgb('#f97316')); c.arc(-320, -80, 42, 0, 7); c.fill(); text(c, 'C', -320, -64, 46, '#ffffff')
    text(c, 'CRUMBS', -260, -70, 44, '#111111', align='left')
    text(c, 'Happy birthday, Sam!', -360, 30, 56, '#111111', 'Caveat', False, align='left')
    if not private: text(c, '+ role: Birthday Star', -360, 100, 40, '#be185d', align='left')
    else: text(c, '(private: no announcement)', -360, 100, 40, '#64748b', bold=False, align='left')
    tape(c, -380, -160, -0.3); tape(c, 380, -160, 0.3)
    c.restore()

def draw(c, t):
    global c_t; c_t = t
    tq = math.floor(t * 12) / 12            # stop-motion on twelves
    if t < M['flip']:
        c.set_source_rgb(*hexrgb('#2b1d14')); c.paint()                      # cork board
        rng = np.random.default_rng(int(tq * 12) % 3)
        for _ in range(500):
            c.set_source_rgba(0.6, 0.45, 0.3, 0.12); c.arc(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(1, 3), 0, 7); c.fill()
        c.set_source_rgba(0.75, 0.1, 0.1, 0.8); c.set_line_width(5)          # red string
        c.move_to(80, 300); c.curve_to(400, 500, 700, 200, 1000, 420); c.stroke()
        vign = cairo.RadialGradient(W / 2, H / 2, 300, W / 2, H / 2, 1100); vign.add_color_stop_rgba(0, 0, 0, 0, 0); vign.add_color_stop_rgba(1, 0, 0, 0, 0.75); c.set_source(vign); c.paint()
        if t < M['tell']:
            for L in L1: ransom_letter(c, L, tq)
        else:
            for L in L2: ransom_letter(c, L, tq)
    else:
        c.set_source_rgb(*hexrgb('#fdf2f8')); c.paint()
        for x, y, col, rot, sp in CONF:
            yy = (y + (tq - M['flip']) * sp) % (H + 200) - 100
            c.save(); c.translate(x + math.sin(tq * 2 + rot) * 20, yy); c.rotate(rot + tq * 2); c.set_source_rgb(*hexrgb(col)); c.rectangle(-12, -7, 24, 14); c.fill(); c.restore()
        if t < M['day']:
            k = back(prog(tq, M['flip'] + 0.1, 0.3)); cake(c, W / 2, 1050, k)
            paper_piece(c, W / 2, 470, 760, 150, '#fde68a', -0.03, 4); text(c, "it's the birthday module", W / 2, 495, 58, '#111111')
            if t >= M['once']:
                kk = back(prog(tq, M['once'], 0.3)); c.save(); c.translate(W / 2, 650); c.scale(kk, kk)
                paper_piece(c, 0, 0, 620, 110, '#bfdbfe', 0.02, 6); text(c, '/birthday set  Mar 14', 0, 18, 46, '#111111', 'DejaVu Sans Mono', False); c.restore()
        else:
            priv = t >= M['private']
            if t < M['cta']: cake(c, W / 2, 1430, 0.6)
            embed(c, back(prog(tq, M['day'], 0.35)), priv)
            paper_piece(c, W / 2, 520, 760, 150, '#fde68a', 0.03, 8)
            text(c, 'make it private' if priv else 'on the day:', W / 2, 545, 62, '#111111')
            if t >= M['cta']:
                k = back(prog(tq, M['cta'], 0.35)); c.save(); c.translate(W / 2, 1380); c.scale(k, k); c.rotate(-0.02)
                paper_piece(c, 0, 0, 820, 200, '#111111', 0, 9)
                text(c, 'kyrohosting.xyz', 0, 0, 84, '#facc15'); text(c, 'free plan · $5 credit on sign-up', 0, 60, 36, '#ffffff', bold=False); c.restore()
    if t < M['cta']:
        dark = t < M['flip']
        captions(c, tl, t, y=1560, size=62, family='Inter', color='#ffffff' if dark else '#111111', hi='#ef4444' if dark else '#db2777', stroke='#000000' if dark else '#ffffff', per=3)

def bed():
    a = music('tension', M['flip'] + 0.5, bpm=80); b = music('musicbox', DUR - M['flip'] + 1, bpm=100)
    out = np.zeros(int((DUR + 1) * SR)); place(out, a[:int(M['flip'] * SR)], 0); place(out, b, M['flip'] + 0.15)
    return out.astype(np.float32)
AUDIO = mixdown(tl, DUR, bed(), 0.55)
if __name__ == '__main__':
    import sys
    render(draw, DUR, sys.argv[1], AUDIO)
    print(round(DUR, 2))
