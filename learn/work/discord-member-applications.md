slug: discord-member-applications
topic: moderation
keyword: discord member applications
idea: i-20261223-4
title: Discord member applications: set up Apply to Join and review applicants | Kyro Learn
description: How to turn on Apply to Join, write application questions that filter bad actors, and review applicants without leaving gaps in your setup.
h1: Discord member applications: how to set up Apply to Join
summary: Switch your server to Apply to Join, ask the right questions, and review every applicant with a simple checklist.
related: how-to-stop-discord-raids, discord-server-rules-template, discord-bot-permissions-explained
docs: applications

=== body
Discord member applications let you approve every new member before they get in. Turn them on in the desktop app under **Server Settings > Access** by choosing **Apply to Join**, write your own questions, then review each application from the Members page, where you can approve, reject or interview the applicant. While an application is pending, the applicant can't see anything inside your server.

## Who should use Apply to Join
Applications add a step for every new member, so they suit servers where a bad join is costly: private communities, servers for a group that gets targeted, staff or team servers, and paid or invite-style groups. A large public server usually does better with Invite Only plus Rules Screening and AutoMod, because a person has to review every single application by hand.

:::table
| Join setting | How people get in | Good for |
| Invite Only | Any valid invite link (the default) | Most servers |
| Apply to Join | An application an admin or moderator approves | Private or targeted communities |
| Discoverable | Listed in Server Discovery | Community servers that meet Discord's eligibility rules |
:::

## Turn on Apply to Join
Discord is rolling the feature out gradually, so you may not see it yet. You can only switch it on from the desktop app; applicants can apply from desktop or mobile.

:::steps
Open Access settings | Click your server name in the top left, open **Server Settings** and choose **Access**.
Pick Apply to Join | Under "How can people join your server?", select **Apply to Join**.
Write your questions | Add the questions applicants must answer. Keep them short and specific (see the template below).
Choose where the link shows | Decide whether the application link appears on your server's per-server profile.
Check your invites | Open **Server Settings > Invites** and look for links that skip the application (explained below).
:::

## Questions that filter out bad actors
Good questions are easy for a real member to answer and hard to fake in bulk. Ask for something specific to your server, not "Why do you want to join?" alone. Each application also shows when the applicant joined Discord and when they applied, so you don't need to ask for their account age.

:::template Member application questions
1. How did you find this server? (Who invited you, or where did you see the link?)
2. What do you want to do here? Name one channel or activity you're interested in.
3. Have you read our rules? Tell us one rule in your own words.
4. Is there anything we should know before approving you (other accounts, past bans in partner servers)?
5. Optional: anything you'd like to ask us?
:::

Question 3 does most of the work. A real person can put one rule in their own words in a sentence, while a block of text copied straight from your rules channel is easy to spot.

## Reviewing applications
New applications show up as a notification next to the **Members** tab. Server admins and members with the **Kick Members** permission can review them, on desktop or mobile. For each application you have three choices:

- **Approve:** the applicant becomes a member.
- **Reject:** the applicant is told they were rejected. They can apply again later.
- **Interview:** message the applicant before you decide, for example to ask a follow-up question.

There's no deadline for a review, but an application that waits for days usually means a lost member. Applicants can't edit an application after sending it; they can withdraw it and send a new one.

:::template Reviewer checklist
- Is the Discord account brand new? If so, read the answers with extra care.
- Do the answers mention something real about this server?
- Is the rule in question 3 paraphrased, or copied word for word?
- Does the name, avatar or answer match a known spam or raid pattern?
- Unsure? Use Interview and ask one specific question instead of guessing.
- Post the decision and a one-line reason in your staff log channel.
:::

> If an application tab looks empty when you know applications exist, update your Discord app first. Discord's December 14, 2026 patch notes fixed the Pending, Rejected and Approved tabs sometimes showing no applications.

## Three gaps to close
Apply to Join is a gate, but it has side doors. Close these before you rely on it.

1. **Invites that skip the application.** Members with the Kick Members permission can create special invite links that bypass the application. Give Kick Members only to staff you trust, and check **Server Settings > Invites** regularly for links you don't recognise.
2. **Rejected isn't banned.** Rejecting someone doesn't stop them applying again. If an applicant is clearly a troll or a raider, ban them instead; a ban blocks reapplying.
3. **No shared record by default.** Interviews are messages with the applicant, not a channel your whole team can read. Decide where decisions get written down, such as a private staff log channel, so a second moderator knows why someone was turned away.

## Pair it with your other safety settings
Applications decide who gets in. They don't moderate what members do afterwards. Keep AutoMod and raid protection on, and if your server is a Community server, consider Rules Screening too: it makes members accept your rules (up to 16) before they can talk, react or DM other members.

:::kyro Run applications with your own bot | /discord-application-bot | See application forms
For staff applications and other forms that run inside your server, a Kyro bot can handle them under your own server's name and avatar.
:::

=== faq
Q: Who can review Discord member applications?
A: Server admins and members with the Kick Members permission. They can review on desktop or mobile.

Q: Can someone apply again after being rejected?
A: Yes. Rejecting an application doesn't block a new one. Ban the user if you don't want them to reapply.

Q: Can applicants see the server while they wait?
A: No. Applicants can't see server content while their application is pending.

Q: Why can't I find Apply to Join in my settings?
A: Discord is rolling it out gradually, and it can only be turned on in the desktop app under Server Settings > Access.

Q: Can applicants edit their application?
A: Not after sending it. They can withdraw it and submit a new one.

=== sources
Discord: Server Member Applications | https://support.discord.com/hc/articles/29729107418519
Discord: Rules Screening FAQ | https://support.discord.com/hc/en-us/articles/1500000466882
Discord patch notes: December 14, 2026 | https://discord.com/blog/discord-patch-notes-december-14-2026

=== facts
