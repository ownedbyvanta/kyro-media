"""Style 10: green-phosphor CRT terminal. Hook: developer POV pain ('three weekends coding a ticket bot').
Everything, the dashboard included, is drawn as terminal text (mock UI, labelled). Topic: modules + blocks or code, hosted for you."""
import math
from core import *

G, DIM, RED, MONO = '#33ff66', '#14702e', '#ff4d4d', 'DejaVu Sans Mono'
V = 'am_adam'
tl = Timeline()
tl.wait(0.1)
tl.say("POV: you spent three weekends coding a ticket bot.", V, 1.06, gap=0.2); tl.mark('works')
tl.say("It works. Until your laptop goes to sleep.", V, 1.04, gap=0.15); tl.mark('off'); tl.sfx('error')
tl.wait(0.5); tl.mark('toggle')
tl.say("Meanwhile, tickets is just... a toggle.", V, 1.02, gap=0.2); tl.mark('code'); tl.sfx('blip')
tl.say("Want custom logic? Write it in code, or snap blocks. Same script.", V, 1.08, gap=0.25); tl.mark('host')
tl.say("We host it. You keep your weekends.", V, 1.02, gap=0.25); tl.mark('cta'); tl.sfx('logo', at=tl.t + 0.2)
tl.say("Kyro hosting dot X Y Z. Free to start.", V, 1.02, gap=0.2)
DUR = tl.t + 1.5; M = tl.marks
for i in range(10): tl.sfx('type', at=0.3 + i * 0.25, gain=0.45)

CODE = ["const { Client } = require('discord.js');", "client.on('interactionCreate', async (i) => {", "  if (i.customId === 'open_ticket') {",
        "    const ch = await i.guild.channels.create({", "      name: `ticket-${i.user.username}`,", "      permissionOverwrites: [ /* 40 lines */ ],",
        "    });", "    await ch.send({ embeds: [ticketEmbed] });", "  }", "});", "// TODO: transcripts", "// TODO: close button", "// TODO: why is this 600 lines"]

def term_line(c, s, x, y, size=40, col=G, a=1.0):
    text(c, s, x, y, size, col, MONO, False, align='left', alpha=a)

def frame(c, title):
    c.set_source_rgba(*hexrgb(G), 0.6); c.set_line_width(3); rrect(c, 50, 300, 980, 1180, 18); c.stroke()
    c.move_to(50, 370); c.line_to(1030, 370); c.stroke()
    term_line(c, title, 90, 350, 32, G, 0.85)

