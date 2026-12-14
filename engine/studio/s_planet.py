"""Style 1: low-poly 3D. 'Your server is a planet.' Pattern-interrupt visual hook, story of loss and rewind.
Topic: anti-nuke with restore."""
import math, random
import numpy as np
from core import *

# ---------- tiny 3D engine
def icosphere(sub):
    t = (1 + 5 ** 0.5) / 2
    v = [(-1, t, 0), (1, t, 0), (-1, -t, 0), (1, -t, 0), (0, -1, t), (0, 1, t), (0, -1, -t), (0, 1, -t), (t, 0, -1), (t, 0, 1), (-t, 0, -1), (-t, 0, 1)]
    f = [(0, 11, 5), (0, 5, 1), (0, 1, 7), (0, 7, 10), (0, 10, 11), (1, 5, 9), (5, 11, 4), (11, 10, 2), (10, 7, 6), (7, 1, 8),
         (3, 9, 4), (3, 4, 2), (3, 2, 6), (3, 6, 8), (3, 8, 9), (4, 9, 5), (2, 4, 11), (6, 2, 10), (8, 6, 7), (9, 8, 1)]
    v = [np.array(p, float) / np.linalg.norm(p) for p in v]
    for _ in range(sub):
        cache, nf = {}, []
        def mid(a, b):
            k = tuple(sorted((a, b)))
            if k not in cache:
                m = v[a] + v[b]; v.append(m / np.linalg.norm(m)); cache[k] = len(v) - 1
            return cache[k]
        for a, b, c_ in f:
            ab, bc, ca = mid(a, b), mid(b, c_), mid(c_, a); nf += [(a, ab, ca), (b, bc, ab), (c_, ca, bc), (ab, bc, ca)]
        f = nf
    return np.array(v), f

def rot(ax, ay):
    ca, sa, cb, sb = math.cos(ax), math.sin(ax), math.cos(ay), math.sin(ay)
    rx = np.array([[1, 0, 0], [0, ca, -sa], [0, sa, ca]]); ry = np.array([[cb, 0, sb], [0, 1, 0], [-sb, 0, cb]])
    return rx @ ry

def axis_rot(axis, a):
    axis = axis / np.linalg.norm(axis); x, y, z = axis; c_, s = math.cos(a), math.sin(a); C = 1 - c_
    return np.array([[c_ + x * x * C, x * y * C - z * s, x * z * C + y * s], [y * x * C + z * s, c_ + y * y * C, y * z * C - x * s], [z * x * C - y * s, z * y * C + x * s, c_ + z * z * C]])

CX, CY, R, FOC = 540, 900, 370, 1600
LIGHT = np.array([-0.5, -0.6, 0.65]); LIGHT /= np.linalg.norm(LIGHT)
def proj(p, scale=1.0, cx=CX, cy=CY):
    z = FOC / (FOC - p[..., 2] * R * scale)
    return np.stack([cx + p[..., 0] * R * scale * z, cy + p[..., 1] * R * scale * z], -1)

rng = np.random.default_rng(4)
PV, PF = icosphere(3)
# low-poly terrain: noise on a sphere
def noise(p):
    return sum(math.sin(p[0] * f + o1) * math.sin(p[1] * f + o2) * math.sin(p[2] * f + o3) / f for f, o1, o2, o3 in ((2.1, 1, 2, 3), (4.3, 4, 1, 0.5), (8.7, 2, 6, 1)))
HGT = np.array([noise(p) for p in PV])
PV_D = PV * (1 + 0.07 * np.clip(HGT, -0.15, 1))[:, None]
PAL = [(-9, '#1d4ed8'), (0.02, '#22c55e'), (0.18, '#16a34a'), (0.35, '#a3a3a3'), (0.55, '#f5f5f5')]
FCOL = []
for f in PF:
    h = HGT[list(f)].mean(); col = PAL[0][1]
    for th, cc in PAL:
        if h >= th: col = cc
    FCOL.append(np.array(hexrgb(col)))

# channel towers on land
CHANNELS = ['#general', '#memes', '#rules', '#events', '#clips', '#art', '#welcome', '#music', '#gaming', '#help']
TOWERS = []
cands = [i for i in range(len(PV)) if 0.05 < HGT[i] < 0.3]
rng.shuffle(cands); used = []
for i in cands:
    if all(np.linalg.norm(PV[i] - PV[j]) > 0.42 for j in used): used.append(i)
    if len(used) == len(CHANNELS): break
