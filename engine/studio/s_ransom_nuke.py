"""Style 9b: paper ransom stop-motion, take 2. Hook: creepy misdirect ('we hacked your admin') that flips into the
server's own bot cleaning up. Topic: anti-nuke (hacked admin contained, deleted channels put back; fact kyro_raid_shield)."""
import math, random
import numpy as np
from core import *

tl = Timeline()
tl.wait(0.15)
tl.say("We hacked your admin's account.", 'am_onyx', 0.98, gap=0.2); tl.mark('bye'); tl.sfx('tear', at=tl.t + 0.4)
tl.say("Say bye to your channels.", 'am_onyx', 1.0, gap=0.15); tl.mark('flip'); tl.sfx('glitch'); tl.sfx('pop', at=tl.t + 0.15)
tl.say("Nice try. This server has its own bot.", 'af_heart', 1.1, gap=0.2); tl.mark('contain'); tl.sfx('shield', at=tl.t + 0.1)
tl.say("Anti-nuke contains the hacked account,", 'af_heart', 1.1, gap=0.1); tl.mark('restore'); tl.sfx('powerup', at=tl.t + 0.1)
tl.say("and undoes what it did. Channels back.", 'af_heart', 1.1, gap=0.25); tl.mark('prod')
tl.say("Your own bot, with your name. Free to start, no code.", 'af_heart', 1.1, gap=0.2); tl.mark('cta'); tl.sfx('logo', at=tl.t + 0.2)
tl.say("Make yours at Kyro hosting dot X Y Z.", 'af_heart', 1.05, gap=0.2)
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

LINES1 = ['WE HACKED', 'YOUR', 'ADMIN.']
LINES2 = ['SAY BYE', 'TO YOUR', 'CHANNELS.']
L1 = letters(LINES1, 430, 116, -0.35, 0.025)
L2 = letters(LINES2, 430, 116, M['bye'] + 0.05, 0.05)
CHANS = ['# general', '# memes', '# rules', '# events']
CONF = [(rnd.uniform(0, W), rnd.uniform(-H, 0), rnd.choice(['#60a5fa', '#facc15', '#34d399', '#a78bfa']), rnd.uniform(0, 6), rnd.uniform(250, 500)) for _ in range(50)]

def tape(c, x, y, rot):
    c.save(); c.translate(x, y); c.rotate(rot); c.set_source_rgba(1, 0.97, 0.8, 0.7); c.rectangle(-70, -22, 140, 44); c.fill(); c.restore()

def stamp(c, s, x, y, k, col, rot=-0.12, size=96):
    if k <= 0: return
    c.save(); c.translate(x, y); z = lerp(2, 1, ease_out(k)); c.scale(z, z); c.rotate(rot)
    font(c, size, 'Anton', False); w = tw(c, s) + 50
    c.set_source_rgba(*hexrgb(col), min(1, k * 1.5)); c.set_line_width(10); rrect(c, -w / 2, -size * .8, w, size * 1.15, 14); c.stroke()
    text(c, s, 0, size * .2, size, col, 'Anton', False, alpha=min(1, k * 1.5)); c.restore()

def chan_slip(c, i, x, y, rot, col='#ffffff', ok=False):
    paper_piece(c, x, y, 500, 96, col, rot, 20 + i)
    c.save(); c.translate(x, y); c.rotate(rot); text(c, CHANS[i], -210, 18, 54, '#111111', 'DejaVu Sans Mono', False, align='left')
    if ok: text(c, '\u2713', 200, 20, 60, '#16a34a')
    c.restore()

def avatar(c, x, y, s, tq, caged):
    c.save(); c.translate(x, y); c.scale(s, s)
    paper_piece(c, 0, 0, 300, 300, '#fecaca', 0.04, 31)
    c.set_source_rgb(*hexrgb('#111111')); c.arc(0, -30, 70, 0, 7); c.fill(); rrect(c, -100, 50, 200, 110, 50); c.fill()
    c.set_source_rgb(*hexrgb('#ef4444')); c.rectangle(-60, -50, 120, 26); c.fill()  # bandit mask
    text(c, 'Admin (hacked)', 0, 200, 40, '#111111')
    if caged:
        c.set_source_rgb(*hexrgb('#1e293b')); c.set_line_width(14)
        for i in range(6): c.move_to(-150 + i * 60, -160); c.line_to(-150 + i * 60, 160); c.stroke()
        c.move_to(-170, -160); c.line_to(170, -160); c.move_to(-170, 160); c.line_to(170, 160); c.stroke()
    c.restore()

