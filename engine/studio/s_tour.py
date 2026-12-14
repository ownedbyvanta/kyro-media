"""Style 6: dashboard speed tour with a live countdown, built from big animated mock UI panels
(readable on a phone, unlike cropped screenshots). Whip-pan cuts on the beat.
Hook: challenge/timer ('the whole dashboard in 15 seconds'). Topic: what you actually get."""
import math
from core import *

BPM = 140; B = 60 / BPM; SLOT = 6 * B
BG, CARD, LINE, MUTED, SKY, GREEN = '#05070d', '#111827', '#1f2937', '#94a3b8', '#38bdf8', '#22c55e'
LINES = ["Your bot. Online.", "Every module, one toggle.", "Your name. Your face.", "Blocks, or code. Your call.",
         "Watch it get used.", "Templates, ready to go."]
LABELS = ['your bot, live', '450+ commands', 'your brand', 'blocks or code', 'live analytics', 'templates + packs']

tl = Timeline()
tl.wait(0.1)
tl.say("The whole dashboard. Fifteen seconds. Go.", 'af_heart', 1.1, gap=0.1)
T0 = max(tl.t, 4 * B * math.ceil(tl.t / (4 * B)))
for i, line in enumerate(LINES):
    tl.sfx('whoosh', at=T0 + i * SLOT - 0.12, gain=0.7)
    tl.say(line, 'af_heart', 1.12, at=T0 + i * SLOT + 0.15)
TEND = T0 + len(LINES) * SLOT
tl.sfx('ding', at=TEND); tl.sfx('logo', at=TEND + 0.3)
tl.say("Free to start. Kyro hosting dot X Y Z.", 'af_heart', 1.05, at=TEND + 0.35)
DUR = tl.t + 1.4
for i in range(5): tl.sfx('pop', at=T0 + SLOT + 0.5 + i * 0.32, gain=0.5)

def card(c, x, y, w, h, r=36, col=CARD):
    c.set_source_rgb(*hexrgb(col)); rrect(c, x, y, w, h, r); c.fill()

def toggle(c, x, y, on):
    k = ease_out(on)
    c.set_source_rgb(*[lerp(a, b, k) for a, b in zip(hexrgb('#374151'), hexrgb(GREEN))]); rrect(c, x, y, 120, 64, 32); c.fill()
    c.set_source_rgb(1, 1, 1); c.arc(x + 32 + 56 * k, y + 32, 25, 0, 7); c.fill()

def p_bot(c, k):
    card(c, 80, 520, 920, 760)
    g = cairo.LinearGradient(80, 520, 1000, 760); g.add_color_stop_rgb(0, *hexrgb('#0ea5e9')); g.add_color_stop_rgb(1, *hexrgb('#6366f1'))
    c.set_source(g); rrect(c, 80, 520, 920, 260, 36); c.fill()
    s = back(prog(k, 0.05, 0.25))
    c.save(); c.translate(250, 790); c.scale(s, s)
    c.set_source_rgb(*hexrgb(BG)); c.arc(0, 0, 118, 0, 7); c.fill(); c.set_source_rgb(*hexrgb('#f97316')); c.arc(0, 0, 100, 0, 7); c.fill()
    text(c, 'C', 0, 38, 110, '#ffffff'); c.restore()
    text(c, 'CRUMBS', 390, 900, 78, '#ffffff', align='left')
    if k > 0.3:
        a = prog(k, 0.3, 0.1); c.set_source_rgba(*hexrgb(GREEN), a); rrect(c, 390, 935, 200, 60, 30); c.fill()
        text(c, '● Online', 490, 978, 34, '#052e16', alpha=a)
    text(c, 'your bot · your server', 140, 1100, 40, MUTED, bold=False, align='left')
    pk = back(prog(k, 0.5, 0.2)); c.save(); c.translate(540, 1185); c.scale(pk, pk)
    c.set_source_rgb(*hexrgb(SKY)); rrect(c, -380, -55, 760, 110, 55); c.fill(); text(c, 'Invite to server', 0, 18, 48, BG); c.restore()

def p_toggles(c, k):
    card(c, 80, 470, 920, 860)
    text(c, 'Modules', 140, 570, 56, '#ffffff', align='left')
    for i, m in enumerate(['Moderation', 'Anti-nuke', 'Tickets', 'Levels', 'Giveaways']):
        y = 640 + i * 132
        c.set_source_rgb(*hexrgb(LINE)); rrect(c, 120, y, 840, 112, 24); c.fill()
        text(c, m, 160, y + 72, 48, '#ffffff', align='left')
        toggle(c, 810, y + 24, prog(k, 0.2 + i * 0.09, 0.08))

