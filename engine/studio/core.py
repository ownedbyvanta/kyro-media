"""
Studio core: shared machinery for the hand-styled Kyro ads (one module per visual style).

A style module builds a Timeline (voice lines, sound effects, music) and a draw(c, t) function;
render() draws every frame with cairo, streams raw frames into ffmpeg and muxes the mastered audio.
"""
from __future__ import annotations
import math, os, subprocess, sys, random
import numpy as np
import cairocffi as cairo
from scipy import signal

HERE = os.path.dirname(os.path.abspath(__file__))
ENGINE = os.path.dirname(HERE)
sys.path.insert(0, ENGINE)
import audio  # noqa: E402  (kokoro model loader, resample, base sfx)

W, H, FPS, SR = 1080, 1920, 30, 44100
SAFE_TOP, SAFE_BOTTOM, SAFE_RIGHT = 160, 1560, 960   # keep text clear of TikTok/Reels buttons

# ---------------------------------------------------------------- maths
def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def lerp(a, b, k): return a + (b - a) * k
def prog(t, t0, dur): return clamp((t - t0) / dur) if dur > 0 else float(t >= t0)
def ease_out(k): return 1 - (1 - k) ** 3
def ease_in(k): return k ** 3
def ease_io(k): return 4 * k ** 3 if k < 0.5 else 1 - (-2 * k + 2) ** 3 / 2
def back(k, s=1.70158): k -= 1; return k * k * ((s + 1) * k + s) + 1
def elastic(k):
    if k <= 0 or k >= 1: return k
    return 2 ** (-10 * k) * math.sin((k * 10 - 0.75) * (2 * math.pi) / 3) + 1
def hexrgb(h, a=None):
    h = h.lstrip('#'); r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
    return (r, g, b) if a is None else (r, g, b, a)

# ---------------------------------------------------------------- drawing helpers
def font(c, size, family='Inter', bold=True):
    c.select_font_face(family, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    c.set_font_size(size)

def tw(c, s): return c.text_extents(s)[4]

def text(c, s, x, y, size, color='#ffffff', family='Inter', bold=True, align='center', alpha=1.0):
    font(c, size, family, bold)
    w = tw(c, s)
    x0 = x - w / 2 if align == 'center' else (x - w if align == 'right' else x)
    c.set_source_rgba(*hexrgb(color), alpha); c.move_to(x0, y); c.show_text(s); c.new_path()
    return w

def wrap(c, s, maxw):
    words, lines, cur = s.split(), [], ''
    for w in words:
        trial = (cur + ' ' + w).strip()
        if tw(c, trial) <= maxw or not cur: cur = trial
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def rrect(c, x, y, w, h, r):
    r = min(r, w / 2, h / 2)
    c.new_sub_path()
    c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 3 * math.pi / 2)
    c.close_path()

def load_png(path):
    return cairo.ImageSurface.create_from_png(path)

# ---------------------------------------------------------------- voice
def _master_voice(x):
    """make Kokoro sound less 'straight out of the model': clean lows, gentle compression,
    a little presence and a small room so it doesn't sound pasted on"""
    b, a = signal.butter(2, 90 / (SR / 2), 'high'); x = signal.lfilter(b, a, x)
    # presence lift around 3.2 kHz (peaking EQ, +2.5 dB)
    f0, g, q = 3200, 10 ** (2.5 / 40), 1.0
    w0 = 2 * math.pi * f0 / SR; al = math.sin(w0) / (2 * q)
    bb = [1 + al * g, -2 * math.cos(w0), 1 - al * g]; aa = [1 + al / g, -2 * math.cos(w0), 1 - al / g]
    x = signal.lfilter(bb, aa, x)
    # soft compression via smoothed envelope
    env = np.abs(x); env = signal.lfilter([0.002], [1, -0.998], env) + 1e-4
    gain = np.minimum(1.0, (0.18 / env) ** 0.45); x = x * gain
    # tiny room: 3 early reflections + short diffuse tail
    room = np.zeros(int(SR * 0.35)); rng = np.random.default_rng(7)
    for d, v in ((0.011, 0.18), (0.019, 0.12), (0.027, 0.08)): room[int(d * SR)] = v
    tail = rng.standard_normal(len(room)) * np.exp(-np.arange(len(room)) / (SR * 0.06)) * 0.012
    room += tail; room[0] = 1.0
    x = signal.fftconvolve(x, room)[:len(x) + int(SR * 0.12)]
    return (x / (np.max(np.abs(x)) or 1) * 0.9).astype(np.float32)

