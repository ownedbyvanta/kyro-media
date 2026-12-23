slug: discord-web-presence-settings
topic: discord-updates
keyword: discord web presence settings
idea: i-20261223-1
title: Discord Web Presence Settings: Keep Server Chats Out of Search | Kyro Learn
description: Messages from Discoverable servers can now show up in web search. Here's what to check in Web Presence, channel by channel, and how to tell members.
h1: Discord Web Presence: what to check now that server messages can show up in search
summary: Which channels to keep on the web, which to switch off, and how to tell your members.
related: discord-server-rules-template, how-to-stop-discord-raids
docs: moderation, safety

=== body
If your server is Discoverable, messages from its public channels can now appear on its Server Web Page and in web search. You decide which channels take part in **Server Settings > Community > Web Presence**, and if you never open that page, every public channel stays on. Take ten minutes to go through it: keep the channels where answers help newcomers, switch off the ones where members chat casually, and tell your members what you chose.

## What changed, and who it affects
Discord now gives every Discoverable server a public **Server Web Page**, a page on the web that describes the server so people can decide whether to join. If you never set one up, Discord publishes a default page from your Server Profile, and you can edit it at any time.

That page can carry two kinds of content from your server:

:::table
| Feature | What appears | Started |
| Channel Summaries | Automated summaries of active conversations in your public channels | November 16, 2026 |
| Channel Messages | Individual messages from public channels, which can also show up in web search | Mid-December 2026, rolling out gradually |
:::

A few limits apply to both. Usernames and avatars are never shown next to summaries or messages. Messages sent before mid-December 2026 are never included. Private servers, DMs and group DMs aren't part of it, and neither are Community servers that aren't Discoverable. If your server isn't Discoverable, none of this applies to you.

## Check your Web Presence settings
:::steps
Open Web Presence | On desktop or in a browser, open your server's menu, go to **Server Settings**, then **Community**, then **Web Presence**.
Decide on Channel Summaries | Choose which channels feed the summaries, or switch summaries off. Discord says the summaries are written by AI and may contain mistakes, so only leave them on where someone on your team will read them.
Decide on Channel Messages | Choose which public channels can have messages shown on the web, or opt every channel out.
Look at new channels | Public channels are included unless you opt them out, so check Web Presence whenever you add a public channel.
Tell your members | Post what you decided (there's a template below). Discord labels channels that can appear on the web, but a short announcement answers questions before they're asked.
:::

> Switching a feature off stops new content from appearing through it. It doesn't remove what was already published, so make these choices early.

## Which channels to keep on the web
Ask one question for each channel: would a stranger searching Google be glad to land on this, and would the people posting there expect it?

:::table
| Channel type | Messages on the web? | Why |
| Help and support, FAQ | Usually yes | Answers people search for, and they bring in members who need your server |
| Guides, tips, builds | Usually yes | Useful to strangers and written to be read later |
| Announcements | Optional | Already public in spirit, but they go stale quickly |
| General chat | Usually no | Casual talk, inside jokes and context strangers won't have |
| Off-topic, memes, media | No | Little value out of context, and people post more personally there |
| Venting, personal, support groups | Always no | People share things they wouldn't want searchable |
| Staff, appeals, reports | Always no | These should be private channels anyway |
:::

Summaries deserve the same care. A summary can drop the detail that made an answer right, such as "only on the old version", so keep summaries to channels where answers are stable, and correct outdated ones when you spot them.

## What your members control
Members have one switch for every Discoverable server they're in: **User Settings > Data and Privacy > Show my message content from Discoverable channels on web pages**. It's on by default except in the EU, the UK, Canada, Brazil, Australia and South Korea, where it starts off. Teen members are excluded from Channel Messages and can't turn it on until they're adults.

Turning the switch off only affects messages sent afterwards. Messages sent while it was on stay up unless the member deletes them in Discord. The switch also doesn't cover Channel Summaries; those stay under your control as an admin.

:::template Announcement for your members
📣 About Discord's new Web Presence feature

Discord can now show messages from some public channels of Discoverable servers on the web, including in search results. Here's what we chose for this server:

✅ Can appear on the web: #help, #guides
🚫 Never on the web: #general, #off-topic, #media, and every private channel

Usernames and avatars are never shown. Messages sent before mid-December 2026 are never included.

Don't want your own messages on the web? Go to User Settings > Data and Privacy and turn off "Show my message content from Discoverable channels on web pages". It covers every server you're in, and it applies to messages you send after you switch it off.

Questions? Ask in #help or open a ticket.
:::

## If you'd rather not be on the web at all
Turning off both Channel Summaries and Channel Messages stops new content, but your Server Web Page itself stays live while the server is Discoverable. To remove the page, turn Discovery off in **Server Settings > Access > Discoverable**. Your server goes back to being an invite-only Community server and its Server Web Page comes down, though search engines can take a while to drop old results.

Leaving Discovery also means people can no longer find and join your server without an invite, so weigh that against what you'd gain from keeping a few helpful channels public.

:::kyro Keep your public channels clean | /discord-moderation-bot | See moderation
Public channels now reach people outside your server, so spam and scam links there matter more. Your own branded bot can moderate those channels for your team.
:::

=== faq
Q: Will old messages from my server show up in Google?
A: No. Discord says messages sent before mid-December 2026 aren't shown on the web, whatever your settings are.

Q: Does this affect servers that aren't Discoverable?
A: No. Only Discoverable servers have Server Web Pages and can have messages shown on the web. Private servers, DMs, group DMs and Community servers that aren't Discoverable aren't included.

Q: Are usernames shown next to messages?
A: No. Discord says usernames and avatars aren't shown with Channel Summaries or Channel Messages.

Q: If I turn Channel Messages off, are published messages removed?
A: Not automatically. Turning a feature off stops new content; content that was already published can stay until it's removed, for example by deleting the message in Discord.

Q: Can members opt out in just one server?
A: No. The member setting is a single switch in User Settings > Data and Privacy that covers every Discoverable server they're in.

=== sources
Discord blog: Making content from Discoverable Servers easier to discover | https://discord.com/blog/making-content-from-discoverable-servers-easier-to-discover
Discord Town Hall announcement: Answers in Discoverable Servers are getting easier to find on the web | https://discord.com/announcements/889960284020699156/1564684072683577474
TechRepublic: Discord messages are coming to web search, settings to check | https://www.techrepublic.com/article/news-discord-messages-web-search-privacy-settings/

=== facts
