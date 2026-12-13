"""
Audio for Kyro videos: voices (Kokoro, local, free), sound effects and a music bed, all generated
here, so every sound is ours to use. Output is 44.1 kHz mono float arrays.
"""
from __future__ import annotations
import os
import numpy as np

SR = 44100
HERE = os.path.dirname(os.path.abspath(__file__))
_kokoro = None

# recurring voices: a character always keeps the same voice
VOICES = {
    'kyro': ('am_puck', 1.08),      # the Kyro robot: bright, quick
    'narrator': ('am_michael', 1.05),
    'dev': ('am_adam', 1.0),        # a guy at his PC
    'girl': ('af_heart', 1.02),
    'reporter': ('bm_george', 1.0),
    'support': ('af_nicole', 1.0),
    'boss': ('am_onyx', 0.98),
    'friend': ('am_liam', 1.04),
}


def _model():
    global _kokoro
    if _kokoro is None:
        from kokoro_onnx import Kokoro
        _kokoro = Kokoro(os.path.join(HERE, 'models', 'kokoro.onnx'), os.path.join(HERE, 'models', 'voices.bin'))
    return _kokoro


def resample(x: np.ndarray, src: int, dst: int = SR) -> np.ndarray:
    if src == dst or len(x) == 0:
        return x.astype(np.float32)
    n = int(round(len(x) * dst / src))
    return np.interp(np.linspace(0, len(x) - 1, n), np.arange(len(x)), x).astype(np.float32)


def speak(text: str, voice: str) -> np.ndarray:
    """one line of dialogue; trims silence and normalizes loudness"""
    name, speed = VOICES.get(voice, VOICES['narrator'])
    samples, sr = _model().create(text, voice=name, speed=speed, lang='en-gb' if name.startswith('b') else 'en-us')
    x = resample(np.asarray(samples, dtype=np.float32), sr)
    a = np.abs(x)
    idx = np.where(a > 0.01)[0]
    if len(idx):
        x = x[max(0, idx[0] - 800): idx[-1] + 2400]
    peak = float(np.max(np.abs(x))) or 1.0
    return (x / peak * 0.85).astype(np.float32)


def envelope(x: np.ndarray, fps: int = 30) -> np.ndarray:
    """per-video-frame loudness 0..1, used to move mouths"""
    hop = SR // fps
    n = max(1, len(x) // hop)
    e = np.array([np.sqrt(np.mean(x[i * hop:(i + 1) * hop] ** 2)) for i in range(n)])
    return np.clip(e / (e.max() or 1), 0, 1)


# ---------------- sound effects (synthesized) ----------------
def _fade(x, a=0.005, b=0.05):
    n = len(x)
    ia, ib = int(SR * a), int(SR * b)
    env = np.ones(n, np.float32)
    if ia:
        env[:ia] = np.linspace(0, 1, ia)
    if ib and ib < n:
        env[-ib:] = np.linspace(1, 0, ib)
    return x * env


def sfx(kind: str) -> np.ndarray:
    rng = np.random.default_rng(7)
    if kind == 'whoosh':
        t = np.linspace(0, 0.45, int(SR * 0.45), False)
        noise = rng.standard_normal(len(t)).astype(np.float32)
        # sweep a crude band-pass by mixing smoothed noise with a rising envelope
        k = np.exp(-((t - 0.22) ** 2) / 0.012)
        sm = np.convolve(noise, np.ones(30) / 30, 'same')
        return _fade(sm * k * 0.6)
    if kind == 'pop':
        t = np.linspace(0, 0.12, int(SR * 0.12), False)
        f = 900 * np.exp(-t * 18) + 300
        return _fade(np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 30) * 0.5, 0.001, 0.02)
    if kind == 'ding':
        t = np.linspace(0, 0.8, int(SR * 0.8), False)
        x = sum(np.sin(2 * np.pi * f * t) * a for f, a in [(1318.5, 0.5), (2637, 0.15), (1975.5, 0.1)])
        return _fade(x * np.exp(-t * 4.5) * 0.5, 0.001, 0.1)
    if kind == 'error':
        t = np.linspace(0, 0.35, int(SR * 0.35), False)
        x = np.sign(np.sin(2 * np.pi * 140 * t)) * 0.18
        return _fade(x * (1 - t / 0.35))
    if kind == 'type':
        out = np.zeros(int(SR * 0.6), np.float32)
        for i in range(9):
            s = int(i * SR * 0.06 + rng.integers(0, 800))
            click = rng.standard_normal(500).astype(np.float32) * np.exp(-np.arange(500) / 60) * 0.25
            out[s:s + 500] += click[: len(out) - s]
        return out
    return np.zeros(1, np.float32)


