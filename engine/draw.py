"""
Everything drawn in a Kyro video, in code (so characters stay identical from video to video and
nothing needs licensing): the Kyro robot and human characters, environments, overlays (real Kyro
screenshots, verified price comparisons, chats, code, lists, big text, end card) and captions.
All coordinates are for a 1080x1920 frame.
"""
from __future__ import annotations
import math
import os
import cairocffi as cairo

W, H = 1080, 1920
HERE = os.path.dirname(os.path.abspath(__file__))
FONT = 'Inter'
SKY = (0.055, 0.647, 0.914)       # #0ea5e9, Kyro primary
SKY_L = (0.22, 0.741, 0.973)      # #38bdf8
NAVY = (0.043, 0.071, 0.125)      # #0b1220
WHITE = (1, 1, 1)
_images: dict[str, cairo.ImageSurface] = {}


def hexc(h: str):
    h = h.lstrip('#')
    return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))


def ease(t: float) -> float:
    t = max(0.0, min(1.0, t))
    return t * t * (3 - 2 * t)


def back(t: float) -> float:
    t = max(0.0, min(1.0, t))
    c = 1.70158
    return 1 + (c + 1) * (t - 1) ** 3 + c * (t - 1) ** 2


def rrect(c, x, y, w, h, r):
    r = min(r, w / 2, h / 2)
    c.new_sub_path()
    c.arc(x + w - r, y + r, r, -math.pi / 2, 0)
    c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi)
    c.arc(x + r, y + r, r, math.pi, 3 * math.pi / 2)
    c.close_path()


def font(c, size, bold=True):
    c.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    c.set_font_size(size)


def text_w(c, s):
    return c.text_extents(s)[4]


def wrap(c, s: str, maxw: float) -> list[str]:
    out, line = [], ''
    for word in s.split():
        t = f'{line} {word}'.strip()
        if text_w(c, t) > maxw and line:
            out.append(line)
            line = word
        else:
            line = t
    if line:
        out.append(line)
    return out


def text_center(c, s, cx, y, size, color=WHITE, stroke=None, bold=True, maxw=None):
    font(c, size, bold)
    lines = wrap(c, s, maxw) if maxw else [s]
    for i, ln in enumerate(lines):
        x = cx - text_w(c, ln) / 2
        yy = y + i * size * 1.18
        if stroke:
            c.move_to(x, yy)
            c.text_path(ln)
            c.set_source_rgb(*stroke)
            c.set_line_width(size * 0.16)
            c.set_line_join(cairo.LINE_JOIN_ROUND)
            c.stroke()
        c.move_to(x, yy)
        c.set_source_rgb(*color)
        c.show_text(ln)
    return len(lines) * size * 1.18


def image(name: str) -> cairo.ImageSurface:
    if name not in _images:
        path = name if os.path.isabs(name) else os.path.join(HERE, 'assets', name if name.endswith('.png') else f'screens/{name}.png')
        _images[name] = cairo.ImageSurface.create_from_png(path)
    return _images[name]