for k, i in enumerate(used):
    n = PV[i]; up = n; side = np.cross(up, [0, 1, 0.3]); side /= np.linalg.norm(side); fw = np.cross(up, side)
    h = 0.12 + 0.12 * rng.random(); w = 0.045
    base = PV_D[i] * 0.99
    ring = [base + w * (math.cos(a) * side + math.sin(a) * fw) for a in np.linspace(0, 2 * math.pi, 7)[:-1]]
    TOWERS.append({'name': CHANNELS[k], 'n': n, 'ring': np.array(ring), 'h': h, 'col': np.array(hexrgb(['#38bdf8', '#818cf8', '#f472b6', '#facc15', '#34d399'][k % 5])),
                   'spin_axis': rng.standard_normal(3), 'fly': 0.8 + rng.random() * 0.8})

SV, SF = icosphere(1)
SEDGES = sorted({tuple(sorted((f[a], f[(a + 1) % 3]))) for f in SF for a in range(3)})
MV, MF = icosphere(0); MV = MV * (0.8 + 0.4 * rng.random((len(MV), 1)))
STARS = [(rng.random() * W, rng.random() * H, rng.random()) for _ in range(160)]

def shade(col, nrm, amb=0.35):
    d = max(0.0, float(nrm @ LIGHT)); k = amb + (1 - amb) * d; return tuple(np.clip(col * k, 0, 1))

def poly(c, pts):
    c.move_to(*pts[0])
    for p in pts[1:]: c.line_to(*p)
    c.close_path()

# ---------- script
tl = Timeline()
tl.wait(0.15)
tl.say("This is your Discord server.", 'af_heart', 1.05, gap=0.25); tl.mark('built')
tl.say("Years of channels, roles, and inside jokes.", 'af_heart', 1.05, gap=0.3)
tl.mark('night')
tl.say("Now give one new mod admin, and go to sleep.", 'af_heart', 1.02, gap=0.15)
tl.mark('meteor'); tl.wait(0.9); tl.mark('impact'); tl.sfx('impact', at=tl.marks['impact'])
tl.sfx('riser', at=tl.marks['meteor'] - 0.3, gain=0.6)
tl.wait(0.5)
tl.say("Gone. Every channel.", 'af_heart', 0.98, gap=0.35)
tl.mark('rewind'); tl.sfx('rewind')
tl.say("Unless your bot was watching.", 'af_heart', 1.02, gap=0.2)
tl.mark('shield'); tl.sfx('shield')
tl.say("Anti-nuke stops the mass delete, and restore puts it all back.", 'af_heart', 1.06, gap=0.3)
tl.mark('cta'); tl.sfx('whoosh'); tl.sfx('logo', at=tl.t + 0.3)
tl.say("Make your own bot with it, free. Kyro hosting dot X Y Z.", 'af_heart', 1.04, gap=0.2)
DUR = tl.t + 1.6
M = tl.marks

def tower_state(t):
    """0 = standing, 1 = blown away. impact blows them off, rewind brings them back"""
    if t < M['impact']: return 0.0
    if t < M['rewind']: return ease_out(prog(t, M['impact'], 1.4))
    return 1 - ease_io(prog(t, M['rewind'], 1.3))

