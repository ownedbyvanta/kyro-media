"""
Script JSON -> finished 1080x1920 30 fps MP4 (H.264 + AAC, captions burned in).

    python3 render.py scripts/<id>.json out/<id>.mp4

A script is a list of scenes; each scene has an environment, who's in it, and beats. A beat is a
spoken line (who + line, optional mood/gesture/overlay/sfx) or a silent overlay with a hold time.
The camera follows whoever is talking and pulls back when an overlay is on screen.
"""
from __future__ import annotations
import json
import math
import os
import subprocess
import sys
import tempfile
import wave
import numpy as np
import cairocffi as cairo

import audio
import draw
from draw import W, H

FPS = 30
GAP = 0.22          # pause between lines
TRANS = 0.3         # scene transition
WORLD_W = 1500      # two-character scenes are wider than the frame; the camera pans
CHAR_X = {'left': 430, 'right': 1070, 'center': 750}


def _words(s: str) -> list[str]:
    return [w for w in s.replace('\n', ' ').split(' ') if w]


def build_timeline(script: dict):
    """speak every line once; lay beats out in time"""
    t = 0.45  # a beat of silence lets the hook banner land first
    beats = []
    voices, effects = [], []
    for si, scene in enumerate(script['scenes']):
        if si > 0:
            effects.append((t, 'whoosh'))
            t += TRANS
        scene['_start'] = t
        for b in scene['beats']:
            b = dict(b)
            b['_scene'] = si
            if b.get('line'):
                who = b.get('who', 'narrator')
                voice = script.get('cast', {}).get(who, {}).get('voice', who)
                clip = audio.speak(b['line'], voice)
                b['_env'] = audio.envelope(clip, FPS)
                b['_dur'] = len(clip) / audio.SR
                voices.append((t, clip))
            else:
                b['_env'] = None
                b['_dur'] = float(b.get('hold', 2.0))
            b['_t0'] = t
            if b.get('sfx'):
                effects.append((t, b['sfx']))
            elif b.get('overlay'):
                effects.append((t, 'pop'))
            beats.append(b)
            t += b['_dur'] + GAP
        scene['_end'] = t
    total = t + 0.5
    return beats, voices, effects, total


def speaker_x(scene: dict, who: str) -> float | None:
    pos = scene.get('positions', {}).get(who)
    return CHAR_X.get(pos) if pos else None


def frame(c, script, beats, t, state):
    scenes = script['scenes']
    si = max(i for i, s in enumerate(scenes) if s['_start'] - TRANS <= t or i == 0)
    scene = scenes[si]
    cur = None
    for b in beats:
        if b['_scene'] == si and b['_t0'] <= t:
            cur = b
    # who is talking, and how loud right now
    talk = {}
    if cur and cur.get('line') and cur['_env'] is not None:
        k = int((t - cur['_t0']) * FPS)
        if 0 <= k < len(cur['_env']):
            talk[cur.get('who')] = float(cur['_env'][k])
    has_overlay = bool(cur and cur.get('overlay')) and (t - cur['_t0'] < cur['_dur'] + GAP)
    # camera: centre on the speaker; pull back when something is on screen
    target_x = WORLD_W / 2
    if cur and cur.get('who') and speaker_x(scene, cur['who']) is not None:
        # lean toward the speaker but keep the other character in frame
        target_x = WORLD_W / 2 + 0.35 * (speaker_x(scene, cur['who']) - WORLD_W / 2)
    target_zoom = 1.0 if len(scene.get('positions', {})) <= 1 else 0.9
    if has_overlay:
        target_zoom, target_x = 0.82, WORLD_W / 2
    if len(scene.get('positions', {})) <= 1:
        target_x = WORLD_W / 2
    a = 1 - math.exp(-6 / FPS)
    state['x'] += (target_x - state['x']) * a
    state['z'] += (target_zoom - state['z']) * a

    c.save()
    c.translate(W / 2, H * 0.55)
    c.scale(state['z'], state['z'])
    c.translate(-state['x'], -H * 0.55)
    draw.env(c, scene.get('env', 'brand'), t, WORLD_W)
    cast = script.get('cast', {})
    for who, pos in scene.get('positions', {}).items():
        x = CHAR_X.get(pos, WORLD_W / 2)
        info = cast.get(who, {})
        mood, gesture = 'normal', None
        if cur and cur.get('who') == who:
            mood = cur.get('mood', 'normal')
            gesture = cur.get('gesture')
        elif cur and cur.get('react', {}).get(who):
            mood = cur['react'][who]
        if info.get('char') == 'robot':
            draw.robot(c, x, 1500, 0.92, t, talk.get(who, 0), mood, gesture)
        else:
            draw.human(c, x, 1560, 0.95, t, talk.get(who, 0), info.get('look'), mood, gesture)
    if scene.get('desk'):
        draw.desk(c, WORLD_W, t)
    c.restore()

    if has_overlay:
        full = cur['overlay'].get('type') in ('logo', 'price', 'chat')
        c.set_source_rgba(0.02, 0.04, 0.1, 0.88 if full else 0.5); c.paint()
        p = min(1, (t - cur['_t0']) / 0.45)
        draw.overlay(c, cur['overlay'], p, t - cur['_t0'])
    # hook banner for the first seconds
    if t < script.get('hook_seconds', 2.6):
        draw.hook_banner(c, script.get('hook', ''), t / 0.6)
    # captions for the current line
    if cur and cur.get('line') and t - cur['_t0'] <= cur['_dur'] + 0.1:
        words = _words(cur['line'])
        # place the highlight by character count (the voice has no word timings)
        lens = np.cumsum([len(w) + 1 for w in words])
        frac = (t - cur['_t0']) / max(0.01, cur['_dur'])
        active = int(np.searchsorted(lens, frac * lens[-1]))
        col = draw.SKY_L if script.get('cast', {}).get(cur.get('who'), {}).get('char') == 'robot' else (1.0, 0.84, 0.3)
        draw.captions(c, words, min(active, len(words) - 1), col)
    # scene transition flash
    for s in scenes[1:]:
        d = t - (s['_start'] - TRANS)
        if 0 <= d <= TRANS:
            c.set_source_rgba(0.9, 0.97, 1, math.sin(d / TRANS * math.pi) * 0.55); c.paint()


def render(script: dict, out_path: str) -> dict:
    beats, voices, effects, total = build_timeline(script)
    mixed = audio.mix(total, voices, effects, script.get('mood', 'chill'))
    tmp = tempfile.mkdtemp()
    wav = os.path.join(tmp, 'a.wav')
    with wave.open(wav, 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(audio.SR)
        w.writeframes((np.clip(mixed, -1, 1) * 32767).astype('<i2').tobytes())
    part = out_path + '.part.mp4'
    cmd = ['ffmpeg', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
           '-i', wav, '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p',
           '-c:a', 'aac', '-b:a', '160k', '-ar', '44100', '-shortest', '-movflags', '+faststart', part]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(surf)
    state = {'x': WORLD_W / 2, 'z': 1.0}
    n = int(total * FPS)
    for i in range(n):
        c.save()
        frame(c, script, beats, i / FPS, state)
        c.restore()
        surf.flush()
        proc.stdin.write(bytes(surf.get_data()))
    proc.stdin.close()
    if proc.wait() != 0:
        raise RuntimeError('ffmpeg failed')
    os.replace(part, out_path)
    return {'duration': round(total, 2), 'beats': len(beats), 'lines': sum(1 for b in beats if b.get('line'))}


if __name__ == '__main__':
    s = json.load(open(sys.argv[1]))
    print(json.dumps(render(s, sys.argv[2])))