# ---------------------------------------------------------------- characters
def robot(c, x, y, s, t, talk=0.0, mood='normal', gesture=None, accent=SKY):
    """The Kyro robot. (x, y) = feet centre; s = scale (1 = about 760 px tall)."""
    bob = math.sin(t * 2.2) * 6 * s
    c.save()
    c.translate(x, y + bob)
    c.scale(s, s)
    # shadow
    c.save(); c.scale(1, 0.18); c.arc(0, 0, 170, 0, 2 * math.pi); c.set_source_rgba(0, 0, 0, 0.25); c.fill(); c.restore()
    # legs
    for lx in (-60, 60):
        rrect(c, lx - 28, -170, 56, 160, 26); c.set_source_rgb(0.86, 0.9, 0.95); c.fill()
        rrect(c, lx - 40, -30, 80, 34, 16); c.set_source_rgb(*accent); c.fill()
    # body
    g = cairo.LinearGradient(0, -470, 0, -150)
    g.add_color_stop_rgb(0, 0.97, 0.98, 1); g.add_color_stop_rgb(1, 0.82, 0.88, 0.95)
    rrect(c, -150, -480, 300, 330, 80); c.set_source(g); c.fill()
    # chest panel with the Kyro mark
    rrect(c, -78, -400, 156, 120, 36); c.set_source_rgb(*NAVY); c.fill()
    pulse = 0.65 + 0.35 * math.sin(t * 4)
    c.set_source_rgba(*accent, pulse)
    font(c, 74); c.move_to(-text_w(c, 'K') / 2, -312); c.show_text('K')
    # arms
    wave = math.sin(t * 9) * 0.5 if gesture == 'wave' else 0
    for side in (-1, 1):
        c.save()
        c.translate(side * 160, -430)
        ang = side * 0.18
        if gesture == 'point' and side == 1:
            ang = -1.25
        elif gesture == 'wave' and side == 1:
            ang = -2.4 + wave
        elif gesture == 'shrug':
            ang = side * 0.9
        elif gesture == 'cheer':
            ang = side * 2.6 + math.sin(t * 8) * 0.15
        c.rotate(ang)
        rrect(c, -26, 0, 52, 210, 26); c.set_source_rgb(0.86, 0.9, 0.95); c.fill()
        c.arc(0, 215, 34, 0, 2 * math.pi); c.set_source_rgb(*accent); c.fill()
        c.restore()
    # neck + head
    rrect(c, -40, -520, 80, 60, 20); c.set_source_rgb(0.7, 0.76, 0.84); c.fill()
    g = cairo.LinearGradient(0, -800, 0, -500)
    g.add_color_stop_rgb(0, 1, 1, 1); g.add_color_stop_rgb(1, 0.85, 0.9, 0.96)
    rrect(c, -190, -800, 380, 300, 110); c.set_source(g); c.fill()
    # ear lights
    for side in (-1, 1):
        rrect(c, side * 190 - 18, -690, 36, 90, 18); c.set_source_rgb(*accent); c.fill()
    # antenna
    c.set_source_rgb(0.7, 0.76, 0.84); c.set_line_width(14); c.move_to(0, -800); c.line_to(0, -870); c.stroke()
    glow = cairo.RadialGradient(0, -885, 2, 0, -885, 46)
    glow.add_color_stop_rgba(0, *accent, 0.9 * pulse); glow.add_color_stop_rgba(1, *accent, 0)
    c.set_source(glow); c.arc(0, -885, 46, 0, 2 * math.pi); c.fill()
    c.arc(0, -885, 18, 0, 2 * math.pi); c.set_source_rgb(*accent); c.fill()
    # visor
    rrect(c, -150, -760, 300, 210, 80); c.set_source_rgb(*NAVY); c.fill()
    blink = (t % 3.7) < 0.12
    c.set_source_rgb(*SKY_L)
    for ex in (-62, 62):
        if blink:
            rrect(c, ex - 30, -675, 60, 10, 5); c.fill()
        elif mood == 'happy':
            c.set_line_width(14); c.set_line_cap(cairo.LINE_CAP_ROUND)
            c.arc(ex, -655, 28, math.pi * 1.1, math.pi * 1.9); c.stroke()
        elif mood == 'surprised':
            c.arc(ex, -665, 34, 0, 2 * math.pi); c.fill()
        elif mood == 'wink' and ex > 0:
            c.set_line_width(12); c.set_line_cap(cairo.LINE_CAP_ROUND); c.move_to(ex - 26, -665); c.line_to(ex + 26, -665); c.stroke()
        elif mood == 'angry':
            c.save(); c.translate(ex, -665); c.rotate(-0.35 if ex < 0 else 0.35); rrect(c, -30, -16, 60, 32, 12); c.fill(); c.restore()
        else:
            c.save(); c.translate(ex, -668); c.scale(1, 1.35); c.arc(0, 0, 24, 0, 2 * math.pi); c.restore(); c.fill()
    # mouth: an equalizer that follows the voice
    bars = 7
    for i in range(bars):
        hgt = 8 + talk * (40 * (0.55 + 0.45 * math.sin(t * 30 + i * 1.7)))
        rrect(c, -63 + i * 18, -600 - hgt / 2, 10, hgt, 5)
        c.set_source_rgba(*SKY_L, 0.95); c.fill()
    c.restore()


SKIN = ['#f1c27d', '#e0ac69', '#c68642', '#8d5524', '#ffdbac']