def p_brand(c, k):
    card(c, 80, 450, 920, 900)
    text(c, 'Bot name', 140, 545, 38, MUTED, bold=False, align='left')
    c.set_source_rgb(*hexrgb(LINE)); rrect(c, 130, 570, 820, 110, 22); c.fill()
    name = 'CRUMBS'[:int(clamp(k / 0.35) * 6)]
    text(c, name + ('|' if k < 0.4 and int(k * 40) % 2 else ''), 170, 645, 56, '#ffffff', align='left')
    text(c, 'Avatar', 140, 765, 38, MUTED, bold=False, align='left')
    cols = ['#ef4444', '#f97316', '#eab308', '#22c55e', '#38bdf8', '#a855f7']
    pick = 1 if k > 0.55 else int(k * 20) % 6
    for i, col in enumerate(cols):
        c.set_source_rgb(*hexrgb(col)); c.arc(185 + i * 125, 840, 48, 0, 7); c.fill()
        if i == pick: c.set_source_rgb(1, 1, 1); c.set_line_width(8); c.arc(185 + i * 125, 840, 58, 0, 7); c.stroke()
    c.set_source_rgb(*hexrgb('#0b1220')); rrect(c, 130, 950, 820, 330, 26); c.fill()
    text(c, 'live preview', 170, 1005, 30, MUTED, bold=False, align='left')
    c.set_source_rgb(*hexrgb(cols[pick])); c.arc(215, 1105, 52, 0, 7); c.fill(); text(c, (name or ' ')[0], 215, 1125, 56, '#ffffff')
    text(c, name or '...', 295, 1090, 46, '#ffffff', align='left')
    font(c, 46); bx = 295 + tw(c, name or '...') + 18
    c.set_source_rgb(*hexrgb('#5865f2')); rrect(c, bx, 1052, 90, 44, 10); c.fill(); text(c, 'BOT', bx + 45, 1085, 28, '#ffffff')
    text(c, 'Welcome to the server!', 295, 1160, 42, '#e5e7eb', bold=False, align='left')

def p_blocks(c, k):
    card(c, 80, 450, 920, 900)
    code = k > 0.55
    c.set_source_rgb(*hexrgb(LINE)); rrect(c, 300, 490, 480, 90, 45); c.fill()
    c.set_source_rgb(*hexrgb(SKY)); rrect(c, 300 + (240 if code else 0), 490, 240, 90, 45); c.fill()
    text(c, 'Blocks', 420, 550, 40, BG if not code else '#ffffff'); text(c, 'Code', 660, 550, 40, BG if code else '#ffffff')
    if not code:
        blocks = [('when /reward is used', '#f59e0b'), ('give 100 coins', '#22c55e'), ('reply "Enjoy!"', '#a855f7')]
        for i, (s, col) in enumerate(blocks):
            kk = back(prog(k, 0.05 + i * 0.1, 0.12)); y = 680 + i * 170
            c.save(); c.translate(540, y); c.scale(kk, kk)
            c.set_source_rgb(*hexrgb(col)); rrect(c, -380, -60, 760, 130, 26); c.fill()
            c.rectangle(-300, 62, 80, 22); c.fill()
            text(c, s, 0, 22, 50, '#ffffff'); c.restore()
    else:
        lines = [('if', 'command == "/reward"', '#f472b6'), ('  give', 'user 100 coins', '#4ade80'), ('  reply', '"Enjoy!"', '#c4b5fd')]
        for i, (a, b, col) in enumerate(lines):
            kk = prog(k, 0.58 + i * 0.07, 0.08); y = 720 + i * 150
            text(c, a, 150, y, 54, col, 'DejaVu Sans Mono', alpha=kk, align='left'); font(c, 54, 'DejaVu Sans Mono')
            text(c, b, 150 + tw(c, a + ' '), y, 54, '#e5e7eb', 'DejaVu Sans Mono', alpha=kk, align='left')

