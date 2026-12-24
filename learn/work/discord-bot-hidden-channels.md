slug: discord-bot-hidden-channels
topic: building-bots
keyword: discord bot hidden channels obfuscation
idea: i-20261224-7
title: Discord bot sees ___hidden___ channels? Channel obfuscation explained | Kyro Learn
description: Why bots now see private channels as ___hidden___ or not at all, which bot features break, and how to give a bot View Channel where it needs it.
h1: Why your Discord bot sees ___hidden___ channels
summary: Discord now hides channels from bots that can't view them. Here's what breaks and how to fix it per channel.
related: discord-bot-permissions-explained, how-to-stop-discord-raids
docs: invite-permissions, getting-started

=== body
If a bot in your server shows a channel called `___hidden___`, or acts as if a private channel doesn't exist, it doesn't have the View Channel permission there. Since November 16, 2026, Discord hides channels from every bot that can't view them, the same way it already hid them from members. The fix is to give the bot's role View Channel on the channels it needs, and nothing more.

## What changed
Discord calls this channel obfuscation. It announced the change in August 2026 for testing and turned it on for all bots in November 2026. For any channel a bot can't view:

- Discord still tells the bot the channel exists, but its name is replaced with `___hidden___`, other sensitive details are removed, and the channel is marked with a "channel obfuscated" flag.
- When the bot asks Discord for a list of your server's channels, those channels are left out entirely.
- As soon as the bot is given access, Discord sends it the full channel details again.

Before this, bots could see the names and settings of channels they had no access to. Now a bot only sees what a member with the same permissions would see. It's a privacy fix: a private staff channel's name and settings no longer leak to every bot in the server.

## Which bots are affected
Bots that only work in channels they can already view keep working as before. Discord's own note says so. Commands still work too, because the details Discord sends with a slash command aren't hidden.

The bots that notice are the ones that look at every channel in the server:

:::table
| Bot feature | What you might see |
| Server backups | Backups that are missing private channels, or channels named ___hidden___ |
| Logging | Log entries that mention ___hidden___ instead of a channel name |
| Permission reports and audits | Private channels missing from the report, or shown with no useful settings |
| Stats and channel counters | Fewer channels counted than your server has |
:::

There's no error message in most of these cases. The bot simply has less to work with, so check its output after any change to private channels.

> A bot with the Administrator permission isn't affected, because Administrator bypasses every channel override. Don't give a bot Administrator just to fix this. If that bot is ever compromised, it can do anything in your server.

## How Discord decides what a bot can view
A bot is a member with a role, so the normal permission rules apply. Channel settings override server settings, and they're applied in this order: @everyone, then roles, then the specific member. A deny for @everyone hides the channel unless one of the bot's roles, or the bot itself, is allowed View Channel on that channel.

Two more rules from Discord's permission docs explain most surprises:

- Without View Channel, the bot loses every other permission in that channel too, even ones its role has server-wide.
- A category counts as viewable if the bot can view any channel inside it. A visible category doesn't mean the bot can see every channel in it.

## Give a bot access to a private channel
Do this only for the channels the bot needs. A logging bot needs your log channel and the channels it logs, not your staff chat.

:::steps
Open the channel's settings | Hover over the channel and click the cog icon.
Go to Permissions | Select the **Permissions** tab on the left.
Add the bot | Click the plus sign and add the bot's role (or the bot itself). The search bar in channel permission overrides, added in Discord's December 14, 2026 update, finds it quickly.
Allow View Channel | Allow **View Channel**, plus anything the bot needs there, such as Send Messages or Read Message History.
Save and check | Save, then run the bot's command or check its output again. Discord sends the bot the full channel details as soon as access is granted.
:::

For a whole private category, set the permission on the category instead. Channels synced to the category pick it up. If a channel isn't synced, right-click it, choose **Edit Channel**, select **Permissions** and press **Sync Now**, or add the bot to that channel by hand.

## A checklist before you rely on a bot again
:::template Bot access checklist
- Which channels does this bot need to read? (Write them down.)
- Does its role have View Channel on each of them, either directly or through a synced category?
- Does it have Read Message History where it needs to read older messages?
- Is any of those channels out of sync with its category?
- Have I avoided giving it Administrator?
- Did I check its output (backup, log, report) after the change?
:::

If you run a backup bot, keep your last complete backup and make a fresh one once access is fixed. A backup made while channels were hidden from the bot won't contain them.

:::kyro Check what your own bot asks for | /docs/invite-permissions | Read the invite docs
If you run your own branded bot with Kyro, the invite docs show which permissions it requests, so you can decide which private channels to add it to.
:::

=== faq
Q: Why does my bot show a channel called ___hidden___?
A: The bot doesn't have View Channel on that channel. Since November 16, 2026, Discord replaces the names of channels a bot can't view with ___hidden___.

Q: Can I turn channel obfuscation off?
A: No. It's on for all bots. The fix is giving the bot View Channel on the channels it needs.

Q: Do slash commands still work in hidden channels?
A: Discord doesn't hide channel details in the data it sends with a command. Whether the bot can reply there still depends on its permissions in that channel.

Q: Should I give my bot Administrator so it sees everything?
A: Avoid it. Administrator bypasses every channel override, which also means a compromised bot could do anything in your server. Add the bot to the channels it needs instead.

=== sources
Discord Developer change log | https://docs.discord.com/developers/change-log?topic=HTTP+API
Discord Developer docs: Permissions | https://docs.discord.com/developers/topics/permissions
Discord: Setting Up Permissions FAQ | https://support.discord.com/hc/en-us/articles/206029707
Discord patch notes: December 14, 2026 | https://discord.com/blog/discord-patch-notes-december-14-2026

=== facts
Channel obfuscation went live for all bots on November 16, 2026 | https://docs.discord.com/developers/change-log?topic=HTTP+API
Channel obfuscation was announced in August 2026 | https://docs.discord.com/developers/change-log?topic=HTTP+API
Channel permission overrides got a search bar in the December 14, 2026 patch notes | https://discord.com/blog/discord-patch-notes-december-14-2026
