"""Cut one ElevenLabs take into per-line clips (see ELEVENLABS.md, 'Per-line clips').

usage: python3 vo_split.py assets/vo_<id> [tempo]
Reads assets/vo_<id>.mp3 + .words.json, splits at every audio tag that contains 'pause' (e.g. [pause], [long pause]),
writes assets/vo_<id>_<n>.mp3 + .words.json (timings relative to each clip, scaled by tempo; atempo keeps pitch).
"""
import json, subprocess, sys

def split(base, tempo=1.1, pre=0.05, post=0.12):
    words = json.load(open(base + '.words.json'))
    lines, cur, in_tag = [], [], False
    for w in words:
        t = w['text']
        if t.startswith('[') or in_tag:
            tag_end = t.endswith(']')
            if 'pause' in t and cur:
                lines.append(cur); cur = []
            in_tag = not tag_end
            continue
        cur.append(w)
    if cur: lines.append(cur)
    out = []
    for i, ln in enumerate(lines):
        a = max(0.0, ln[0]['start'] - pre); b = ln[-1]['end'] + post
        mp3 = f'{base}_{i}.mp3'
        subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-ss', f'{a:.3f}', '-to', f'{b:.3f}', '-i', base + '.mp3',
                        '-af', f'atempo={tempo}', '-ar', '44100', mp3], check=True)
        ws = [{'text': w['text'], 'start': round((w['start'] - a) / tempo, 3), 'end': round((w['end'] - a) / tempo, 3)} for w in ln]
        json.dump(ws, open(f'{base}_{i}.words.json', 'w'))
        out.append((i, round((b - a) / tempo, 2), ' '.join(w['text'] for w in ln)))
    return out

if __name__ == '__main__':
    for row in split(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1.1): print(*row, sep='\t')