def human(c, x, y, s, t, talk=0.0, look=None, mood='normal', gesture=None):
    """A flat-style person from the waist up. (x, y) = bottom centre (usually hidden by a desk)."""
    look = look or {}
    skin = hexc(look.get('skin', '#f1c27d'))
    hair = hexc(look.get('hair', '#2b1d14'))
    shirt = hexc(look.get('shirt', '#6366f1'))
    style = look.get('hairStyle', 'short')
    bob = math.sin(t * 1.8 + 1) * 4 * s
    c.save()
    c.translate(x, y + bob)
    c.scale(s, s)
    # torso (hoodie)
    rrect(c, -210, -420, 420, 460, 150); c.set_source_rgb(*shirt); c.fill()
    c.set_source_rgba(0, 0, 0, 0.12); c.move_to(-40, -400); c.line_to(0, -330); c.line_to(40, -400); c.close_path(); c.fill()
    # arms (simple)
    for side in (-1, 1):
        c.save(); c.translate(side * 190, -360)
        ang = side * 0.25
        if gesture == 'shrug':
            ang = side * 1.1
        elif gesture == 'facepalm' and side == 1:
            ang = -2.2
        elif gesture == 'cheer':
            ang = side * 2.7
        c.rotate(ang)
        rrect(c, -40, 0, 80, 260, 40); c.set_source_rgb(*shirt); c.fill()
        c.arc(0, 265, 36, 0, 2 * math.pi); c.set_source_rgb(*skin); c.fill()
        c.restore()
    # neck + head
    rrect(c, -45, -470, 90, 80, 30); c.set_source_rgb(*[v * 0.9 for v in skin]); c.fill()
    c.save(); c.translate(0, -620); c.scale(1, 1.1); c.arc(0, 0, 150, 0, 2 * math.pi); c.restore()
    c.set_source_rgb(*skin); c.fill()
    # ears
    for side in (-1, 1):
        c.arc(side * 150, -610, 28, 0, 2 * math.pi); c.set_source_rgb(*skin); c.fill()
    # hair
    c.set_source_rgb(*hair)
    if style == 'long':
        rrect(c, -175, -790, 350, 420, 150); c.fill()
        c.save(); c.translate(0, -620); c.scale(1, 1.1); c.arc(0, 0, 145, 0, 2 * math.pi); c.restore(); c.set_source_rgb(*skin); c.fill()
        c.set_source_rgb(*hair); c.save(); c.translate(0, -700); c.scale(1.05, 0.55); c.arc(0, 0, 150, math.pi, 2 * math.pi); c.restore(); c.fill()
    elif style == 'cap':
        c.save(); c.translate(0, -700); c.scale(1.08, 0.62); c.arc(0, 0, 150, math.pi, 2 * math.pi); c.restore(); c.fill()
        rrect(c, -10, -720, 210, 40, 20); c.fill()
    elif style == 'curly':
        for i in range(9):
            a = math.pi + i * math.pi / 8
            c.arc(math.cos(a) * 130, -650 + math.sin(a) * 150, 52, 0, 2 * math.pi); c.fill()
    else:
        c.save(); c.translate(0, -700); c.scale(1.05, 0.62); c.arc(0, 0, 150, math.pi, 2 * math.pi); c.restore(); c.fill()
        c.move_to(-150, -700); c.curve_to(-120, -780, 60, -800, 150, -700); c.fill()
    # face
    blink = (t % 4.3) < 0.12
    c.set_source_rgb(0.1, 0.1, 0.12)
    for ex in (-52, 52):
        if blink:
            rrect(c, ex - 16, -625, 32, 6, 3); c.fill()
        else:
            c.arc(ex, -622, 14 if mood != 'surprised' else 18, 0, 2 * math.pi); c.fill()
    # brows
    c.set_line_width(9); c.set_line_cap(cairo.LINE_CAP_ROUND)
    tilt = {'angry': 14, 'sad': -12, 'surprised': -4}.get(mood, 0)
    for ex in (-52, 52):
        d = tilt if ex < 0 else -tilt
        c.move_to(ex - 26, -665 - d * 0.3); c.line_to(ex + 26, -665 + d * 0.3); c.stroke()
    # mouth follows the voice
    open_ = 4 + talk * 34
    if mood in ('happy',) and talk < 0.1:
        c.set_line_width(8); c.arc(0, -565, 38, 0.15 * math.pi, 0.85 * math.pi); c.stroke()
    elif mood == 'sad' and talk < 0.1:
        c.set_line_width(8); c.arc(0, -530, 34, 1.2 * math.pi, 1.8 * math.pi); c.stroke()
    else:
        c.save(); c.translate(0, -560); c.scale(1, open_ / 34); c.arc(0, 0, 34, 0, 2 * math.pi); c.restore()
        c.set_source_rgb(0.45, 0.12, 0.15); c.fill()
    c.restore()