def draw(c, t):
    c.set_source_rgb(*hexrgb('#020a04')); c.paint()
    if t < M['off'] + 0.4:
        frame(c, '~/ticket-bot  (weekend 3)')
        n = int(clamp((t - 0.2) / 2.6) * len(CODE)) + 1
        for i, l in enumerate(CODE[:n]):
            term_line(c, l[:34] + ('…' if len(l) > 34 else ''), 90, 440 + i * 58, 38, G if not l.startswith('//') else DIM)
        if t >= M['works']:
            term_line(c, '$ node index.js', 90, 440 + 13 * 58 + 20, 40)
            term_line(c, '✓ bot online', 90, 440 + 14 * 58 + 20, 40, G)
        if t >= M['off'] - 0.4:
            a = prog(t, M['off'] - 0.4, 0.2)
            c.set_source_rgba(0.02, 0.04, 0.02, 0.9 * a); rrect(c, 55, 375, 970, 1100, 16); c.fill()
            text(c, '[ laptop lid closed ]', W / 2, 800, 52, DIM, MONO, False, alpha=a)
            text(c, '✗ bot offline', W / 2, 920, 84, RED, MONO, False, alpha=a * (0.6 + 0.4 * math.sin(t * 14)))
    elif t < M['code']:
        frame(c, 'dashboard  (mock-up, in green for drama)')
        term_line(c, 'MODULES', 90, 470, 46)
        on = t >= M['toggle'] + 1.6
        rows = [('Tickets', on), ('Moderation', True), ('Anti-nuke', True), ('Levels', False), ('Giveaways', False)]
        for i, (name, st) in enumerate(rows):
            y = 590 + i * 120; hi = i == 0
            if hi: c.set_source_rgba(*hexrgb(G), 0.12 + 0.1 * math.sin(t * 8)); c.rectangle(80, y - 62, 920, 96); c.fill()
            term_line(c, f"[{'x' if st else ' '}] {name}", 110, y, 54, G if st else DIM)
        if on: term_line(c, '> tickets enabled. panel ready.', 110, 1270, 40)
    elif t < M['host']:
        frame(c, 'script: /reward  (blocks | code)')
        split = ease_io(prog(t, M['code'] + 1.2, 0.6))
        term_line(c, '┌ BLOCKS ────────────┐', 90, 480, 40)
        for i, s in enumerate(['│ when /reward used  │', '│ give 100 coins     │', '│ reply "Enjoy!"     │']):
            term_line(c, s, 90, 560 + i * 70, 40, G, 1 - 0.6 * split)
        term_line(c, '└────────────────────┘', 90, 770, 40)
        term_line(c, '⇅  same script', 330, 880, 44, G, split)
        for i, s in enumerate(['on /reward {', '  give(user, 100)', '  reply("Enjoy!")', '}']):
            term_line(c, s, 90, 980 + i * 70, 44, G, split)
    else:
        frame(c, 'status')
        term_line(c, '$ uptime', 90, 470, 44)
        term_line(c, 'hosted for you. no laptop required.', 90, 550, 40)
        term_line(c, '$ weekends --restore', 90, 680, 44)
        term_line(c, '✓ 3 weekends restored', 90, 760, 40)
        if t >= M['cta']:
            k = back(prog(t, M['cta'], 0.4)); c.save(); c.translate(W / 2, 1050); c.scale(k, k)
            text(c, 'kyrohosting.xyz', 0, 0, 92, G, MONO); text(c, 'free plan · $5 credit on sign-up', 0, 80, 36, G, MONO, False); c.restore()
    if int(t * 2.4) % 2 == 0:  # blinking cursor block
        c.set_source_rgb(*hexrgb(G)); c.rectangle(920, 1420, 26, 40); c.fill()
    # hook card, readable muted
    if t < 2.6:
        c.set_source_rgba(0, 0, 0, 0.75); c.rectangle(0, 150, W, 140); c.fill()
        text(c, 'POV: 3 weekends on a ticket bot', W / 2, 245, 56, '#ffffff')
    if t < M['cta']:
        captions(c, tl, t, y=1580, size=56, family=MONO, color='#d1fae5', hi=G, stroke='#000000', per=4, pop=False)
    # CRT: scanlines + rolling band + flicker
    c.set_source_rgba(0, 0, 0, 0.22)
    for y in range(0, H, 5): c.rectangle(0, y, W, 2)
    c.fill()
    by = (t * 300) % (H + 300) - 150; g = cairo.LinearGradient(0, by - 150, 0, by + 150)
    g.add_color_stop_rgba(0, 1, 1, 1, 0); g.add_color_stop_rgba(0.5, 0.6, 1, 0.7, 0.05); g.add_color_stop_rgba(1, 1, 1, 1, 0); c.set_source(g); c.rectangle(0, by - 150, W, 300); c.fill()
    v = cairo.RadialGradient(W / 2, H / 2, 500, W / 2, H / 2, 1150); v.add_color_stop_rgba(0, 0, 0, 0, 0); v.add_color_stop_rgba(1, 0, 0, 0, 0.7); c.set_source(v); c.paint()

AUDIO = mixdown(tl, DUR, music('dark', DUR, bpm=100), 0.55)
if __name__ == '__main__':
    import sys
    render(draw, DUR, sys.argv[1], AUDIO, post=lambda b, t: glow(b, 0.8, 18))
    print(round(DUR, 2))
