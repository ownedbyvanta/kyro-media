"""Can this session use ElevenLabs voice takes? Check BEFORE generating anything, so no credits are spent on takes
that can't be downloaded.

    python3 engine/voice.py check   -> {"download": true}  (exit 0) or {"download": false, "why": ...} (exit 1)

ElevenLabs hands finished takes out from storage.googleapis.com (fallback_download_url) and
elevenlabsusercontent.com (download_url). If the session's network refuses both, use Kokoro (`tl.say`) and
generate nothing. The fix for that is a setting, not code: the daily run's cloud environment must allow
storage.googleapis.com in its network access.
"""
from __future__ import annotations
import json, sys, urllib.error, urllib.request

HOSTS = ['https://storage.googleapis.com/', 'https://elevenlabsusercontent.com/']


def reachable(url):
    """any HTTP answer from the host counts; a proxy refusal shows up as a connection/tunnel error"""
    try:
        urllib.request.urlopen(url, timeout=15)
        return True
    except urllib.error.HTTPError:
        return True
    except Exception:  # noqa: BLE001
        return False


def check():
    ok = [u for u in HOSTS if reachable(u)]
    if ok:
        return {'download': True, 'via': ok[0]}
    return {'download': False, 'why': 'network refuses storage.googleapis.com and elevenlabsusercontent.com: use Kokoro, spend no credits'}


if __name__ == '__main__':
    if sys.argv[1:] == ['check']:
        r = check(); print(json.dumps(r)); sys.exit(0 if r['download'] else 1)
    print(__doc__); sys.exit(2)