def synth(text_, voice='af_heart', speed=1.0):
    import hashlib
    key = hashlib.sha1(f'{text_}|{voice}|{speed}|m1'.encode()).hexdigest()[:16]
    cache = os.path.join(ENGINE, '..', 'out', 'vo-cache'); os.makedirs(cache, exist_ok=True)
    f = os.path.join(cache, key + '.npy')
    if os.path.exists(f): return np.load(f)
    x = _synth(text_, voice, speed); np.save(f, x); return x

def _synth(text_, voice, speed):
    name = voice
    lang = 'en-gb' if name.startswith('b') else 'en-us'
    samples, sr = audio._model().create(text_, voice=name, speed=speed, lang=lang)
    x = audio.resample(np.asarray(samples, dtype=np.float32), sr)
    idx = np.where(np.abs(x) > 0.01)[0]
    if len(idx): x = x[max(0, idx[0] - 600): idx[-1] + 1800]
    return _master_voice(x)

def word_times(text_, t0, dur):
    """estimate each word's timing from its share of the characters (good enough for captions)"""
    words = text_.split(); wts = [len(w) + 2 for w in words]; tot = sum(wts); out, t = [], t0
    for w, k in zip(words, wts):
        d = dur * k / tot; out.append((w, t, t + d)); t += d
    return out

# ---------------------------------------------------------------- timeline
class Timeline:
    def __init__(self):
        self.t = 0.0; self.lines = []; self.fx = []; self.marks = {}; self.music = None
    def say(self, text_, voice='af_heart', speed=1.0, who=None, gap=0.12, at=None, caption=True):
        if at is not None: self.t = at
        x = synth(text_, voice, speed); d = len(x) / SR
        ln = {'t': self.t, 'dur': d, 'text': text_, 'who': who, 'audio': x, 'caption': caption,
              'words': word_times(text_, self.t + 0.04, d - 0.18)}
        self.lines.append(ln); self.t += d + gap
        return ln
    def say_file(self, path, words_json=None, who=None, gap=0.12, at=None, caption=True, gain=1.0):
        """place a recorded voice take (e.g. an ElevenLabs mp3) instead of a Kokoro line.
        words_json: list of {"text", "start", "end"} in seconds from the start of the take; audio tags like [pause] are skipped."""
        import json
        if at is not None: self.t = at
        raw = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', path, '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'],
                             check=True, capture_output=True).stdout
        x = np.frombuffer(raw, dtype=np.float32).copy() * gain; d = len(x) / SR
        if words_json:
            ws = [w for w in json.load(open(words_json)) if w.get('text', '').strip() and not w['text'].strip().startswith('[')]
            words = [(w['text'].strip(), self.t + float(w['start']), self.t + float(w['end'])) for w in ws]
            text_ = ' '.join(w for w, _, _ in words)
        else:
            text_ = ''; words = []
        ln = {'t': self.t, 'dur': d, 'text': text_, 'who': who, 'audio': x, 'caption': caption and bool(words), 'words': words}
        self.lines.append(ln); self.t += d + gap
        return ln
    def wait(self, s): self.t += s
    def mark(self, name): self.marks[name] = self.t; return self.t
    def sfx(self, kind, at=None, gain=1.0): self.fx.append((self.t if at is None else at, kind, gain))
    def line_at(self, t):
        for ln in self.lines:
            if ln['t'] <= t < ln['t'] + ln['dur'] + 0.1: return ln
        return None
    def talk(self, t, who=None):
        """mouth/visual level 0..1 for the speaker at time t"""
        ln = self.line_at(t)
        if not ln or (who and ln['who'] != who): return 0.0
        i = int((t - ln['t']) * SR); a = ln['audio'][max(0, i - 700): i + 700]
        return float(min(1, np.sqrt(np.mean(a ** 2)) * 4)) if len(a) else 0.0