# ---------------- music bed (synthesized, ours) ----------------
MOODS = {
    'chill': {'bpm': 88, 'chords': [[57, 60, 64, 67], [53, 57, 60, 64], [55, 59, 62, 65], [52, 55, 59, 62]], 'bright': 0.25},
    'hype': {'bpm': 118, 'chords': [[57, 60, 64], [53, 57, 60], [48, 52, 55], [55, 59, 62]], 'bright': 0.5},
    'tense': {'bpm': 96, 'chords': [[50, 53, 57], [50, 53, 56], [48, 51, 55], [46, 50, 53]], 'bright': 0.15},
    'news': {'bpm': 104, 'chords': [[48, 52, 55, 59], [53, 57, 60, 64], [55, 59, 62, 65], [53, 57, 60, 64]], 'bright': 0.4},
}


def music(seconds: float, mood: str = 'chill') -> np.ndarray:
    m = MOODS.get(mood, MOODS['chill'])
    beat = 60 / m['bpm']
    n = int(SR * seconds)
    out = np.zeros(n, np.float32)
    t_all = np.arange(n) / SR
    bar = beat * 4
    hz = lambda midi: 440 * 2 ** ((midi - 69) / 12)
    rng = np.random.default_rng(3)
    i = 0
    while i * bar < seconds:
        chord = m['chords'][i % len(m['chords'])]
        s, e = int(i * bar * SR), min(n, int((i + 1) * bar * SR))
        t = t_all[s:e] - i * bar
        pad = sum(np.sin(2 * np.pi * hz(p) * t) + m['bright'] * np.sin(2 * np.pi * hz(p) * 2 * t) for p in chord) / len(chord)
        out[s:e] += (pad * 0.08 * np.minimum(1, t / 0.3)).astype(np.float32)
        # bass on beats 1 and 3
        for b in (0, 2):
            bs = s + int(b * beat * SR)
            L = min(int(beat * SR * 0.9), n - bs)
            if L > 0:
                tb = np.arange(L) / SR
                out[bs:bs + L] += (np.sin(2 * np.pi * hz(chord[0] - 12) * tb) * np.exp(-tb * 3) * 0.16).astype(np.float32)
        # soft kick + hat
        for b in range(4):
            ks = s + int(b * beat * SR)
            L = min(int(0.18 * SR), n - ks)
            if L > 0:
                tk = np.arange(L) / SR
                out[ks:ks + L] += (np.sin(2 * np.pi * (50 + 90 * np.exp(-tk * 30)) * tk) * np.exp(-tk * 18) * 0.22).astype(np.float32)
            hs = ks + int(beat * SR / 2)
            L = min(int(0.04 * SR), n - hs)
            if L > 0:
                out[hs:hs + L] += (rng.standard_normal(L) * np.exp(-np.arange(L) / 200) * 0.03).astype(np.float32)
        i += 1
    fade = int(SR * 1.2)
    out[:fade] *= np.linspace(0, 1, fade)
    out[-fade:] *= np.linspace(1, 0, fade)
    return out


def mix(length_s: float, voices: list[tuple[float, np.ndarray]], effects: list[tuple[float, str]], mood: str | None) -> np.ndarray:
    n = int(SR * length_s)
    voice = np.zeros(n, np.float32)
    for at, x in voices:
        s = int(at * SR)
        voice[s:s + len(x)] += x[: max(0, n - s)]
    fx = np.zeros(n, np.float32)
    for at, kind in effects:
        x = sfx(kind)
        s = int(at * SR)
        if s < n:
            fx[s:s + len(x)] += x[: n - s] * 0.6
    bed = music(length_s, mood) if mood else np.zeros(n, np.float32)
    # duck the music under speech
    env = np.convolve(np.abs(voice), np.ones(4410) / 4410, 'same')
    duck = 1 - 0.65 * np.clip(env / 0.05, 0, 1)
    out = voice + fx + bed * duck * 0.9
    peak = float(np.max(np.abs(out))) or 1
    return (out / peak * 0.9).astype(np.float32)
