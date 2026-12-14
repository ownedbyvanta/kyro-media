# Creative playbook (researched Dec 14, 2026)

The studio styles (`engine/studio/s_*.py`) are the engine's main creative tool. Each run, pick a style that is not
the same as the last two videos, and vary hook type, flow and topic too. Render with `python3 s_<style>.py ../../out/<id>.mp4`.
Preview first with `stills(draw, [times], '/tmp/x.jpg')` and look at it.

## Styles available
| style | file | hook type | voice | music |
|---|---|---|---|---|
| low-poly 3D | s_planet.py | visual pattern interrupt + story (loss, rewind) | af_heart | cinematic, drop before impact |
| 8-bit pixel game | s_pixel.py | format twist ("X, but it's a video game") | am_fenrir | chiptune 150 BPM |
| phone POV mock UI | s_phone.py | relatable pain, first person | af_bella | tension, drop on payoff |
| neon kinetic type | s_neon.py | bold claim, text only, no voice | none | synthwave 120 BPM, cuts on the beat |
| notebook doodle | s_notebook.py | objection ("what's the catch?"), honesty | am_michael | lo-fi 84 BPM |
Copy a style file to make a new video in that style (change the script, scenes and topic).

## Rules from the research
- **Hook:** name the subject in the first 2 s, on screen and out loud; motion in frame 1. 71% of viewers decide in the first 3 s.
- **Length:** 15–30 s (TikTok: 21–34 s performs best for ads). Cut any line a stranger wouldn't miss.
- **Text:** captions always on (a large share of Reels are watched muted); 5–10 words a second max; keep text out of the
  bottom 360 px and right 120 px (platform buttons).
- **Slang:** studies (Univ. of Iowa 2025; Statista 2026) find brand slang usually reads as inauthentic. Be casual and funny
  through situations, not through "no cap" or "bestie". Lowercase TikTok captions are fine.
- **Voice:** most natural Kokoro voices are af_heart and af_bella; am_michael and am_fenrir for male. Write how people talk
  (contractions, short clauses); spell out awkward words ("Kyro hosting dot X Y Z"). Voices go through the mastering chain in core.py.
- **Screenshots vs mock UI:** animated mock UI for motion and clarity, plus at least one real screenshot as proof where it helps.
- **Honesty sells:** saying the catch out loud (free bots sleep after 5 days) builds trust. Only verified facts (`state/facts.json`).
- **CTA:** a concrete next step plus a verified incentive: free plan, $5 credit on sign-up, kyrohosting.xyz (link in bio).

## Music
- Custom, unrecognizable music gave +34% brand recognition and +78% aided recall vs recognizable songs (TikTok/MediaScience);
  recognizable songs are better liked but brands can't legally use trending tracks outside the commercial library. So: our own
  synthesized tracks, every time.
- Sonic logo: the same chime (`fx('logo')`) under every end card. Distinctive brand sounds raised recall up to 8x in TikTok's study.
- Tempo: fast music lifts purchase intent for promotion-style ads (JAR, 26,025 ads); 120–160 BPM is the common sweet spot.
  Slower (70–90) only when the story needs tension or calm.
- Suspense: cut the music for ~0.35 s before the payoff (`music(..., drop=t)`), then hit. Sync sound effects to on-screen events.
- Levels: music ducks ~14 dB under the voice and comes back in pauses; final mix loudness-normalized to -14 LUFS (render does this).