# ---------------------------------------------------------------- captions
def captions(c, tl, t, y=1330, size=78, family='Inter', color='#ffffff', hi='#38bdf8', box=None,
             stroke='#000000', per=3, upper=False, pop=True, max_w=880):
    ln = tl.line_at(t)
    if not ln or not ln['caption']: return
    ws = ln['words']; cur = 0
    for i, (_, a, b) in enumerate(ws):
        if t >= a: cur = i
    s = (cur // per) * per; chunk = ws[s:s + per]
    words = [w.upper() if upper else w for w, _, _ in chunk]
    font(c, size, family)
    total = sum(tw(c, w + ' ') for w in words) - tw(c, ' ')
    scale = min(1.0, max_w / max(total, 1))
    x = W / 2 - total * scale / 2
    k = prog(t, chunk[0][1], 0.12)
    c.save(); c.translate(W / 2, y); sc = (0.85 + 0.15 * back(k)) if pop else 1
    c.scale(sc * scale, sc * scale); c.translate(-W / 2 / 1, -y)
    x = W / 2 - total / 2
    if box:
        c.set_source_rgba(*hexrgb(box[0], box[1])); rrect(c, x - 28, y - size * 0.95, total + 56, size * 1.35, 22); c.fill()
    for j, w in enumerate(words):
        active = (s + j) == cur
        c.move_to(x, y); c.text_path(w)
        if stroke:
            c.set_source_rgb(*hexrgb(stroke)); c.set_line_width(size * 0.16); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke_preserve()
        c.set_source_rgb(*hexrgb(hi if active else color)); c.fill()
        x += tw(c, w + ' ')
    c.restore()

# ---------------------------------------------------------------- music + sfx
def _env(n, a=0.005, r=0.2):
    t = np.arange(n) / SR; return np.minimum(1, t / max(a, 1e-4)) * np.exp(-t / max(r, 1e-4))
def note(m): return 440 * 2 ** ((m - 69) / 12)

def osc(kind, f, n, phase=0.0):
    t = np.arange(n) / SR; p = (f * t + phase) % 1
    if kind == 'sine': return np.sin(2 * np.pi * p)
    if kind == 'square': return np.where(p < 0.5, 1.0, -1.0)
    if kind == 'pulse': return np.where(p < 0.25, 1.0, -1.0)
    if kind == 'tri': return 4 * np.abs(p - 0.5) - 1
    if kind == 'saw': return 2 * p - 1
    raise ValueError(kind)

def place(buf, x, t, g=1.0):
    i = int(t * SR)
    if i >= len(buf) or i + len(x) <= 0: return
    j = min(len(buf), i + len(x)); buf[max(0, i):j] += x[max(0, -i):j - i] * g

def kick(n=None):
    n = n or int(SR * 0.4); t = np.arange(n) / SR
    f = 50 + 110 * np.exp(-t * 30); return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 9)
def snare():
    n = int(SR * 0.25); t = np.arange(n) / SR; rng = np.random.default_rng(3)
    return (rng.standard_normal(n) * 0.6 * np.exp(-t * 22) + np.sin(2 * np.pi * 190 * t) * np.exp(-t * 30) * 0.5)
def hat(open_=False):
    n = int(SR * (0.25 if open_ else 0.06)); rng = np.random.default_rng(5)
    x = rng.standard_normal(n); b, a = signal.butter(2, 7000 / (SR / 2), 'high')
    return signal.lfilter(b, a, x) * np.exp(-np.arange(n) / SR * (12 if open_ else 60)) * 0.5

def lowpass(x, f):
    b, a = signal.butter(2, min(f, SR / 2 - 100) / (SR / 2)); return signal.lfilter(b, a, x)

