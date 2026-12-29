# Creative playbook (researched Dec 14, 2026)

The studio styles (`engine/studio/s_*.py`) are the engine's main creative tool. Each run, pick a style that is not
the same as the last two videos, and vary hook type, flow and topic too. Render with `python3 s_<style>.py ../../out/<id>.mp4`.
Preview first with `stills(draw, [times], '/tmp/x.jpg')` and look at it.

**Before every video, also read:** `HOOKS.md` (pick the hook first and plan the flow from it), `TRENDS.md` (calendar plus one
search for what's out this week) and `ELEVENLABS.md` (voiceovers and sound effects on the free plan). Added Dec 17, 2026.

## Styles available
| style | file | hook type | voice | music |
|---|---|---|---|---|
| low-poly 3D | s_planet.py | visual pattern interrupt + story (loss, rewind) | af_heart | cinematic, drop before impact |
| 8-bit pixel game | s_pixel.py | format twist ("X, but it's a video game") | am_fenrir | chiptune 150 BPM |
| phone POV mock UI | s_phone.py | relatable pain, first person | af_bella | tension, drop on payoff |
| neon kinetic type | s_neon.py | bold claim, text only, no voice | none | synthwave 120 BPM, cuts on the beat |
| notebook doodle | s_notebook.py | objection ("what's the catch?"), honesty | am_michael | lo-fi 84 BPM |
| mock-UI speed tour | s_tour.py | challenge / live countdown | af_heart | trap 140 BPM, cuts every 6 beats |
| isometric infographic | s_iso.py | a number that hurts ("7 bots, needs 1") | bf_emma | pop plucks 118 BPM |
| clay stop-motion | s_clay.py | curiosity brag ("my bot earned its own upgrade") | af_bella | marimba 112 BPM |
| paper ransom stop-motion | s_ransom.py | creepy misdirect, then wholesome flip | am_onyx then af_heart | tension, then music box |
| green CRT terminal | s_term.py | developer POV pain | am_adam | dark synth 100 BPM |
| sunset nature documentary | s_doc.py | nature-doc parody ("the new member, in the wild") | bm_george | kalimba 92 BPM, fades out for the silence joke |
| TV weather broadcast map | s_weather.py | news parody / forecast (Bot News Network) | af_nova | weather-channel muzak 126 BPM |
| receipt printer | s_receipt.py | itemised bill of one server night | af_bella | shop-floor funk 106 BPM, cuts out on "Nothing." |
| stadium sports broadcast | s_sports.py | sports play-by-play, two commentators (Bot News Network) | am_fenrir + bm_lewis | brass + marching snare 132 BPM |
| paper advent calendar | s_advent.py | confession / curiosity gap | af_bella | toy-shop celeste + sleigh bells 138 BPM, cuts out while the channels are gone |
| museum audio tour | s_museum.py | deadpan misdirect (Museum of Dead Servers) | bm_george | gallery waltz 96 BPM, then upbeat 124 BPM |
| halftone superhero comic | s_comic.py | origin-story mystery ("nobody knows who made him") | am_onyx + af_sarah | caped-crusader surf 152 BPM, stops dead before the unmasking |
| late-night TV infomercial | s_infomercial.py | "has this ever happened to you?" (black and white, then colour) | am_puck + af_sky | shopping-channel slap pop 118 BPM, drum roll before "nothing" |
| zodiac horoscope | s_horoscope.py | horoscope / prediction, one tarot card per sign (Bot News Network) | af_nova | celestial harp arps + sleigh bells 120 BPM, drop before the lucky item |
| helicopter traffic report | s_traffic.py | live news parody, chopper-cam over a map where roads are channels (Bot News Network) | am_michael | news funk 128 BPM + helicopter chop under the open |
| overhead Christmas dinner table | s_dinner.py | curiosity gap: everyone's away, phones flip over to show what the bot handled | af_heart | fireside celesta + sleigh bells 116 BPM, drops out during the nuke |
| New Year's Eve countdown | s_countdown.py | live countdown, top 5 list with slam-in numbers and a ball drop (Bot News Network) | af_nova | party synth-pop 128 BPM, drops out before midnight, crowd cheer |
| TV game show stage | s_gameshow.py | game-show parody: the server is the contestant, tiles flip in round by round (Bot News Network) | am_puck | game-show swing 140 BPM, stops dead before the winner, crowd cheer |
| TV cooking show | s_cooking.py | format twist ("today we're cooking a Discord bot"): ingredients into a bowl, oven ding, cloche reveal | af_heart | kitchen swing 132 BPM, stops dead for the ding |
| before/after split screen | s_split.py | contrast: grey rainy BEFORE half vs bright AFTER half, 3 rounds, then a wipe | am_michael | sad detuned piano, then bright house 124 BPM after the wipe |
| stadium scoreboard (take 2) | s_sports_rewards.py | live progress: two meters tick up to a goal, music drops at 99 (Bot News Network) | am_fenrir + bm_lewis | brass + snare 132 BPM, silent just before the goal, crowd cheer |
| ransom stop-motion (take 2) | s_ransom_nuke.py | creepy threat ('we hacked your admin'), channel slips torn away, flip to the bot cleaning up | am_onyx then af_heart | tension 80 BPM, then pop plucks 118 BPM |
Copy a style file to make a new video in that style (change the script, scenes and topic).

## Rules from the research
- **Hook:** name the subject in the first 2 s, on screen and out loud; motion in frame 1. 71% of viewers decide in the first 3 s.
  Full hook types, the first-2-seconds rules and the flow map are in `HOOKS.md`.
- **Length:** 15–30 s (TikTok: 21–34 s performs best for ads). Cut any line a stranger wouldn't miss.
- **Text:** captions always on (a large share of Reels are watched muted); 5–10 words a second max; keep text out of the
  bottom 360 px and right 120 px (platform buttons).
- **Slang:** studies (Univ. of Iowa 2025; Statista 2026) find brand slang usually reads as inauthentic. Be casual and funny
  through situations, not through "no cap" or "bestie". Lowercase TikTok captions are fine.
- **Voice:** prefer an ElevenLabs voice picked for the ad's setting (`ELEVENLABS.md`, `Timeline.say_file`) while credits allow;
  otherwise Kokoro. Most natural Kokoro voices are af_heart and af_bella; am_michael and am_fenrir for male. Write how people talk
  (contractions, short clauses); spell out awkward words ("Kyro hosting dot X Y Z"). Voices go through the mastering chain in core.py.
- **No dashboard screenshots.** Cropped screenshots are unreadable on a phone (owner feedback, Dec 14). Build big, simple, animated
  mock UI instead (see the panels in s_tour.py): one idea per panel, text 40 px or larger, real feature names only, no invented numbers.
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

## Competitor scan (Dec 14, 2026)
- **BotGhost** (biggest no-code bot maker): site says "the free no-code Discord bot maker", "2M+ bots created", "yours, not a shared bot
  like MEE6/Dyno/Carl-bot", "under 5 minutes". Its TikTok is weak (its own "how to get free premium" clip: ~2.7k views, 113 likes) and the
  site links no TikTok/Instagram at all. Its YouTube leans on speed tutorials ("bot in under 60 seconds").
- **MEE6** now sells your own bot with your name, avatar, banner and bio plus an AI "Bot Maker". So "your branding" alone is not unique:
  pair it with something they don't lead with (free plan with every module, one bot replacing many, bot rewards, honesty).
- **Bot Designer for Discord**: free, mobile app (Android/iOS), BDScript. **YourBot**: a custom bot needs Premium. **SCNX**: your bot's name, 24/7.
- **What's on TikTok in this niche:** almost all creator tutorials (many languages: Spanish, German, Turkish, Indonesian), "how to make
  your own bot on phone", and people selling custom bots. Almost no entertainment-first brand content: that's our gap.
- **Discord culture to borrow (safely):** scam-bot @everyone raids (recognizable), "keep memes out of #general", mods asleep, raids at 3 AM.
  Avoid "Discord mod" stereotype memes (they lean on grooming jokes) and politics (the 2026 age-verification backlash).
- Never state a competitor price that isn't in `state/facts.json`, never say a competitor is bad: show why yours is better.

## Rotation rules (enforced by the brief)
- `brief` lists `recentStyles`, `recentHooks`, `recentTopics` and `studioStyles`. A new video must not reuse any of the last 3 styles,
  the last 3 hook types or the last 4 topics.
- At least one video in every 3 runs is a **brand-new style**: copy the closest `s_*.py`, change the look completely (palette, shapes,
  motion language, type, music bed), and add it to the table above. Ideas not done yet: risograph print, blueprint/schematic, vaporwave mall, cinema trailer (first done Dec 17 as "premiere night", built outside the studio),
  unboxing, "explain it like a 5 year old" crayon drawing.
- Topics still unused as of Dec 20: anti-raid/join gate,
  backups, confessions, starboard, the creator shop/templates.
