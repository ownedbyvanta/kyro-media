"""
Temporary public hosting for rendered videos, so Buffer can fetch them by URL.

Releases can't be created from these sessions, so videos go on a separate `relay` branch of this
repo that only ever holds the videos waiting for Buffer. It's rewritten (force-pushed as a single
commit) every time, so old videos don't pile up in its history.

    python3 publish.py relay out/a.mp4 out/b.mp4   -> {"a.mp4": "https://raw.githubusercontent.com/..."}
    python3 publish.py clear                       -> empties the relay branch
"""
from __future__ import annotations
import json
import os
import shutil
import subprocess
import sys
import tempfile

REPO = os.environ.get('KYRO_MEDIA_REPO', 'ownedbyvanta/kyro-media')
BRANCH = 'relay'
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def run(*args, cwd):
    r = subprocess.run(args, cwd=cwd, capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError(f"{' '.join(args)}: {(r.stderr or r.stdout)[:400]}")
    return r.stdout


def relay(paths: list[str]) -> dict:
    """publish exactly these files on the relay branch (one commit, force-pushed)"""
    remote = run('git', 'remote', 'get-url', 'origin', cwd=ROOT).strip()
    tmp = tempfile.mkdtemp()
    try:
        run('git', 'init', '-q', '-b', BRANCH, cwd=tmp)
        run('git', 'remote', 'add', 'origin', remote, cwd=tmp)
        for p in paths:
            shutil.copy(p, os.path.join(tmp, os.path.basename(p)))
        with open(os.path.join(tmp, 'README.md'), 'w') as f:
            f.write('Videos waiting to be picked up by Buffer. This branch is replaced on every run.\n')
        run('git', 'add', '-A', cwd=tmp)
        run('git', '-c', 'user.name=Kyro Content Engine', '-c', 'user.email=engine@kyrohosting.xyz', 'commit', '-q', '-m', f'relay: {len(paths)} video(s)', cwd=tmp)
        run('git', 'push', '-q', '--force', 'origin', f'{BRANCH}:{BRANCH}', cwd=tmp)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    return {os.path.basename(p): f'https://raw.githubusercontent.com/{REPO}/{BRANCH}/{os.path.basename(p)}' for p in paths}


if __name__ == '__main__':
    cmd = sys.argv[1]
    print(json.dumps(relay(sys.argv[2:]) if cmd == 'relay' else relay([]) if cmd == 'clear' else {}))