def music(style, dur, bpm=None, drop=None):
    """synthesized beds; every sound is generated here, so licences are never an issue"""
    n = int(dur * SR) + SR; out = np.zeros(n); beat = 60 / (bpm or 100)
    rng = np.random.default_rng(11)
    if style == 'synthwave':
        prog_ = [(57, [57, 60, 64]), (53, [53, 57, 60]), (48, [48, 52, 55]), (55, [55, 59, 62])]  # Am F C G
        bars = int(dur / (beat * 4)) + 2
        for b_ in range(bars):
            root, ch = prog_[b_ % 4]; t0 = b_ * beat * 4; L = int(beat * 4 * SR)
            pad = sum(osc('saw', note(m), L) + osc('saw', note(m) * 1.004, L) for m in ch)
            place(out, lowpass(pad, 1400) * _env(L, 0.3, 3) * 0.05, t0)
            for s in range(8):  # driving eighth-note bass
                L2 = int(beat / 2 * SR); place(out, lowpass(osc('saw', note(root - 12), L2), 600) * _env(L2, 0.003, 0.15) * 0.22, t0 + s * beat / 2)
            for s in range(16):  # arp
                m = ch[s % 3] + 12 * (1 + (s // 8) % 2); L3 = int(beat / 4 * SR)
                place(out, lowpass(osc('square', note(m), L3), 3000) * _env(L3, 0.002, 0.08) * 0.05, t0 + s * beat / 4)
            for s in range(4):
                place(out, kick() * 0.7, t0 + s * beat)
                if s % 2: place(out, snare() * 0.35, t0 + s * beat)
    elif style == 'chip':
        mel = [72, 76, 79, 84, 79, 76, 74, 77, 81, 86, 81, 77, 71, 74, 79, 83]
        bass = [48, 48, 45, 45, 41, 41, 43, 43]
        steps = int(dur / (beat / 2)) + 4
        for s in range(steps):
            t0 = s * beat / 2; L = int(beat / 2 * SR)
            place(out, osc('pulse', note(mel[s % 16]), L) * _env(L, 0.001, 0.12) * 0.07, t0)
            place(out, osc('tri', note(bass[(s // 2) % 8] - 12), L) * _env(L, 0.001, 0.3) * 0.25, t0)
            if s % 2 == 0: place(out, hat() * 0.5, t0)
            if s % 4 == 0: place(out, kick() * 0.5, t0)
    elif style == 'lofi':
        chords = [[62, 65, 69, 72], [60, 64, 67, 71], [57, 60, 64, 67], [55, 59, 62, 65]]
        bars = int(dur / (beat * 4)) + 2
        for b_ in range(bars):
            t0 = b_ * beat * 4; L = int(beat * 4 * SR); ch = chords[b_ % 4]
            keys = sum(osc('sine', note(m), L) + 0.3 * osc('sine', note(m) * 2, L) for m in ch)
            trem = 1 + 0.15 * np.sin(2 * np.pi * 4.5 * np.arange(L) / SR)
            place(out, keys * trem * _env(L, 0.01, 2.2) * 0.035, t0 + 0.02)
            for s in range(4):
                sw = 0.06 if s % 2 else 0
                place(out, kick() * 0.45, t0 + s * beat) if s in (0, 2) else place(out, snare() * 0.25, t0 + s * beat)
                for h in range(2): place(out, hat() * 0.25, t0 + s * beat + h * beat / 2 + (sw if h else 0))
        out += lowpass(rng.standard_normal(n), 3000) * 0.006 * (rng.random(n) > 0.9985)  # vinyl crackle
        out += (rng.random(n) > 0.9997) * rng.standard_normal(n) * 0.15
        out = lowpass(out, 5200)
    elif style == 'cinematic':
        t = np.arange(n) / SR
        out += (osc('saw', note(33), n) + osc('saw', note(33) * 1.006, n)) * 0.03
        out = lowpass(out, 400) * np.minimum(1, t / 2)
        for k in range(int(dur / beat)):  # heartbeat-like sub pulse
            place(out, kick() * 0.35, k * beat)
    elif style == 'tension':
        t = np.arange(n) / SR
        for k in range(int(dur / (beat / 2))):  # clock tick
            place(out, hat() * (0.35 if k % 2 == 0 else 0.15), k * beat / 2)
        out += lowpass(osc('saw', note(45), n) * 0.03, 500) * (0.5 + 0.5 * np.sin(2 * np.pi * 0.25 * t))
    elif style == 'trap':  # 808 bass, rolling hats, snare on 3
        bars = int(dur / (beat * 4)) + 2; bassline = [36, 36, 39, 34]
        for b_ in range(bars):
            t0 = b_ * beat * 4
            for s in range(16):
                roll = (b_ % 2 == 1 and s >= 12)
                for r in range(3 if roll else 1): place(out, hat() * 0.35, t0 + s * beat / 4 + r * beat / 12)
            place(out, snare() * 0.6, t0 + 2 * beat)
            L = int(beat * 2 * SR); T = np.arange(L) / SR; f = note(bassline[b_ % 4])
            x808 = np.sin(2 * np.pi * np.cumsum(f * (1 + 1.5 * np.exp(-T * 30))) / SR) * np.exp(-T * 1.2)
            place(out, np.tanh(x808 * 2) * 0.5, t0); place(out, kick() * 0.6, t0); place(out, kick() * 0.4, t0 + 2.5 * beat)
            ch = [63, 67, 70] if b_ % 2 else [60, 63, 67]
            Lp = int(beat * 4 * SR); pad = sum(osc('tri', note(m), Lp) for m in ch)
            place(out, lowpass(pad, 1800) * _env(Lp, 0.2, 3) * 0.04, t0)
    elif style == 'pluck':  # bright pop plucks + claps
        prog_ = [[60, 64, 67, 72], [57, 60, 64, 69], [53, 57, 60, 65], [55, 59, 62, 67]]
        bars = int(dur / (beat * 4)) + 2
        for b_ in range(bars):
            t0 = b_ * beat * 4; ch = prog_[b_ % 4]
            for s in range(8):
                m = ch[[0, 2, 1, 3, 2, 1, 3, 2][s]] + 12; L = int(beat / 2 * SR)
                place(out, (osc('saw', note(m), L) * 0.5 + osc('square', note(m) * 1.003, L) * 0.5) * _env(L, 0.002, 0.12) * 0.07, t0 + s * beat / 2)
            for s in range(4):
                place(out, kick() * 0.55, t0 + s * beat)
                if s % 2: place(out, (snare() + hat(True) * 0.5) * 0.35, t0 + s * beat)
                place(out, hat() * 0.25, t0 + s * beat + beat / 2)
            L2 = int(beat * 4 * SR); place(out, lowpass(osc('saw', note(ch[0] - 24), L2), 300) * _env(L2, 0.01, 4) * 0.12, t0)
    elif style == 'marimba':  # bouncy, playful
        mel = [72, 76, 79, 76, 74, 77, 81, 77, 71, 74, 79, 74, 72, 76, 79, 84]
        steps = int(dur / (beat / 2)) + 4
        for s in range(steps):
            t0 = s * beat / 2; L = int(0.5 * SR); f = note(mel[s % 16]); T = np.arange(L) / SR
            place(out, (np.sin(2 * np.pi * f * T) + 0.25 * np.sin(2 * np.pi * 4 * f * T) * np.exp(-T * 40)) * np.exp(-T * 9) * 0.16, t0)
            if s % 4 == 0: place(out, np.sin(2 * np.pi * note(48 + [0, 5, 7, 5][(s // 4) % 4]) * T) * np.exp(-T * 5) * 0.25, t0)
            if s % 2 == 1: place(out, hat() * 0.2, t0)
            if s % 4 == 2: place(out, snare() * 0.18, t0)
    elif style == 'dark':  # low pulse + glassy arps for the terminal
        t = np.arange(n) / SR
        out += lowpass(osc('saw', note(38), n) + osc('saw', note(38) * 1.01, n), 250) * 0.06
        for k in range(int(dur / (beat / 4))):
            m = [62, 65, 69, 72, 69, 65][k % 6] + (12 if (k // 24) % 2 else 0); L = int(beat / 4 * SR)
            place(out, osc('sine', note(m), L) * _env(L, 0.002, 0.1) * 0.08, k * beat / 4)
        for k in range(int(dur / beat)): place(out, kick() * 0.45, k * beat)
    elif style == 'musicbox':
        mel = [79, 76, 72, 76, 79, 84, 83, 79, 77, 74, 71, 74, 77, 79, 76, 72]
        for s in range(int(dur / (beat / 2)) + 2):
            L = int(1.2 * SR); T = np.arange(L) / SR; f = note(mel[s % 16])
            place(out, (np.sin(2 * np.pi * f * T) + 0.4 * np.sin(2 * np.pi * 2.76 * f * T) * np.exp(-T * 6)) * np.exp(-T * 3) * 0.12, s * beat / 2)
    if drop is not None:  # silence before a drop, then hit
        a, b = int((drop - 0.35) * SR), int(drop * SR)
        out[a:b] *= np.linspace(1, 0, b - a); out[b:b + int(0.3 * SR)] *= np.linspace(0.2, 1, int(0.3 * SR))
    return (out / (np.max(np.abs(out)) or 1) * 0.6).astype(np.float32)

def fx(kind):
    t = lambda s: np.arange(int(SR * s)) / SR
    rng = np.random.default_rng(len(kind))
    if kind == 'impact':
        x = kick(int(SR * 0.9)) * 1.2 + lowpass(rng.standard_normal(int(SR * 0.9)), 900) * np.exp(-t(0.9) * 5) * 0.6
    elif kind == 'riser':
        T = t(1.2); x = lowpass(rng.standard_normal(len(T)), 6000) * (T / 1.2) ** 2 * 0.6 + np.sin(2 * np.pi * np.cumsum(200 + 900 * T / 1.2) / SR) * (T / 1.2) ** 2 * 0.3
    elif kind == 'ping':  # phone notification
        T = t(0.45); x = (np.sin(2 * np.pi * 1318 * T) + 0.6 * np.sin(2 * np.pi * 1975 * T)) * np.exp(-T * 9) * 0.5
    elif kind == 'glitch':
        T = t(0.25); x = np.sign(np.sin(2 * np.pi * 90 * T)) * (rng.random(len(T)) > 0.5) * 0.4
    elif kind == 'blip':  # 8-bit coin
        a, b = int(SR * 0.07), int(SR * 0.25); x = np.concatenate([osc('square', 988, a), osc('square', 1319, b) * np.exp(-np.arange(b) / SR * 10)]) * 0.18
    elif kind == 'powerup':
        T = t(0.6); f = 300 + 900 * T / 0.6 + 100 * np.sin(2 * np.pi * 20 * T); x = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * 0.15 * (1 - T / 0.6)
    elif kind == 'scribble':
        T = t(0.5); x = signal.lfilter(*signal.butter(2, [1500 / (SR / 2), 5000 / (SR / 2)], 'band'), rng.standard_normal(len(T))) * (0.5 + 0.5 * np.sin(2 * np.pi * 9 * T)) * 0.5
    elif kind == 'shield':
        T = t(1.2); x = (np.sin(2 * np.pi * 220 * T) + np.sin(2 * np.pi * 330 * T) + 0.5 * np.sin(2 * np.pi * 440 * T * (1 + 0.01 * np.sin(2 * np.pi * 6 * T)))) * np.minimum(1, T * 5) * np.exp(-T * 2) * 0.25
    elif kind == 'logo':  # Kyro sonic logo: bright rising triad + shimmer, the same at the end of every video
        parts = []
        for i, m in enumerate((76, 80, 83, 88)):
            T = t(0.9 - i * 0.12); f = note(m)
            parts.append((i * 0.09, (np.sin(2 * np.pi * f * T) + 0.35 * np.sin(2 * np.pi * 2 * f * T) + 0.12 * np.sin(2 * np.pi * 3 * f * T)) * np.exp(-T * 4) * 0.22))
        x = np.zeros(int(SR * 1.2))
        for at, y in parts: place(x, y, at)
    elif kind == 'rewind':
        T = t(1.0); x = np.sin(2 * np.pi * np.cumsum(1400 - 1100 * T) / SR) * 0.15 + lowpass(rng.standard_normal(len(T)), 2500) * 0.15
    elif kind == 'print':  # dot-matrix receipt printer: one line feed
        T = t(0.42); x = signal.lfilter(*signal.butter(2, [900 / (SR / 2), 4200 / (SR / 2)], 'band'), rng.standard_normal(len(T)))
        x = x * (np.sin(2 * np.pi * 38 * T) > -0.2) * np.minimum(1, (0.42 - T) * 12) * 0.55 + np.sin(2 * np.pi * 142 * T) * 0.05
    elif kind == 'tear':
        T = t(0.3); x = signal.lfilter(*signal.butter(2, 1800 / (SR / 2), 'high'), rng.standard_normal(len(T))) * (T / 0.3) ** 0.7 * (rng.random(len(T)) > 0.3) * 0.6
    elif kind == 'coin':
        T = t(0.5); x = (np.sin(2 * np.pi * 2093 * T) + 0.7 * np.sin(2 * np.pi * 3136 * np.maximum(0, T - 0.06)) + 0.3 * np.sin(2 * np.pi * 5274 * T)) * np.exp(-T * 11) * 0.3
    elif kind == 'cheer':  # stadium crowd swell
        T = t(2.2); x = signal.lfilter(*signal.butter(2, [450 / (SR / 2), 2400 / (SR / 2)], 'band'), rng.standard_normal(len(T)))
        x = x * np.minimum(1, T * 5) * np.minimum(1, (2.2 - T) * 0.9) * (1 + 0.25 * np.sin(2 * np.pi * 5 * T)) * 0.6
    elif kind == 'groan':  # the crowd goes "ohhh"
        T = t(1.3); f = 190 - 70 * T
        x = sum(np.sign(np.sin(2 * np.pi * np.cumsum(f * d) / SR + i)) for i, d in enumerate((0.8, 0.97, 1.0, 1.04, 1.26, 1.5)))
        x = lowpass(lowpass(x, 620), 620) * np.minimum(1, T * 9) * np.minimum(1, (1.3 - T) * 2) * 0.18
    elif kind == 'whistle':
        T = t(0.55); x = np.sin(2 * np.pi * np.cumsum(2850 + 160 * np.sign(np.sin(2 * np.pi * 28 * T))) / SR) * np.minimum(1, T * 60) * np.minimum(1, (0.55 - T) * 20) * 0.22
    else:
        x = audio.sfx(kind)
    return np.asarray(x, dtype=np.float32)

def mixdown(tl, dur, bed=None, bed_gain=0.5):
    n = int(dur * SR) + SR // 2; out = np.zeros(n); vo = np.zeros(n)
    for ln in tl.lines: place(vo, ln['audio'], ln['t'])
    for at, kind, g in tl.fx: place(out, fx(kind), at, 0.6 * g)
    if bed is not None:
        b = np.zeros(n); b[:min(n, len(bed))] = bed[:n]
        env = signal.lfilter([0.0015], [1, -0.9985], np.abs(vo)) * 6  # duck under the voice
        b *= bed_gain * (1 - np.clip(env, 0, 0.8))  # about -14 dB under speech, back up in the gaps
        fade = int(0.8 * SR); b[int(dur * SR) - fade:int(dur * SR)] *= np.linspace(1, 0, fade); b[int(dur * SR):] = 0
        out += b
    out += vo
    peak = np.max(np.abs(out)) or 1
    return np.tanh(out / peak * 1.1).astype(np.float32) * 0.92

# ---------------------------------------------------------------- render
def render(draw, dur, out_path, audio_mix, post=None):
    import soundfile as sf
    wav = out_path + '.wav'; sf.write(wav, audio_mix, SR)
    tmp = out_path[:-4] + '.part.mp4'
    cmd = ['ffmpeg', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
           '-i', wav, '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-pix_fmt', 'yuv420p',
           '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', '44100', '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart', tmp]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    n = int(round(dur * FPS))
    for i in range(n):
        c = cairo.Context(surf); c.set_antialias(cairo.ANTIALIAS_GOOD)
        c.set_source_rgb(0, 0, 0); c.paint()
        draw(c, i / FPS)
        surf.flush()
        buf = np.ndarray((H, W, 4), np.uint8, surf.get_data())
        if post: buf = post(buf, i / FPS)
        p.stdin.write(buf.tobytes())
    p.stdin.close(); rc = p.wait(); os.remove(wav)
    if rc != 0: raise SystemExit(f'ffmpeg failed ({rc})')
    os.replace(tmp, out_path)

def glow(buf, strength=1.4, radius=31):
    """bloom: blur a quarter-size copy and add it back (neon look)"""
    import cv2
    small = cv2.resize(buf, (W // 4, H // 4), interpolation=cv2.INTER_AREA)
    bl = cv2.GaussianBlur(small, (0, 0), radius / 4)
    big = cv2.resize(bl, (W, H), interpolation=cv2.INTER_LINEAR)
    return cv2.addWeighted(buf, 1.0, big, strength, 0)

def grain(buf, t, amt=10):
    import cv2
    rng = np.random.default_rng(int(t * FPS))
    noise = rng.integers(0, amt, (H // 2, W // 2, 1), dtype=np.uint8)
    noise = cv2.resize(np.repeat(noise, 4, 2), (W, H), interpolation=cv2.INTER_NEAREST)
    return cv2.add(buf, noise)

def stills(draw, times, path, post=None, scale=0.33):
    """contact sheet of chosen moments, to check a style before a full render"""
    from PIL import Image
    ims = []
    for t in times:
        surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
        c.set_source_rgb(0, 0, 0); c.paint(); draw(c, t); surf.flush()
        buf = np.ndarray((H, W, 4), np.uint8, surf.get_data()).copy()
        if post: buf = post(buf, t)
        im = Image.frombuffer('RGBA', (W, H), buf.tobytes(), 'raw', 'BGRA').convert('RGB')
        ims.append(im.resize((int(W * scale), int(H * scale))))
    sheet = Image.new('RGB', (sum(i.width + 8 for i in ims), ims[0].height))
    x = 0
    for i in ims: sheet.paste(i, (x, 0)); x += i.width + 8
    sheet.save(path, quality=85)
