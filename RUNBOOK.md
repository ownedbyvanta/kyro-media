# Kyro Content Engine: runbook

Every scheduled run follows this file. The engine makes original short videos for Kyro
(kyrohosting.xyz, a free no-code Discord bot builder), uploads them to Buffer as drafts for TikTok
and Instagram, keeps the publishing queue full, measures what works and adjusts.

**Hard rules (never break these):**
- Never publish directly. New posts are always created with `saveToDraft: true`. Drafts only become scheduled through step 6. Never use `shareNow` or `shareNext`.
- Never invent facts, statistics, user counts, testimonials or prices. Every factual claim in a script cites an id in `state/facts.json`. A competitor fact is used only if its `checked` date is within 7 days (re-verify it otherwise).
- Never mention a competitor's price unless it's a verified fact. BotGhost's prices are not public, so never state one.
- A fact with a `liveAfter` field describes a feature that isn't released yet: use it only once that condition holds (fetch kyrohosting.xyz/changelog and look for the named entry). Once it's live, delete the `liveAfter` field.
- Bots made with Kyro never mention Kyro. Don't show or imply "powered by Kyro" inside a user's bot.
- **Platforms on hold** (`scheduleHold` in `state/settings.json`; TikTok since Dec 19, 2026, while the owner's appeals are pending): keep making and uploading drafts for them, but never schedule, publish or edit them onto the schedule. Fill gaps with the other platforms. Only the owner lifts a hold (they say the appeals cleared); never remove it yourself.
- Only upload videos that pass `qa.py`. Never delete or edit posts that the engine didn't create, except to schedule drafts (step 6) or when a dashboard request asks for it.
- If something fails, log it (step 9) and carry on with what still works. Never retry a Buffer write blindly: check the post's current state first.

Fixed ids:
- Buffer organization: `6b15fdbc56640375c0e5aa7a`
- TikTok channel (`kyrohosting`): `6b1e1c12ce80d47a49964413`
- Instagram channel (`kyrohosting.xyz`, business): `6b1e1fb7ce80d47a499662e3`
- Dashboard artifact slug: see `state/dashboard.json`

Buffer limits on this account (free plan, verified 2026-12-13): **10 scheduled posts across the whole account** (not per channel), 3 channels, no draft cap seen (28 posts held fine). Metrics Buffer returns: views, reach, likes, comments, shares, saves (Instagram only), engagement rate, total and average watch time. Not available: profile visits, follows, link clicks, completion rate.

---

## 0. Set up (every run, fresh machine)
```
git clone --depth 1 https://github.com/ownedbyvanta/kyro-media /home/claude/kyro-media   # if not already there
cd /home/claude/kyro-media && bash engine/setup.sh
```

## 1. Controls from the dashboard
- `db_get` the doc `settings/main` on the dashboard artifact (slug in `state/dashboard.json`). If it exists, merge it over `state/settings.json` and save. The dashboard wins. **Exception:** `kyroStatsKey` (a key for Kyro's signup numbers) is never written to `state/` or anywhere in git: keep it only in memory for step 7.
- If `paused` is true: skip steps 4, 5 and 6 (no new videos, nothing newly scheduled), but still do 2, 3, 7, 8 and 9.

## 2. Requests from the dashboard
`db_list` the collection `requests`. For each doc with `status: "open"`:
- `withdraw` (video id): delete that video's Buffer posts if they're still draft or scheduled (`delete_post`), then set the item's status to `withdrawn`.
- `reschedule` (free text): find the post, and if the new time is valid (future, within the per-day limits) use `edit_post` with `mode: customScheduled`.
- `make` (topic): add it to `state/strategy.json` → `ideas`, and use it in today's production if it fits.
- `note`: add it to `state/strategy.json` → `lessons` as `{"text", "at", "from": "owner"}`.

Then `db_write` the doc with `status: "done"` and a short `result`, and append `{at, kind, text, result}` to `state/requests.json`.

## 3. Snapshot Buffer and collect metrics
- `list_posts` with status `[scheduled, sending, draft, error]`, `first: 100`, sorted by dueAt. Save it to `state/buffer.json`: if the tool saved the result to a file (a "persisted-output" path), copy that file. Otherwise write a compact JSON list with just `id`, `channelId`, `status`, `dueAt`, `createdAt` and `assetId` (the first asset's id) for each post. The engine reads either.
- `list_posts` with status `[sent]`, `includeMetrics: true`, `createdAt.start` = 21 days ago, `first: 100`. Save it to `state/sent.json` (same rule: copy the persisted file; otherwise a compact list that also keeps each post's `metrics`, `metricsUpdatedAt`, `sentAt` and `assets[].video.durationMs`).
- `python3 engine/engine.py import-legacy state/buffer.json` and `... import-legacy state/sent.json` (adopts posts made outside the engine; safe to repeat).
- `python3 engine/engine.py metrics state/sent.json`

## 4. Make today's videos
1. `python3 engine/engine.py brief` decides how many videos to make and which foundation each one belongs to (`make`: a list like `["A", "C"]`). Make exactly that many. Skip production for the day only if Buffer already holds at least twice `draftTarget` draft posts on platforms that aren't on hold (the backlog is big enough; drafts waiting on a held platform don't count).
   - **A** (repeat what works): take the strongest pattern in `topLast7Days` (format, hook style, character pairing, mood) and make a **new** video in that pattern: a different situation, feature, setting or joke. Never the same video with new words. Set `parent` to the video it builds on.
   - **B** (series and expansions): continue an active series in `series` (next episode, recurring characters, a follow-up on a question a past video raised) or start a new series when a concept clearly has legs. Set `series` and `episode`. Never continue a series flagged `retire`.
   - **C** (experiments): use a format from `formatsNotTriedIn30Days`, or invent a new one (add it to `engine/catalog/formats.json`).
   - While there's little data (`dataNote` says so), lean on variety: try different formats, moods and lengths, and note what each one is testing in `concept`.
2. **Research before writing.** Read `learn/state/trends.json` first: the Learn engine's scout lists timely Discord topics there, each with its source (read it only; never write to `learn/`). A trend is a starting point, not a fact: open its source before a script relies on it. Then do at least one WebSearch for something timely (Discord changes, problems server owners complain about, a trend in Discord or tech TikTok) and use it if it fits. Any new factual claim needs a source you fetched. Add it to `state/facts.json` as `{claim, value, source, checked: today, kind}` before a script uses it.
   **Trend check** (every video, see `engine/studio/TRENDS.md`): look at the calendar for the next 7 days and do one search for films,
   major games or big updates out this week. Pick one theme or none, use only its format or mood (never names, logos, characters
   or footage), and note the theme (or "none") in the run summary.
3. **Hook first** (see `engine/studio/HOOKS.md`): write the opening line and pick its hook type before anything else, then plan the
   flow from it (second hook at 3-6 s, proof beats, payoff around 70%, CTA in the last 5-8 s). Within the first 5 s the screen must
   say Kyro is a **free, no-code Discord bot maker** (facts `kyro_free`, `kyro_no_code`), worked into the hook, and both captions
   mention the free plan. Voice it with ElevenLabs where credits
   allow (`engine/studio/ELEVENLABS.md`), but only after `python3 engine/voice.py check` says `"download": true`;
   otherwise Kokoro, and generate nothing on ElevenLabs.
   Write each script to `engine/scripts/<YYYY-MM-DD>-<slug>.json` following **Script format** below. Then `python3 engine/engine.py add engine/scripts/<file>.json`.
4. Render: `cd engine && python3 render.py scripts/<file>.json ../out/<id>.mp4`
5. Check: `python3 qa.py ../out/<id>.mp4 scripts/<file>.json ../state/facts.json`. If it fails, fix the script (shorten lines, fix claims, adjust length) and re-render, at most twice. Then look at 3 stills yourself (`ffmpeg -ss <t> -i ... -frames:v 1 x.png` and Read them) for glitches: text running off screen, overlapping elements, unreadable captions. Record it: `python3 engine.py set <id> qa '<qa json>'` and set `status` to `rendered` or `qa_failed`.

## 5. Upload as drafts (idempotent)
For each video with `status: rendered` and no Buffer post ids yet:
1. `python3 engine/publish.py relay ../out/<id>.mp4 [more...]` prints public URLs.
2. `upload_asset` with `url` and `name: <id>.mp4`. Wait until its status is `ready` (`list_assets`).
3. Create the **TikTok draft**: `create_post` with `channelId` TikTok, `schedulingType: automatic`, `saveToDraft: true`, `text` = `captions.tiktok`, `assets: [{video: {id}}]`, `metadata.tiktok: {isAiGenerated: true}`.
4. Create the **Instagram draft**: same with `channelId` Instagram, `text` = `captions.instagram`, `metadata.instagram: {type: "reel", shouldShareToFeed: true, isAiGenerated: true}`.
5. Check that both returned `status: "draft"`. Record each right away (so a crash can't cause duplicates):
   `python3 engine/engine.py set <id> posts.tiktok '{"id": "...", "status": "draft", "assetId": "..."}'` (same for instagram), plus `video` (the asset's `source` URL), `thumbnail`, `uploadedAt` and `status: "uploaded"`.
6. Afterwards: `python3 engine/publish.py clear`.

## 6. Keep the schedule full
- Refresh `state/buffer.json` (as in step 3) and run `python3 engine/engine.py queue state/buffer.json`.
- For each action: `edit_post` with `postId`, `mode: "customScheduled"`, `dueAt` from the action, and `saveToDraft: false`. Check the response says `scheduled` with that `dueAt`. Then set `posts.<platform>.status` to `scheduled` and `posts.<platform>.dueAt` on the library item (find it by post id).
- The planner leaves drafts on held platforms (`scheduleHold`) alone; never schedule one by hand either.
- The planner never goes over the 10-post cap or 2 posts a day per platform, only starts a video when every platform it's going to fits, and pairs TikTok and Instagram in the same slot where possible. Trust it; don't schedule anything it didn't list.

## 7. Weekly review (Mondays, or when the run is the weekly one)
1. **Where signups really come from.** If the dashboard settings doc has `kyroStatsKey`, `WebFetch` `https://kyrohosting.xyz/api/public/marketing-stats?key=<kyroStatsKey>` (read-only counts, nothing personal) and save the JSON, **without the key**, to `state/signups.json`. It lists signups by source for 7 and 30 days, with how many of them made a bot (`made_bot`) or paid (`paid`). Sources look like `tiktok`, `instagram`, `youtube`, `google`, `referral`, `direct`, `unknown`. A 401 means the key was replaced: say so in the report and skip this. Then `python3 engine/engine.py weekly` gives per-platform numbers by format, foundation, series, characters and mood, plus the best and worst videos, and (when `state/signups.json` exists) a signups-by-source table next to the views.
2. Write `state/reports/<YYYY>-W<ww>.md`. Start with **what actually brought people in**: signups per platform from `state/signups.json`, and the share that went on to make a bot. Views that don't turn into signups count for less than fewer views that do. Then answer, **separately for TikTok and Instagram**: best concepts, hooks, styles, character pairings and topics; which videos got meaningful engagement (shares, saves, watch time, not just views); what underperformed; what to repeat; what to drop; and which new experiments to run. Use numbers, and say plainly when there's too little data to conclude anything.
3. Update `state/strategy.json`: `lessons` (dated, short), `series` (start, continue, or add to `retired`), `ideas`. When choosing next week's topics and the share between platforms, weigh signups (and bots made) above views. Only change `allocation` in `state/settings.json` when there are at least 10 measured videos per platform. Move at most 10 points a week, and write the change into both the report and the dashboard settings doc (`db_write settings/main`).
4. Re-verify every competitor fact in `state/facts.json` (search, then fetch the source). Update `checked`, or remove the fact if it changed or can't be confirmed.

## 8. Dashboard
1. For each video rendered this run that passed QA: make a thumbnail, `ffmpeg -loglevel error -y -ss 1.2 -i out/<id>.mp4 -frames:v 1 -vf scale=360:-1 -q:v 4 out/<id>.jpg`, then `python3 engine/engine.py set <id> mediaFile '"media/<id>.mp4"'` and `... thumbFile '"media/<id>.jpg"'`.
2. `python3 engine/build_dashboard.py`
3. Republish to the dashboard artifact (slug in `state/dashboard.json`): `list_files` first, then `publish_files` with `mode: "patch"`, `files` = `data.json` (`as: "data.json"`) plus this run's `out/<id>.mp4` and `out/<id>.jpg` (`as: "media/<id>.mp4"` / `"media/<id>.jpg"`). The page can't load anything from other sites, so previews only work for files published this way.
4. Keep the artifact lean: if it holds more than 60 videos, pass the oldest ones in `remove` (both .mp4 and .jpg) and set their `mediaFile`/`thumbFile` to null.

## 9. Save and log
Append to `state/runs.json`: `{"at", "kind": "daily"|"weekly", "ok", "summary", "made", "uploaded", "scheduled", "errors": [...]}`. Then commit everything except `out/` and models to `main` and push (`git -c push.negotiate=true push`). If the push is rejected, pull with `--rebase` and push again.

---

## Creative styles
Read `engine/studio/PLAYBOOK.md`, `HOOKS.md`, `TRENDS.md` and `ELEVENLABS.md` (same folder) before writing anything. `brief` lists them under `readFirst`. Every video is made with a studio style (`engine/studio/s_*.py`); the basic
character renderer (`render.py`) is retired for new videos. Follow the playbook's rotation rules (no repeat of the last 3 styles,
hooks or 4 topics; a brand-new style at least every third run). Never put dashboard screenshots in a video: draw big mock UI instead. Also rotate styles, hook types and topics, and record `style`, `hookType` and `music` on the library item so the
weekly review can compare them. Studio videos are checked with ffprobe and loudness (see PLAYBOOK) instead of `qa.py`'s script checks,
but every claim still needs a verified fact.
Production for a studio video: write `engine/studio/s_<style>.py` (or a copy for a new style), preview with `stills(...)` and look at the
sheet, render with `python3 s_<style>.py ../../out/<id>.mp4`, check format and loudness (-16 to -14 LUFS), then register it in
`state/library.json` with the same fields as the `ad-*` items (id, title, foundation, format `studio:<style>`, style, hookType, topic,
music, length, script, qa, posts). Post captions follow the same TikTok/Instagram rules as before.

## Script format
```json
{
  "id": "2026-12-14-cancel-sub",
  "title": "Cancel your bot subscription",
  "foundation": "A | B | C",
  "format": "robot_vs_human (a key in engine/catalog/formats.json)",
  "series": "optional series name", "episode": 2, "parent": "optional id it builds on",
  "topic": "pricing | anti-nuke | tickets | branding | ...",
  "concept": "one or two sentences: the idea and what this video is testing",
  "hook": "on-screen hook, max 70 characters, readable in 1 second",
  "mood": "chill | hype | tense | news",
  "cast": { "kyro": {"char": "robot", "voice": "kyro"}, "dev": {...copy from engine/catalog/characters.json...} },
  "scenes": [
    {"env": "bedroom | studio | city | brand", "desk": true, "positions": {"dev": "left", "kyro": "right"},
     "beats": [
       {"who": "kyro", "line": "Spoken line (max ~14 words)", "mood": "normal|happy|surprised|angry|wink|sad", "gesture": "point|wave|shrug|cheer|facepalm", "react": {"dev": "surprised"}},
       {"who": "dev", "line": "...", "overlay": {"type": "screenshot", "src": "overview-dark | analytics-dark | blocks-dark | branding-dark | features-dark | market-dark", "caption": "..."}},
       {"overlay": {"type": "price", "title": "Price check", "rows": [{"name": "Bot Studio for Discord", "price": "$9.99", "note": "Steam, Windows app", "fact": "dbs_price"}, {"name": "Kyro", "price": "$0", "note": "Free plan", "highlight": true}], "source": "Steam store page · checked Dec 13, 2026"}, "hold": 3},
       {"overlay": {"type": "logo", "text": "Make your own Discord bot", "url": "kyrohosting.xyz", "sub": "Free to start · no code"}, "hold": 2.4, "sfx": "ding"}
     ]}
  ],
  "claims": [{"text": "Kyro has a free plan", "fact": "kyro_free"}],
  "captions": {
    "tiktok": "lowercase, casual, 1-2 short lines that mention it's free + kyrohosting.xyz + 5 hashtags",
    "instagram": "Sentence case. Hook line, 2-3 short lines of value (one says it's a free, no-code bot maker), CTA with 'kyrohosting.xyz (link in bio)', 8-9 hashtags"
  }
}
```
Overlay types: `text` (big words), `screenshot` (real Kyro dashboard), `price` (every non-Kyro row needs `fact`; the price must appear in that fact's `value`), `chat` (`messages: [{name, text, bot?, color?}]`), `code` (`lines`, `error_line`), `error` (`title`, `text`), `list` (`title`, `items`), `logo` (end card, required as the last beat).
Voices: `kyro`, `narrator`, `dev`, `girl`, `reporter`, `support`, `boss`, `friend`. A beat with `who: "narrator"` has no character on screen.

**Writing well:** open on the conflict or the payoff within the first line (no "Hey guys", no intro), and say on screen within 5 s that Kyro is a free, no-code Discord bot maker. Short lines, real situations server owners recognise, a joke or a turn every few seconds, and a clear payoff showing the product. 15–45 s. End on the logo card. Keep each recurring character's personality from `characters.json`.