# ---------------------------------------------------------------- environments
def env(c, name, t, world_w, opts=None):
    opts = opts or {}
    if name == 'bedroom':
        g = cairo.LinearGradient(0, 0, 0, H)
        g.add_color_stop_rgb(0, 0.13, 0.1, 0.24); g.add_color_stop_rgb(1, 0.07, 0.06, 0.15)
        c.rectangle(0, 0, world_w, H); c.set_source(g); c.fill()
        # LED strip cycling colours
        hue = (t * 0.08) % 1
        r, gg, b = [0.5 + 0.5 * math.cos(2 * math.pi * (hue + k / 3)) for k in range(3)]
        lg = cairo.LinearGradient(0, 0, 0, 260)
        lg.add_color_stop_rgba(0, r, gg, b, 0.55); lg.add_color_stop_rgba(1, r, gg, b, 0)
        c.rectangle(0, 0, world_w, 260); c.set_source(lg); c.fill()
        # window with night sky
        wx = world_w * 0.5 - 230
        rrect(c, wx, 230, 460, 520, 20); c.set_source_rgb(0.04, 0.06, 0.16); c.fill()
        for i in range(26):
            sx = wx + 30 + (i * 137) % 400
            sy = 260 + (i * 89) % 440
            tw = 0.4 + 0.6 * abs(math.sin(t * 1.5 + i))
            c.arc(sx, sy, 3, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, tw); c.fill()
        c.arc(wx + 340, 360, 46, 0, 2 * math.pi); c.set_source_rgb(0.98, 0.95, 0.8); c.fill()
        c.set_source_rgb(0.2, 0.17, 0.33); c.set_line_width(14)
        rrect(c, wx, 230, 460, 520, 20); c.stroke(); c.move_to(wx + 230, 230); c.line_to(wx + 230, 750); c.stroke()
        # shelf + plant
        rrect(c, 60, 820, 300, 18, 6); c.set_source_rgb(0.32, 0.25, 0.45); c.fill()
        rrect(c, 110, 740, 70, 80, 14); c.set_source_rgb(0.85, 0.45, 0.3); c.fill()
        for k in range(5):
            c.save(); c.translate(145, 745); c.rotate(-0.9 + k * 0.45); c.scale(1, 2.4); c.arc(0, -18, 16, 0, 2 * math.pi); c.restore()
            c.set_source_rgb(0.2, 0.65, 0.4); c.fill()
        # floor
        c.rectangle(0, 1500, world_w, H - 1500); c.set_source_rgb(0.1, 0.08, 0.17); c.fill()
    elif name == 'studio':
        g = cairo.LinearGradient(0, 0, world_w, H)
        g.add_color_stop_rgb(0, 0.02, 0.15, 0.35); g.add_color_stop_rgb(1, 0.01, 0.05, 0.16)
        c.rectangle(0, 0, world_w, H); c.set_source(g); c.fill()
        for i in range(12):
            c.set_source_rgba(*SKY_L, 0.06); c.set_line_width(3)
            c.move_to(0, 200 + i * 110); c.line_to(world_w, 200 + i * 110 + 200 * math.sin(t * 0.3 + i)); c.stroke()
        font(c, 150); c.set_source_rgba(1, 1, 1, 0.06); c.move_to(40, 520); c.show_text('BOT NEWS')
    elif name == 'city':
        g = cairo.LinearGradient(0, 0, 0, H)
        g.add_color_stop_rgb(0, 0.12, 0.02, 0.22); g.add_color_stop_rgb(0.7, 0.35, 0.05, 0.4); g.add_color_stop_rgb(1, 0.05, 0.02, 0.1)
        c.rectangle(0, 0, world_w, H); c.set_source(g); c.fill()
        for layer, (shade, base) in enumerate([(0.18, 1150), (0.1, 1300)]):
            x = -40
            i = 0
            while x < world_w:
                bw = 120 + (i * 53 + layer * 31) % 140
                bh = 300 + (i * 97 + layer * 71) % 520
                c.rectangle(x, base - bh, bw, bh + 700); c.set_source_rgb(shade * 0.6, shade * 0.3, shade); c.fill()
                for wy in range(int(base - bh) + 30, base, 46):
                    for wx2 in range(int(x) + 16, int(x + bw) - 20, 34):
                        if ((wx2 * 7 + wy * 3 + i) % 5) == 0:
                            on = 0.5 + 0.5 * math.sin(t * 2 + wx2 + wy)
                            c.rectangle(wx2, wy, 16, 22); c.set_source_rgba(0.2, 0.9, 1.0, 0.35 + 0.4 * on); c.fill()
                x += bw + 8
                i += 1
        c.set_source_rgba(0.6, 0.8, 1, 0.25); c.set_line_width(2)
        for i in range(70):
            rx = (i * 157 + t * 900) % world_w
            ry = (i * 263 + t * 1600) % H
            c.move_to(rx, ry); c.line_to(rx - 12, ry + 40); c.stroke()
    else:  # 'brand' and fallback: Kyro blue gradient with a soft grid
        g = cairo.LinearGradient(0, 0, world_w, H)
        g.add_color_stop_rgb(0, 0.03, 0.09, 0.2); g.add_color_stop_rgb(1, 0.01, 0.03, 0.09)
        c.rectangle(0, 0, world_w, H); c.set_source(g); c.fill()
        c.set_source_rgba(*SKY, 0.08); c.set_line_width(2)
        off = (t * 30) % 90
        for gx in range(0, int(world_w) + 90, 90):
            c.move_to(gx - off, 0); c.line_to(gx - off, H); c.stroke()
        for gy in range(0, H + 90, 90):
            c.move_to(0, gy + off); c.line_to(world_w, gy + off); c.stroke()
        glow = cairo.RadialGradient(world_w / 2, 700, 10, world_w / 2, 700, 700)
        glow.add_color_stop_rgba(0, *SKY, 0.35); glow.add_color_stop_rgba(1, *SKY, 0)
        c.set_source(glow); c.paint()


