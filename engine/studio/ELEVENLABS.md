# ElevenLabs voiceovers and sound effects

Account: free plan, 10,000 credits a month (next reset 2027-01-17). Connector is the restricted one: speech, sound effects and transcription only, no music.

## Costs seen on 2026-12-17
- Speech, eleven_v4: about 1 credit per character. A 25-30 s ad script of about 390 characters costs about 390 credits per take.
- Sound effect, eleven_text_to_sound_v3: about 17 credits each (the estimate said 100).
- Budget per ad: one take plus at most one retake, and 2-3 sound effects: about 450-850 credits. That is roughly 12-20 ads a month on the free plan.

## How
1. creative_create_flow first, then pass its flow_id to every generation.
2. Voice: creative_list_voices and pick by mood (trailer: "David - The Movie Trailer"; calm explainer, energetic gamer, spooky, etc.). Note the voice_id in the run report.
3. Write the script with eleven_v4 audio tags: [deep voice], [dramatically], [whispers], [excited], [pause], [long pause]. Use "…" for drawn-out words.
4. Poll creative_get_flow_run_status; never call a generation again to retry, since it charges again.
5. Download with the storage.googleapis.com fallback_download_url (elevenlabsusercontent.com is blocked from the session).
6. The speech result includes word timestamps: save them as JSON and time captions and cuts to them (load them with `Timeline.say_file(mp3, words_json)` in core.py, which places the take and its word timings on the timeline).
7. Long pauses in the voice are where to put a joke beat or a music cut. Splitting the voice file in a pause and adding a gap is free.

**Gate: check the download route before spending any credits.** Run `python3 engine/voice.py check` first. If it says
`"download": false`, use Kokoro (`tl.say`) and call no ElevenLabs generation tool at all, and add "ElevenLabs skipped: download
hosts blocked" to the run's errors.
**Dec 21, 2026 (evening):** the owner allowed both hosts in claude.ai Settings > Capabilities > Allowed websites; the check passes from fresh sessions. Credits left after re-voicing the Dec 21 videos: about 1,020 until the Jan 17 reset, so roughly one more ad this month (1 take each, no retakes).

**Per-line clips:** for studio styles that time visuals to `tl.say` lines, generate ONE take with `[pause]` between lines, then cut it per line (see `vo()` in `s_notebook_code.py` / `s_horoscope.py`, clips in `assets/vo_<id>_<n>.mp3`). eleven_v4 reads slower than Kokoro: a 10% `atempo=1.1` keeps ads near 35 s. Why: on Dec 19, 2026 the scheduled session's network refused storage.googleapis.com and
elevenlabsusercontent.com, so two finished takes (1,223 credits) could not be used. Don't look for another way to fetch them
(mirrors, relays, other hosts): the fix is the run's cloud environment allowing storage.googleapis.com, which is the owner's setting.

## Still synthesized locally
Music beds, ticks, whooshes, pings and the logo chime, as before.

## In a studio style
```python
tl = Timeline()
tl.say_file('assets/vo_take1.mp3', 'assets/vo_take1.words.json', who='narrator')   # instead of tl.say(...)
```
The words file is a JSON list of `{"text", "start", "end"}` (seconds from the start of the take), as ElevenLabs returns them.
Audio tags like `[deep voice]` are left out of the captions. `captions()`, `talk()` and `mixdown()` work the same as for Kokoro lines.
Keep the mp3 and words file next to the video's script (not in `out/`), and record `voice: "elevenlabs:<voice name>"` and the credits spent on the library item.
If ElevenLabs is out of credits or unavailable, fall back to Kokoro with `tl.say(...)`.

**Dec 22, 2026:** `python3 vo_split.py assets/vo_<id> 1.1` cuts a take at every `[pause]`/`[long pause]` tag into `assets/vo_<id>_<n>.mp3` + `.words.json` (sped up, pitch kept); load them in order with a `vo()` helper (see `s_museum_wing2.py`). Spent 669 credits on the museum ep. 2 take (Giles); about 355 credits left until the Jan 17 reset, so no more ElevenLabs ads this month: use Kokoro.
