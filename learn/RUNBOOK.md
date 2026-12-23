# Kyro Learn article engine: runbook

Scheduled runs follow this file. There are two kinds:
- **Engine run** (4 times a day): scout for topics; once a day also write drafts; on Mondays also re-check live articles.
- **Sync run** (every few hours, needs the owner's laptop): copy new drafts to the owner's PC and refresh the site snapshot.

The engine finds topics and writes drafts for **Kyro Learn** (kyrohosting.xyz/learn, articles for Discord server owners).
Drafts are files in `learn/drafts/`. The sync run copies them to the owner's PC; they reach Kyro with the owner's next
manual deploy, Kyro's API puts them in the Owner portal's review queue, and only the owner's approval publishes them.

**Hard rules (never break these):**
- Never publish, and never write to kyrohosting.xyz or Kyro's server in any way. The only outputs are files in `learn/`
  (and, in sync runs, the drafts folder on the owner's PC).
- Facts only from pages you opened with WebFetch during the run. No invented numbers, quotes, people, case studies or
  "we tested" claims. Every price, percentage or number of 100 or more has a `=== facts` line with its source.
- Kyro appears only in the article's one Kyro box. Never state Kyro's free limits, plan limits, prices or how abuse is
  detected. Bots made with Kyro never mention Kyro.
- Only save drafts that pass `check`. Never edit `check`'s rules (`learn/engine/vendor/learn.ts` comes from Kyro's code)
  to get a draft through.
- One search phrase per page. A topic an existing page covers becomes a note in the run summary ("suggest updating
  /learn/x"), not a new draft.
- Articles don't become videos. The only link to the kyro-media ad engine is `learn/state/trends.json`, which this engine
  writes and kyro-media reads. Never read or change kyro-media's own files (`engine/`, `state/`, `dashboard/`).
- Never overwrite a draft file on the PC that the owner edited (`sync compare` says `edited`). There's no way to delete
  files on the PC; never try.
- If something fails, log it (step 7) and carry on with what still works.

Commands below run from the repo root. The engine's state is in `learn/state/` (`ideas.json`, `drafts.json` the ledger,
`site.json` the site snapshot, `trends.json`, `synced.json`, `runs.json`, `settings.json`).

---

## Engine run

### 0. Set up
```
git clone --depth 1 https://github.com/ownedbyvanta/kyro-media /home/claude/kyro-media   # if not already there
cd /home/claude/kyro-media && git pull --rebase -q && node -v && node --test learn/engine/test_learn.mjs 2>&1 | tail -3
```
Node must be 22.18 or newer (the checks are TypeScript run directly). The tests must pass; if they don't, log it and stop.

### 1. Brief
`node learn/engine/learn.mjs brief`. It returns `mode`, how many drafts to `write` and which ideas (`writeIdeas`),
`fastLane` (an urgent idea to draft now), `weeklyRefresh`, `backlog` and `warnings`. Do what it says, no more. If
`paused` is true, scout only.

### 2. Live check (only when `mode` is `scout+write`)
WebFetch `https://kyrohosting.xyz/learn/feed.xml` with the prompt "List every <link> URL in this feed, one per line,
exactly as written." Pass the URLs to `node learn/engine/learn.mjs live <url> <url> ...`. This tells the engine which of
its drafts are live (so the backlog shrinks) and which articles can be linked as related. The address is in the task's prompt so WebFetch can open it. If the page doesn't exist yet (Learn not deployed), skip this.

### 3. Scout (every run; keep it light: about 4-6 searches, 3-6 pages opened)
Look for what Discord server owners need right now:
- **Discord itself:** `discord.com/blog`, Discord's support "what's new" and release notes, the developer change log
  (`discord.com/developers/docs/change-log`), safety and policy updates. Search e.g. "Discord update <month year>".
- **Community questions:** r/discordapp, r/discord_bots, r/DiscordModeration and similar; repeated questions and problems
  (raids, scams, permissions, onboarding, growth).
- **Search demand:** "People also ask" style questions around Discord server management.
- **Kyro:** new entries on `kyrohosting.xyz/changelog` (for the Kyro box only, never as an article's subject).

Open every page you use. WebFetch only opens addresses that came from a search result (or this task's prompt), so find a page with WebSearch before fetching it, even an official Discord support article linked from another Discord page. For each good topic: `node learn/engine/learn.mjs idea add '<json>'`:
```json
{"title": "Discord slowmode: the right setting for each channel", "topic": "moderation",
 "keyword": "discord slowmode settings", "kind": "how-to | discord-update | template | kyro-data | comparison",
 "angle": "what the article argues or answers, one sentence",
 "original": "what it adds that the top results don't (template, decision table, clearer steps)",
 "signals": [{"source": "reddit", "url": "https://...", "note": "asked 3 times this week"}],
 "scores": {"demand": 0-5, "fresh": 0-5, "fit": 0-5, "competition": 0-5}, "urgent": false}
```
Scores: **demand** how many server owners search or ask this (5 = asked everywhere, constantly); **fresh** how new it is
(5 = Discord changed it this week, 0 = timeless); **fit** how well it serves Kyro's audience of server owners who could use
their own bot (5 = moderation/security/tickets/branding problems); **competition** how good the current top results
already are (5 = excellent answers exist). Mark `urgent` only for a Discord change from the last 72 hours that affects
most server owners. The engine merges duplicates and marks ideas an existing page already covers (`covered`): don't fight
it. Skip ideas that would only work as news (no lasting search value) unless they're urgent.

For anything timely (a Discord change, a scam or raid wave, a trend people are talking about), also
`node learn/engine/learn.mjs trend add '{"title": "...", "note": "one line on why it matters to server owners", "topic": "...", "source": "https://..."}'`.
That's the trend feed kyro-media reads.

### 4. Write (when `write` > 0 or `fastLane` isn't empty)
Read `learn/WRITING.md` and two articles from `learn/state/examples.json` first. For each idea in `writeIdeas` (and the
`fastLane` one):
1. Research: open at least 3 pages (step 3's sources first). Keep the facts with their URLs.
2. Write `learn/work/<slug>.md` in the format in WRITING.md (`idea:` = the idea id).
3. `node learn/engine/learn.mjs check learn/work/<slug>.md` and fix every problem. Up to 3 rounds; if it still fails,
   `idea set <id> new "<what blocked it>"` and move on.
4. Read the draft once as the owner would: is the first paragraph the answer? Is every step current? Would it make sense
   with the Kyro box removed? Then `node learn/engine/learn.mjs save learn/work/<slug>.md` (add `--fast` for the fast
   lane). It writes `learn/drafts/<slug>.json`, the exact file Kyro imports.

### 5. Weekly refresh (when `weeklyRefresh` is true)
Pick up to 3 live articles (`site.json` → `articles` and `live`) that weren't checked in the last 4 weeks (see
`learn/state/refresh.json`, a list of `{slug, checkedAt, finding}`). Open their main sources again. If Discord changed
something the article says (a menu, a limit, a feature), note exactly what and where in `refresh.json` and in the run
summary as "Update suggested". The owner edits live articles in the Owner portal; the engine never writes a new draft for
an existing address (Kyro would skip it anyway).

### 6. Summary
End the run with a short message for the owner: ideas added (with scores), drafts saved (title, slug, why it's worth
publishing), updates suggested, warnings from `brief`. If a draft was saved, remind them it reaches the review queue after
it's on their PC and they deploy. If nothing happened, say so in one line.

### 7. Log and save
`node learn/engine/learn.mjs log '{"kind": "engine", "ok": true, "summary": "...", "ideas": n, "drafts": ["slug"], "errors": []}'`.
Then commit only `learn/` and push:
```
git add learn/ && git commit -qm "Learn run <YYYY-MM-DD HH:MM>: <short summary>" && git -c push.negotiate=true push -q
```
If the push is rejected, `git pull --rebase -q` and push again. Never add files outside `learn/`.

---

## Sync run (the owner's laptop)

The task has the owner's PC folders attached. If the device tools are missing or can't reach the computer, log it and
stop: the next sync run tries again.

1. **Set up** as in step 0 (tests can be skipped).
2. **Find the folder.** `get_device_info`; the drafts folder is `settings.pcDraftsDir` in `learn/state/settings.json`
   (default `C:\Users\LitJo\OneDrive\Desktop\FantoCodes\BiggerProjects\Kyro\apps\web\content\learn\drafts`).
3. **List it:** `device_list_dir` on that folder. Save the JSON result to `/tmp/pc.json`.
4. **Plan:** `node learn/engine/learn.mjs sync plan /tmp/pc.json` → `write` (not on the PC), `stage` (on the PC, but the
   engine has a newer version). If `stage` isn't empty, `device_stage_files` those PC files, then
   `node learn/engine/learn.mjs sync compare <the folder the staged files landed in>` → `write` (PC copy untouched, safe to
   update), `same`, `edited` (the owner changed it: leave it, mention it in the summary).
5. **Copy:** for everything to write (plan `write` + compare `write`):
   `node learn/engine/learn.mjs sync prepare /mnt/user-data/outputs/learn-drafts <name>... --listing /tmp/pc.json` prints
   the entries for `device_commit_files` (at most 50 per call; overwrites carry `expectedMtimeMs`). Commit them, then
   `node learn/engine/learn.mjs sync done <each written name>`. A rejected file stays unsynced and is retried next run.
6. **Refresh the site snapshot** when `site.json`'s `generatedAt` is more than 20 hours old: `device_stage_files` the
   files in `...\Kyro\apps\web\src\seo\` that end in `.js` (articles, data, features, tools, site and the index files)
   and `...\Kyro\packages\shared\src\learn.ts`, then
   `node learn/engine/learn.mjs snapshot-from <staged seo folder> <staged learn.ts>`. This keeps the engine's list of
   pages, docs and built-in articles, and its checks, identical to the owner's code.
7. **Log and save:** `log '{"kind": "sync", "ok": true, "summary": "...", "written": [...], "edited": [...], "errors": []}'`,
   then commit `learn/` and push as in step 7. Only message the owner if files were written, an edited copy was found,
   or something failed.