def desk(c, world_w, t, screen=None):
    """a desk in front of the characters, with a glowing monitor"""
    rrect(c, -40, 1330, world_w + 80, 70, 14); c.set_source_rgb(0.32, 0.22, 0.18); c.fill()
    c.rectangle(0, 1395, world_w, 600); c.set_source_rgb(0.2, 0.14, 0.12); c.fill()


# ---------------------------------------------------------------- overlays
def panel(c, x, y, w, h, alpha=0.92):
    c.save(); rrect(c, x + 6, y + 14, w, h, 36); c.set_source_rgba(0, 0, 0, 0.35); c.fill(); c.restore()
    rrect(c, x, y, w, h, 36); c.set_source_rgba(0.06, 0.09, 0.16, alpha); c.fill()
    rrect(c, x, y, w, h, 36); c.set_source_rgba(*SKY_L, 0.35); c.set_line_width(3); c.stroke()


def overlay(c, ov: dict, p: float, t: float):
    """p = 0..1 entrance progress (then holds at 1)."""
    kind = ov.get('type')
    k = back(p)
    if kind == 'text':
        s = 0.6 + 0.4 * k
        c.save(); c.translate(W / 2, ov.get('y', 760)); c.scale(s, s)
        col = hexc(ov['color']) if ov.get('color') else WHITE
        text_center(c, ov['text'], 0, 0, ov.get('size', 112), col, stroke=(0, 0, 0), maxw=900 / s)
        c.restore()
    elif kind == 'screenshot':
        img = image(ov['src'])
        iw, ih = img.get_width(), img.get_height()
        bw = 960
        bh = bw * ih / iw
        x = (W - bw) / 2
        y = 520 + (1 - k) * 900
        panel(c, x - 18, y - 70, bw + 36, bh + 100)
        for i, col in enumerate([(0.94, 0.33, 0.31), (0.98, 0.75, 0.18), (0.16, 0.79, 0.46)]):
            c.arc(x + 20 + i * 34, y - 34, 10, 0, 2 * math.pi); c.set_source_rgb(*col); c.fill()
        font(c, 24, False); c.set_source_rgba(1, 1, 1, 0.6); c.move_to(x + 130, y - 26); c.show_text(ov.get('url', 'kyrohosting.xyz/dashboard'))
        c.save(); rrect(c, x, y, bw, bh, 16); c.clip()
        zoom = 1 + 0.06 * min(1, t / 6)
        c.translate(x + bw / 2, y + bh / 2); c.scale(bw / iw * zoom, bw / iw * zoom); c.translate(-iw / 2, -ih / 2)
        c.set_source_surface(img, 0, 0); c.paint(); c.restore()
        if ov.get('caption'):
            text_center(c, ov['caption'], W / 2, y + bh + 110, 54, WHITE, stroke=(0, 0, 0), maxw=940)
    elif kind == 'price':
        rows = ov['rows']
        h = 230 + 170 * len(rows)
        y = 430 + (1 - k) * 1100
        panel(c, 70, y, W - 140, h)
        text_center(c, ov.get('title', 'Price check'), W / 2, y + 100, 56)
        for i, r in enumerate(rows):
            yy = y + 190 + i * 170
            us = r.get('highlight')
            rrect(c, 110, yy, W - 220, 140, 28)
            c.set_source_rgba(*(SKY if us else (1, 1, 1)), 0.22 if us else 0.06); c.fill()
            font(c, 46); c.set_source_rgb(*WHITE); c.move_to(150, yy + 70); c.show_text(r['name'])
            font(c, 30, False); c.set_source_rgba(1, 1, 1, 0.7); c.move_to(150, yy + 112); c.show_text(r.get('note', ''))
            font(c, 64); price = r['price']
            c.set_source_rgb(*(SKY_L if us else WHITE)); c.move_to(W - 150 - text_w(c, price), yy + 92); c.show_text(price)
        if ov.get('source'):
            font(c, 26, False); c.set_source_rgba(1, 1, 1, 0.55)
            src = f"Source: {ov['source']}"
            c.move_to(W / 2 - text_w(c, src) / 2, y + h - 30); c.show_text(src)
    elif kind == 'chat':
        msgs = ov['messages']
        shown = max(1, min(len(msgs), int(t / ov.get('every', 0.9)) + 1))
        y0 = 420
        panel(c, 60, y0, W - 120, 160 + 190 * len(msgs))
        font(c, 34); c.set_source_rgba(1, 1, 1, 0.7); c.move_to(110, y0 + 80); c.show_text('# ' + ov.get('channel', 'general'))
        for i, m in enumerate(msgs[:shown]):
            yy = y0 + 140 + i * 190
            av = hexc(m.get('color', '#8b5cf6'))
            c.arc(140, yy + 40, 40, 0, 2 * math.pi); c.set_source_rgb(*(SKY if m.get('bot') else av)); c.fill()
            font(c, 34); c.set_source_rgb(*(SKY_L if m.get('bot') else WHITE)); c.move_to(200, yy + 30); c.show_text(m['name'])
            if m.get('bot'):
                nx = 200 + text_w(c, m['name']) + 16
                rrect(c, nx, yy, 80, 38, 8); c.set_source_rgb(*SKY); c.fill()
                font(c, 22); c.set_source_rgb(*WHITE); c.move_to(nx + 14, yy + 27); c.show_text('BOT')
            font(c, 34, False); c.set_source_rgb(0.9, 0.92, 0.96)
            for j, ln in enumerate(wrap(c, m['text'], W - 330)[:3]):
                c.move_to(200, yy + 78 + j * 40); c.show_text(ln)
    elif kind == 'code':
        lines = ov['lines']
        y = 480 + (1 - k) * 900
        panel(c, 60, y, W - 120, 120 + 64 * len(lines))
        chars = int(t * 38)
        font(c, 34, False)
        c.select_font_face('DejaVu Sans Mono', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL); c.set_font_size(32)
        for i, ln in enumerate(lines):
            vis = ln[: max(0, chars - sum(len(x) for x in lines[:i]))]
            c.set_source_rgb(*((0.98, 0.45, 0.45) if ov.get('error_line') == i else (0.75, 0.86, 1)))
            c.move_to(110, y + 90 + i * 64); c.show_text(vis)
    elif kind == 'error':
        y = 700 + (1 - k) * 60
        sh = math.sin(t * 60) * 8 * max(0, 1 - t * 3)
        c.save(); c.translate(sh, 0)
        rrect(c, 90, y, W - 180, 330, 32); c.set_source_rgb(0.55, 0.08, 0.1); c.fill()
        rrect(c, 90, y, W - 180, 330, 32); c.set_source_rgb(0.98, 0.45, 0.45); c.set_line_width(4); c.stroke()
        text_center(c, ov.get('title', 'Error'), W / 2, y + 110, 64)
        font(c, 36, False); c.set_source_rgb(1, 0.85, 0.85)
        for j, ln in enumerate(wrap(c, ov['text'], W - 300)[:3]):
            c.move_to(W / 2 - text_w(c, ln) / 2, y + 190 + j * 46); c.show_text(ln)
        c.restore()
    elif kind == 'list':
        items = ov['items']
        y = 430
        panel(c, 70, y, W - 140, 200 + 130 * len(items))
        text_center(c, ov.get('title', ''), W / 2, y + 100, 56)
        for i, it in enumerate(items):
            pi = min(1, max(0, (t - i * ov.get('every', 0.6)) / 0.35))
            if pi <= 0:
                continue
            yy = y + 190 + i * 130
            c.save(); c.translate((1 - ease(pi)) * 60, 0)
            c.arc(150, yy + 30, 30, 0, 2 * math.pi); c.set_source_rgba(*SKY, pi); c.fill()
            c.set_source_rgba(1, 1, 1, pi); c.set_line_width(7); c.move_to(136, yy + 30); c.line_to(147, yy + 42); c.line_to(166, yy + 18); c.stroke()
            font(c, 44); c.set_source_rgba(1, 1, 1, pi); c.move_to(210, yy + 46); c.show_text(it)
            c.restore()
    elif kind == 'logo':
        icon = image(os.path.join(HERE, 'assets', 'kyro-icon.png'))
        s = 0.5 * k
        c.save(); c.translate(W / 2, 640); c.scale(s, s); c.set_source_surface(icon, -256, -256); c.paint(); c.restore()
        text_center(c, ov.get('text', 'Make your own Discord bot'), W / 2, 960, 74, WHITE, stroke=(0, 0, 0), maxw=920)
        rrect(c, W / 2 - 330, 1080, 660, 120, 60); c.set_source_rgb(*SKY); c.fill()
        text_center(c, ov.get('url', 'kyrohosting.xyz'), W / 2, 1162, 58)
        font(c, 34, False); c.set_source_rgba(1, 1, 1, 0.75)
        sub = ov.get('sub', 'Free to start · no code')
        c.move_to(W / 2 - text_w(c, sub) / 2, 1280); c.show_text(sub)


