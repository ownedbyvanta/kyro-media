# Writing a Kyro Learn article

Kyro Learn articles help Discord server owners fix real problems. Each one has to be the most useful page a server owner
can find for its question, and still make complete sense if every mention of Kyro were removed. Read two of the built-in
articles in `learn/state/examples.json` before writing: they are the house style.

## What makes a draft worth writing
- **One question, one search phrase.** The idea's `keyword` is what someone types into Google. The article answers it in
  the first paragraph, then goes deeper. Never target a phrase another page already owns (`check` refuses it).
- **Something original.** A template people can copy, a decision table, a clearer step-by-step than the top results, or
  Kyro's own aggregated numbers (only when the owner has provided them). The idea's `original` field says which; if the
  draft doesn't deliver it, don't save it.
- **Current and correct.** Discord changes its menus and limits. Every instruction must match the current Discord help
  pages, which you open while researching. When a Discord help page and a forum post disagree, the help page wins.

## Research
- Open at least three pages with WebFetch before writing. Prefer, in order: Discord's own support, blog and developer
  pages; the official pages of any service you name; well-known publications. Reddit and forums show what people ask,
  but they are never the source for a fact.
- Write down each fact with the page it came from as you go. Every price, percentage or number of 100 or more in the
  article needs a line under `=== facts` (`claim containing the number | url`), and that url must be in `=== sources`.
- Never invent statistics, quotes, people, case studies, testimonials or "we tested" claims. The byline is "Kyro team"
  and the about page says the articles are researched and drafted with AI and checked by a person.
- Never state Kyro's free limits, plan limits, prices or how abuse is detected. Never claim a Kyro feature you haven't
  confirmed on kyrohosting.xyz (its docs pages are in `learn/state/site.json`).

## Shape
1. **First paragraph:** the direct answer in 2-4 sentences. No "In this article", no scene-setting.
2. **Body:** `##` sections that follow the reader's order of doing things. Use numbered steps for procedures (`:::steps`),
   a table when comparing options, a `:::template` block for anything people will copy, and a `> note` for a warning
   that matters.
3. **One Kyro box** (`:::kyro Title | /path | Button label`), placed at the step where Kyro honestly helps. Its text says
   what the reader can do with their own branded bot, in one or two sentences, with no numbers, prices or limits. The
   path must be a real page from `site.json` (`routes`): usually a feature page or a docs page. Nowhere else in the
   article mentions Kyro.
4. **FAQ:** 3-5 real follow-up questions (the "People also ask" style), each answered in 1-3 sentences.
5. **Sources:** every page you relied on, `Label | https://...`. At least two outside Kyro.
6. **Related:** 1-3 existing articles (`site.json` → `articles`, plus `live`). **Docs:** 1-3 Kyro docs pages that fit.

Length: as long as the question needs, usually 700-1,400 words. Short sentences, plain words, second person ("you").
Sentence case headings. No filler phrases (`check` lists the banned ones), no hype, no emoji.

## Metadata
- `title`: what the searcher typed, made readable, ending with ` | Kyro Learn`, 90 characters at most.
- `description`: 110-165 characters, says what the reader gets.
- `h1`: the headline on the page (can differ from the title). `summary`: one line under it.
- `slug`: lowercase words joined by hyphens, close to the keyword, no dates (articles get updated).
- `topic`: moderation, security, growth, building-bots or discord-updates.

## The file (`learn/work/<slug>.md`)
```
slug: discord-slowmode-settings
topic: moderation
keyword: discord slowmode settings
idea: i-20261223-4
title: Discord slowmode settings for every kind of channel | Kyro Learn
description: Which slowmode value to use in chat, media and support channels, and how to set it on desktop and mobile.
h1: Discord slowmode: the right setting for each channel
summary: Pick a slowmode value by channel type, then set it in a few taps.
related: how-to-stop-discord-raids
docs: getting-started

=== body
First paragraph that answers the question...

## Section heading
Text with a [link to a page](/docs/getting-started) or **bold**.

:::steps
Open channel settings | Right-click the channel and choose Edit Channel.
Set slowmode | Drag the Slowmode slider to the value you want.
:::

:::table
| Channel | Slowmode |
| General chat | 5 seconds |
:::

:::template Slowmode announcement
We've turned on slowmode in #general...
:::

:::kyro Run it with your own bot | /discord-moderation-bot | See moderation
Give your moderators their commands on a bot with your own name and avatar.
:::

=== faq
Q: Does slowmode apply to moderators?
A: No. Members with Manage Channel or Manage Messages permission aren't affected.

=== sources
Discord: Slowmode | https://support.discord.com/hc/en-us/articles/...

=== facts
Slowmode can be set up to 6 hours | https://support.discord.com/hc/en-us/articles/...
```
Body format: blank line between paragraphs; `##`/`###` headings; `- ` bullets; `1. ` numbered lists; `> ` note;
fenced `:::steps` (one `Title | text` per line), `:::table` (pipe rows, first row is the header), `:::template Title`,
`:::kyro Title | /path | Button`, each closed by `:::`. Internal links are `[text](/path)` and must exist.