def draw(c, t):
    tq = math.floor(t * 12) / 12
    if t < M['flip']:
        c.set_source_rgb(*hexrgb('#2b1d14')); c.paint()
        rng = np.random.default_rng(int(tq * 12) % 3)
        for _ in range(500):
            c.set_source_rgba(0.6, 0.45, 0.3, 0.12); c.arc(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(1, 3), 0, 7); c.fill()
        c.set_source_rgba(0.75, 0.1, 0.1, 0.8); c.set_line_width(5); c.move_to(80, 300); c.curve_to(400, 500, 700, 200, 1000, 420); c.stroke()
        vign = cairo.RadialGradient(W / 2, H / 2, 300, W / 2, H / 2, 1100); vign.add_color_stop_rgba(0, 0, 0, 0, 0); vign.add_color_stop_rgba(1, 0, 0, 0, 0.75); c.set_source(vign); c.paint()
        for L in (L1 if t < M['bye'] else L2): ransom_letter(c, L, tq)
        if t >= M['bye']:   # channel slips torn away one by one
            for i in range(4):
                td = M['bye'] + 0.35 + i * 0.3; q = max(0, tq - td)
                y = 980 + i * 120 + q * q * 2400; rot = (-.03 + .02 * i) + q * (2 if i % 2 else -2)
                if y < H + 100: chan_slip(c, i, W / 2 + q * 300 * (1 if i % 2 else -1), y, rot)
        else:
            for i in range(4): chan_slip(c, i, W / 2, 980 + i * 120, -.03 + .02 * i)
    else:
        c.set_source_rgb(*hexrgb('#eff6ff')); c.paint()
        for x, y, col, rot, sp in CONF:
            yy = (y + (tq - M['flip']) * sp) % (H + 200) - 100
            c.save(); c.translate(x + math.sin(tq * 2 + rot) * 20, yy); c.rotate(rot + tq * 2); c.set_source_rgb(*hexrgb(col)); c.rectangle(-12, -7, 24, 14); c.fill(); c.restore()
        # brand strip: what Kyro is, on screen from the flip (by 5 s)
        k0 = back(prog(tq, M['flip'], 0.25)); c.save(); c.translate(W / 2, 330); c.scale(k0, k0); c.rotate(-0.02)
        paper_piece(c, 0, 0, 900, 150, '#111111', 0, 40); text(c, 'KYRO', 0, -8, 56, '#facc15', 'Anton', False); text(c, 'free, no-code Discord bot maker', 0, 46, 44, '#ffffff'); c.restore()
        if t < M['prod']:
            # the server's own bot (named for the server, never Kyro)
            kb = back(prog(tq, M['flip'] + 0.2, 0.3)); c.save(); c.translate(W / 2, 600); c.scale(kb, kb)
            paper_piece(c, 0, 0, 620, 140, '#ffffff', 0.02, 41); c.set_source_rgb(*hexrgb('#3b82f6')); c.arc(-230, 0, 46, 0, 7); c.fill(); text(c, 'P', -230, 18, 50, '#ffffff')
            text(c, 'PIXEL', -160, -4, 54, '#111111', align='left'); text(c, 'your server\'s own bot', -160, 44, 34, '#475569', bold=False, align='left'); tape(c, -290, -70, -0.3); c.restore()
            if t < M['restore']:
                avatar(c, W / 2, 1000, 1.1, tq, t >= M['contain'] + 0.1)
                stamp(c, 'CONTAINED', W / 2, 1060, prog(tq, M['contain'] + 0.3, 0.2), '#dc2626')
            else:
                for i in range(4):
                    kk = back(prog(tq, M['restore'] + 0.15 + i * 0.25, 0.3))
                    if kk > 0: c.save(); c.translate(W / 2, 830 + i * 130); c.scale(kk, kk); chan_slip(c, i, 0, 0, -.02 + .015 * i, '#ffffff', True); c.restore()
                stamp(c, 'RESTORED', W / 2 + 160, 1380, prog(tq, M['restore'] + 1.3, 0.2), '#16a34a', 0.1, 80)
        elif t < M['cta']:
            items = [('your own bot', '#bfdbfe'), ('your name on it', '#fde68a'), ('free to start', '#bbf7d0'), ('no code', '#fbcfe8')]
            for i, (s, col) in enumerate(items):
                kk = back(prog(tq, M['prod'] + i * 0.45, 0.3))
                if kk > 0: c.save(); c.translate(W / 2 + (-40 if i % 2 else 40), 620 + i * 170); c.scale(kk, kk); c.rotate(-.04 if i % 2 else .03); paper_piece(c, 0, 0, 660, 130, col, 0, 50 + i); text(c, s, 0, 22, 70, '#111111', 'Anton', False); c.restore()
        else:
            k = back(prog(tq, M['cta'], 0.35)); c.save(); c.translate(W / 2, 950); c.scale(k, k); c.rotate(-0.02)
            paper_piece(c, 0, 0, 880, 300, '#111111', 0, 9)
            text(c, 'kyrohosting.xyz', 0, -10, 96, '#facc15'); text(c, 'free plan \u00b7 $5 credit on sign-up', 0, 80, 42, '#ffffff', bold=False); c.restore()
    if t < M['cta']:
        dark = t < M['flip']
        captions(c, tl, t, y=1560, size=62, family='Inter', color='#ffffff' if dark else '#111111', hi='#ef4444' if dark else '#2563eb', stroke='#000000' if dark else '#ffffff', per=3)

def bed():
    a = music('tension', M['flip'] + 0.5, bpm=80); b = music('pluck', DUR - M['flip'] + 1, bpm=118)
    out = np.zeros(int((DUR + 1) * SR)); place(out, a[:int(M['flip'] * SR)], 0); place(out, b, M['flip'] + 0.15)
    return out.astype(np.float32)
AUDIO = mixdown(tl, DUR, bed(), 0.55)
if __name__ == '__main__':
    import sys
    if sys.argv[1] == 'stills': stills(draw, [0.1, M['bye'] + 1.2, M['flip'] + 0.6, M['contain'] + 0.8, M['restore'] + 1.8, M['prod'] + 2.2, M['cta'] + 1], sys.argv[2], scale=.3)
    else: render(draw, DUR, sys.argv[1], AUDIO)
    print(round(DUR, 2), 'flip', round(M['flip'], 2))