def hook_banner(c, s: str, p: float):
    """the first-seconds hook at the top of the frame"""
    if not s:
        return
    a = min(1, p * 4)
    c.save(); c.translate(0, (1 - ease(min(1, p * 4))) * -120)
    font(c, 66)
    lines = wrap(c, s, 920)
    h = 70 + 80 * len(lines)
    rrect(c, 50, 150, W - 100, h, 34); c.set_source_rgba(1, 1, 1, 0.96 * a); c.fill()
    for i, ln in enumerate(lines):
        c.set_source_rgba(*NAVY, a); c.move_to(W / 2 - text_w(c, ln) / 2, 150 + 95 + i * 80); c.show_text(ln)
    c.restore()


def captions(c, words: list[str], active: int, speaker_color=SKY_L):
    """burned-in captions: short chunks, the spoken word highlighted"""
    if not words:
        return
    chunk = 4
    start = (active // chunk) * chunk
    group = words[start:start + chunk]
    font(c, 76)
    full = ' '.join(group)
    while text_w(c, full) > 980 and len(group) > 1:
        group = group[:-1]
        full = ' '.join(group)
    x = W / 2 - text_w(c, full) / 2
    y = 1560
    for i, w in enumerate(group):
        on = start + i == active
        wd = w + (' ' if i < len(group) - 1 else '')
        c.move_to(x, y); c.text_path(wd)
        c.set_source_rgb(0, 0, 0); c.set_line_width(14); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
        c.move_to(x, y); c.set_source_rgb(*(speaker_color if on else WHITE)); c.show_text(wd)
        x += text_w(c, wd)