def draw(c, t):
    night = ease_io(prog(t, M['night'], 1.2)) * (1 - ease_io(prog(t, M['shield'], 1.0)))
    top = np.array(hexrgb('#0b1026')) * (1 - night) + np.array(hexrgb('#05030f')) * night
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *top); g.add_color_stop_rgb(1, *hexrgb('#1a1145')); c.set_source(g); c.paint()
    for x, y, b in STARS:
        c.set_source_rgba(1, 1, 1, 0.25 + 0.6 * b * (0.6 + 0.4 * math.sin(t * 2 + x))); c.arc(x, y, 1.2 + b * 1.6, 0, 7); c.fill()

    # camera: fly-in at start, shake at impact, push in at the end
    intro = back(prog(t, 0, 1.1)); scale = 0.25 + 0.75 * intro
    if t > M['cta']: scale *= 1 - 0.25 * ease_io(prog(t, M['cta'], 1.0))
    shake = 0
    if M['impact'] <= t < M['impact'] + 0.6: shake = 22 * (1 - prog(t, M['impact'], 0.6))
    cx = CX + shake * math.sin(t * 90); cy = CY + shake * math.cos(t * 77) - (180 if t > M['cta'] else 0) * ease_io(prog(t, M['cta'], 1.0))
    spin = 2.2 * (1 - ease_out(prog(t, 0, 1.5))) + t * 0.35
    Rm = rot(0.35, spin)

    # planet
    V = PV_D @ Rm.T; P = proj(V, scale, cx, cy)
    faces = []
    for k, f in enumerate(PF):
        a, b, d = V[f[0]], V[f[1]], V[f[2]]
        nrm = np.cross(b - a, d - a); nl = np.linalg.norm(nrm)
        if nl == 0: continue
        nrm /= nl
        if nrm[2] <= 0: continue
        faces.append(((a[2] + b[2] + d[2]) / 3, [P[i] for i in f], shade(FCOL[k] * (1 - 0.6 * night), nrm, 0.3 + 0.2 * (1 - night))))
    faces.sort(key=lambda q: q[0])
    for _, pts, col in faces:
        poly(c, pts); c.set_source_rgb(*col); c.fill_preserve(); c.set_line_width(1); c.stroke()

    # towers
    st = tower_state(t); labels = []
    for tw_ in TOWERS:
        off = tw_['n'] * st * tw_['fly'] * 2.2
        R2 = axis_rot(tw_['spin_axis'], st * 6 * tw_['fly'])
        ring = tw_['ring']; top = ring + tw_['n'] * tw_['h']
        cen = ring.mean(0)
        ring2 = (ring - cen) @ R2.T + cen + off; top2 = (top - cen) @ R2.T + cen + off
        rr, tt = ring2 @ Rm.T, top2 @ Rm.T
        if (cen @ Rm.T)[2] < -0.05 and st < 0.1: continue
        pr, pt = proj(rr, scale, cx, cy), proj(tt, scale, cx, cy)
        alpha = 1 - clamp((st - 0.6) / 0.4)
        quads = []
        for i in range(6):
            j = (i + 1) % 6; q3 = [rr[i], rr[j], tt[j], tt[i]]
            nrm = np.cross(q3[1] - q3[0], q3[3] - q3[0]); nl = np.linalg.norm(nrm)
            if nl == 0: continue
            nrm /= nl
            if nrm[2] > 0: quads.append((np.mean([q[2] for q in q3]), [pr[i], pr[j], pt[j], pt[i]], shade(tw_['col'], nrm, 0.4)))
        quads.sort(key=lambda q: q[0])
        for _, pts, col in quads:
            poly(c, pts); c.set_source_rgba(*col, alpha); c.fill()
        poly(c, list(pt)); c.set_source_rgba(*np.clip(tw_['col'] * 1.15, 0, 1), alpha); c.fill()
        if t > M['built'] - 1.2:
            anchor_top = (top - 0) @ Rm.T; z = (cen @ Rm.T)[2]
            if z > 0.25:
                pos = proj(anchor_top, scale, cx, cy).mean(0) if st > 0.05 else pt.mean(0)
                labels.append((pos, tw_['name'], 0 if st > 0.05 else st))

    # labels (billboards)
    for (x, y), name, s_ in labels:
        a = ease_out(prog(t, M['built'] - 1.2, 0.5))
        dead = M['impact'] <= t < M['rewind'] + 0.9
        restored = t >= M['rewind'] + 0.9
        txt = name + ('  deleted' if dead else ('  ✓' if restored else ''))
        font(c, 30, 'Inter'); w = tw(c, txt) + 34
        yy = y - 40 - (s_ * 120)
        c.set_source_rgba(*(hexrgb('#ef4444') if dead else hexrgb('#0f172a')), 0.88 * a); rrect(c, x - w / 2, yy - 34, w, 50, 14); c.fill()
        c.set_source_rgba(*(hexrgb('#4ade80') if restored else (1, 1, 1)), a); c.move_to(x - w / 2 + 17, yy); c.show_text(txt); c.new_path()

    # meteor
    if M['meteor'] - 0.2 <= t < M['impact']:
        k = ease_in(prog(t, M['meteor'] - 0.2, M['impact'] - M['meteor'] + 0.2))
        mx, my = lerp(980, cx + 120, k), lerp(-160, cy - 200, k)
        for i in range(14):
            tx, ty = lerp(980, cx + 120, max(0, k - i * 0.03)), lerp(-160, cy - 200, max(0, k - i * 0.03))
            c.set_source_rgba(1, 0.4 + 0.03 * i, 0.1, 0.55 * (1 - i / 14)); c.arc(tx, ty, 70 - i * 4, 0, 7); c.fill()
        MVr = MV @ rot(t * 3, t * 4).T; Pm = MVr[:, :2] * 85 + [mx, my]
        for f in MF:
            a, b, d = MVr[f[0]], MVr[f[1]], MVr[f[2]]; nrm = np.cross(b - a, d - a); nrm /= np.linalg.norm(nrm)
            if nrm[2] > 0: poly(c, [Pm[i] for i in f]); c.set_source_rgb(*shade(np.array(hexrgb('#ef4444')), nrm, 0.4)); c.fill()
        font(c, 34); text(c, 'new_mod (Admin)', mx, my - 120, 44, '#fecaca')
    if M['impact'] <= t < M['rewind'] + 1.2:
        k = prog(t, M['impact'], 2.5); back_ = prog(t, M['rewind'], 1.2)
        rr_ = np.random.default_rng(9)
        for i in range(40):
            ang = rr_.random() * 6.283; sp = 300 + rr_.random() * 700; sz = 8 + rr_.random() * 18
            d = sp * ease_out(k) * (1 - ease_io(back_))
            x, y = cx + 100 + math.cos(ang) * d, cy - 160 + math.sin(ang) * d
            c.set_source_rgba(*hexrgb(['#38bdf8', '#f472b6', '#facc15', '#a3a3a3'][i % 4]), 0.85 * (1 - back_))
            c.save(); c.translate(x, y); c.rotate(t * 5 + i); c.rectangle(-sz / 2, -sz / 2, sz, sz); c.fill(); c.restore()
    # impact flash + shock ring
    if M['impact'] <= t < M['impact'] + 0.8:
        k = prog(t, M['impact'], 0.8)
        c.set_source_rgba(1, 0.85, 0.7, 0.8 * (1 - k) ** 2); c.paint()
        c.set_source_rgba(1, 0.5, 0.2, 1 - k); c.set_line_width(14 * (1 - k)); c.arc(cx + 100, cy - 160, 60 + 600 * ease_out(k), 0, 7); c.stroke()
    # rewind effect
    if M['rewind'] <= t < M['rewind'] + 1.3:
        k = prog(t, M['rewind'], 1.3)
        for i in range(10):
            y = (i * 211 + t * 2600) % H
            c.set_source_rgba(1, 1, 1, 0.06 * (1 - k)); c.rectangle(0, y, W, 6); c.fill()
        text(c, '◀◀  REWIND', W / 2, 330, 60, '#ffffff', alpha=0.9 * (1 - k) * (0.6 + 0.4 * math.sin(t * 20)))

    # shield dome
    if t >= M['shield'] - 0.2:
        a = ease_out(prog(t, M['shield'] - 0.2, 0.8))
        Vs = SV @ rot(0.35, -t * 0.25).T * 1.32
        Ps = proj(Vs, scale, cx, cy)
        for i, j in SEDGES:
            front = (Vs[i][2] + Vs[j][2]) / 2
            if front < 0: continue
            c.set_source_rgba(0.22, 0.74, 0.97, a * (0.25 + 0.5 * front) * (0.8 + 0.2 * math.sin(t * 4 + i)))
            c.set_line_width(3); c.move_to(*Ps[i]); c.line_to(*Ps[j]); c.stroke()
        if t < M['cta']:
            font(c, 46); lab = 'Anti-nuke  +  restore'; w = tw(c, lab) + 60
            c.set_source_rgba(*hexrgb('#0ea5e9'), 0.92 * a); rrect(c, W / 2 - w / 2, 1390 - 64, w, 88, 44); c.fill()
            text(c, lab, W / 2, 1390 - 4, 46, '#ffffff', alpha=a)

    # hook text (first 2.2 s): names the subject instantly, readable with the sound off
    if t < M['built'] + 0.2:
        a = 1 - prog(t, M['built'] - 0.3, 0.5)
        text(c, 'your discord server,', W / 2, 300, 80, '#ffffff', alpha=a)
        text(c, 'as a planet', W / 2, 400, 80, '#38bdf8', alpha=a)
    if M['night'] <= t < M['meteor']:
        text(c, '3:07 AM', W / 2, 330, 90, '#fde68a', 'Anton', bold=False, alpha=ease_out(prog(t, M['night'], 0.4)))

    # CTA
    if t >= M['cta']:
        k = back(prog(t, M['cta'] + 0.2, 0.6))
        c.save(); c.translate(W / 2, 1200); c.scale(k, k)
        text(c, 'Make your own bot', 0, 0, 74, '#ffffff')
        text(c, 'kyrohosting.xyz', 0, 100, 84, '#38bdf8')
        text(c, 'free plan  ·  $5 credit when you sign up', 0, 175, 36, '#cbd5e1', bold=False)
        c.restore()
    else:
        captions(c, tl, t, y=1540, size=64, hi='#fde68a')

AUDIO = mixdown(tl, DUR, music('cinematic', DUR, bpm=70, drop=M['impact']), 0.55)
SCRIPT = {"lines": [l['text'] for l in tl.lines]}
if __name__ == '__main__':
    import sys
    render(draw, DUR, sys.argv[1], AUDIO, post=lambda b, t: glow(b, 0.35, 25))
    print(round(DUR, 2))