def p_chart(c, k):
    card(c, 80, 470, 920, 860)
    text(c, 'Commands run', 140, 570, 52, '#ffffff', align='left'); text(c, 'this week', 140, 625, 36, MUTED, bold=False, align='left')
    pts = [0.2, 0.35, 0.3, 0.55, 0.5, 0.75, 0.9]
    x0, y0, w, h = 140, 1250, 800, 520
    n = clamp(k / 0.7) * 6; i_ = int(n); fr = n - i_
    def path():
        c.move_to(x0, y0 - h * pts[0])
        for i in range(1, i_ + 1): c.line_to(x0 + w * i / 6, y0 - h * pts[i])
        if i_ < 6: c.line_to(x0 + w * n / 6, y0 - h * lerp(pts[i_], pts[i_ + 1], fr))
    path(); c.line_to(x0 + w * n / 6, y0); c.line_to(x0, y0); c.close_path(); c.set_source_rgba(*hexrgb(SKY), 0.25); c.fill()
    path(); c.set_source_rgb(*hexrgb(SKY)); c.set_line_width(10); c.stroke()
    for i, d in enumerate('MTWTFSS'): text(c, d, x0 + w * i / 6, y0 + 55, 34, MUTED, bold=False)
    text(c, 'illustration', 940, 570, 26, '#475569', bold=False, align='right')

def p_templates(c, k):
    items = [('Neon Arcade', '#a855f7', '#ec4899'), ('Cozy Study Hall', '#f59e0b', '#ef4444'), ('Coin Duel', '#0ea5e9', '#6366f1'), ('Winter Wonderland', '#38bdf8', '#0f766e')]
    for i, (name, a, b) in enumerate(items):
        kk = back(prog(k, 0.05 + i * 0.1, 0.15)); x, y = 80 + (i % 2) * 470, 480 + (i // 2) * 440
        c.save(); c.translate(x + 215, y + 200); c.scale(kk, kk); c.translate(-215, -200)
        card(c, 0, 0, 430, 400, 30)
        g = cairo.LinearGradient(0, 0, 430, 250); g.add_color_stop_rgb(0, *hexrgb(a)); g.add_color_stop_rgb(1, *hexrgb(b)); c.set_source(g); rrect(c, 0, 0, 430, 250, 30); c.fill()
        font(c, 40); lines = wrap(c, name, 380)
        for j, l in enumerate(lines): text(c, l, 30, 310 + j * 48, 40, '#ffffff', align='left')
        c.restore()

PANELS = [p_bot, p_toggles, p_brand, p_blocks, p_chart, p_templates]

def draw(c, t):
    c.set_source_rgb(*hexrgb(BG)); c.paint()
    flash = math.exp(-((t / B) % 1) * 8)
    if t < T0:
        k = back(prog(t, 0, 0.4)); c.save(); c.translate(W / 2, 900); c.scale(k, k)
        text(c, f'{TEND - T0:4.1f}', 0, 80, 300, '#ffffff', 'Anton', False); c.restore()
        text(c, 'the whole dashboard', W / 2, 1180, 70, SKY); text(c, 'go.', W / 2, 1280, 70, '#ffffff')
    elif t < TEND:
        i = min(5, int((t - T0) / SLOT)); k = (t - T0 - i * SLOT) / SLOT
        dx = 1000 * (1 - ease_out(clamp(k / 0.1)))
        c.save(); c.translate(dx, 0); PANELS[i](c, k); c.restore()
        left = max(0.0, TEND - t)
        text(c, f'{left:4.1f}', W / 2, 330, 170, '#f87171' if left < 3 else '#ffffff', 'Anton', False)
        c.set_source_rgba(*hexrgb(SKY), 0.9); c.rectangle(90, 365, (W - 180) * (left / (TEND - T0)), 10); c.fill()
        text(c, f'{i + 1}/6', 90, 240, 40, '#64748b', align='left')
        kk = back(prog(k, 0.1, 0.12)); c.save(); c.translate(W / 2, 1500); c.scale(kk, kk)
        font(c, 62); w = tw(c, LABELS[i]) + 70
        c.set_source_rgb(*hexrgb(SKY)); rrect(c, -w / 2, -64, w, 92, 46); c.fill(); text(c, LABELS[i], 0, 0, 62, BG); c.restore()
    else:
        k = back(prog(t, TEND, 0.5))
        text(c, '0.0', W / 2, 330, 170, '#4ade80', 'Anton', False)
        c.save(); c.translate(W / 2, 900); c.scale(k, k)
        text(c, 'your turn.', 0, -60, 110, '#ffffff'); text(c, 'kyrohosting.xyz', 0, 70, 100, SKY)
        text(c, 'free plan · $5 credit on sign-up', 0, 150, 40, '#cbd5e1', bold=False); c.restore()
    c.set_source_rgba(1, 1, 1, 0.04 * flash); c.paint()

AUDIO = mixdown(tl, DUR, music('trap', DUR, bpm=BPM), 0.6)
if __name__ == '__main__':
    import sys
    render(draw, DUR, sys.argv[1], AUDIO)
    print(round(DUR, 2))
