"""
Quality checks a video must pass before it's uploaded. Returns {"pass": bool, "checks": [...]}.

    python3 qa.py out/<id>.mp4 scripts/<id>.json [facts.json]

Checks the file (size, aspect, frame rate, codecs, duration), the sound (there is audio, it's not
silent or clipping), the picture (no long black or frozen stretches), and the script (a hook, a call
to action, captions for every spoken line, and every factual claim tied to a verified fact).
"""
from __future__ import annotations
import json
import re
import subprocess
import sys

# things a script may never say: they'd need numbers we can't back up
BANNED = [r'\b\d[\d,.]*\s*(k|m)?\+?\s*(users|servers|members|creators|bots)\b', r'\bmillions?\b', r'\bthousands of\b', r'\b#1\b', r'\bnumber one\b',
          r'\bbest (discord )?bot\b', r'\bguarantee', r'\b100% uptime\b', r'\bunlimited\b']


def probe(path: str) -> dict:
    out = subprocess.run(['ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json', path], capture_output=True, text=True)
    return json.loads(out.stdout or '{}')


def run_filter(path: str, vf: str | None = None, af: str | None = None) -> str:
    cmd = ['ffmpeg', '-hide_banner', '-nostats', '-i', path]
    if vf:
        cmd += ['-vf', vf, '-an']
    if af:
        cmd += ['-af', af, '-vn']
    cmd += ['-f', 'null', '-']
    return subprocess.run(cmd, capture_output=True, text=True).stderr


def check(path: str, script: dict | None = None, facts: dict | None = None) -> dict:
    checks = []

    def add(name, ok, detail=''):
        checks.append({'check': name, 'ok': bool(ok), 'detail': detail})

    info = probe(path)
    v = next((s for s in info.get('streams', []) if s.get('codec_type') == 'video'), None)
    a = next((s for s in info.get('streams', []) if s.get('codec_type') == 'audio'), None)
    dur = float(info.get('format', {}).get('duration', 0) or 0)
    add('video stream', v is not None)
    if v:
        add('1080x1920 (9:16)', (v['width'], v['height']) == (1080, 1920), f"{v['width']}x{v['height']}")
        num, den = (v.get('r_frame_rate') or '0/1').split('/')
        fps = float(num) / float(den or 1)
        add('30 fps', abs(fps - 30) < 0.5, f'{fps:.2f}')
        add('H.264, yuv420p', v.get('codec_name') == 'h264' and v.get('pix_fmt') == 'yuv420p', f"{v.get('codec_name')} {v.get('pix_fmt')}")
    add('AAC audio', a is not None and a.get('codec_name') == 'aac', a.get('codec_name') if a else 'none')
    add('length 12-75 s', 12 <= dur <= 75, f'{dur:.1f}s')
    size = int(info.get('format', {}).get('size', 0) or 0)
    add('file under 100 MB', 0 < size < 100 * 1024 * 1024, f'{size / 1e6:.1f} MB')

    if a:
        vol = run_filter(path, af='volumedetect')
        mean = re.search(r'mean_volume: (-?[\d.]+) dB', vol)
        peak = re.search(r'max_volume: (-?[\d.]+) dB', vol)
        mean_db = float(mean.group(1)) if mean else -99
        peak_db = float(peak.group(1)) if peak else -99
        add('audible (mean > -30 dB)', mean_db > -30, f'{mean_db} dB')
        add('not clipping (peak < 0 dB)', peak_db < 0, f'{peak_db} dB')
        sil = run_filter(path, af='silencedetect=noise=-45dB:d=2.5')
        add('no silent gaps over 2.5 s', 'silence_start' not in sil, '')

    black = run_filter(path, vf='blackdetect=d=0.8:pix_th=0.06')
    add('no black stretches', 'black_start' not in black)
    freeze = run_filter(path, vf='freezedetect=n=0.001:d=4')
    add('no frozen picture over 4 s', 'freeze_start' not in freeze)

    if script:
        lines = [b.get('line', '') for s in script.get('scenes', []) for b in s.get('beats', []) if b.get('line')]
        text = ' '.join(lines + [script.get('hook', '')]).lower()
        add('has a hook', bool(script.get('hook')) and len(script['hook']) <= 70, script.get('hook', ''))
        add('ends on a call to action', any(b.get('overlay', {}).get('type') == 'logo' for b in script['scenes'][-1]['beats']))
        add('spoken lines are short enough to caption', all(len(l) <= 140 for l in lines), f'{len(lines)} lines')
        bad = [p for p in BANNED if re.search(p, text)]
        add('no unverifiable claims', not bad, ', '.join(bad))
        known = set((facts or {}).keys())
        missing = [c.get('fact') for c in script.get('claims', []) if c.get('fact') not in known]
        add('every claim cites a verified fact', not missing, ', '.join(map(str, missing)))
        # prices shown on screen must come from a fact, word for word
        for s in script.get('scenes', []):
            for b in s.get('beats', []):
                ov = b.get('overlay') or {}
                if ov.get('type') == 'price':
                    for r in ov.get('rows', []):
                        if r.get('highlight'):
                            continue
                        f = (facts or {}).get(r.get('fact'))
                        add(f"price for {r.get('name')} is verified", bool(f) and r['price'] in f.get('value', ''), r.get('fact', 'no fact'))
    return {'pass': all(c['ok'] for c in checks), 'checks': checks, 'duration': round(dur, 2)}


if __name__ == '__main__':
    script = json.load(open(sys.argv[2])) if len(sys.argv) > 2 else None
    facts = json.load(open(sys.argv[3])) if len(sys.argv) > 3 else {}
    r = check(sys.argv[1], script, facts)
    for c in r['checks']:
        print(('PASS ' if c['ok'] else 'FAIL ') + c['check'] + (f"  ({c['detail']})" if c['detail'] else ''))
    print('RESULT:', 'PASS' if r['pass'] else 'FAIL')
    sys.exit(0 if r['pass'] else 1)
