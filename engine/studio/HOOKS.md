# Hooks and flow

Why: viewers decide in about 1.5-2 s whether to keep watching, most TikToks start muted, and TikTok says most of an ad's recall comes from the first 6 s. So the whole ad is planned backwards from the first frame.

## 1. Pick the hook first, then build the ad around it
Write the opening line before anything else. Every later beat must either pay off that line or raise its stakes. If a scene doesn't connect to the hook, cut it.

Hook types (pick one, or pair a curiosity gap with a visual pattern interrupt):
- Curiosity gap: "every mod in your server is at the movies tonight" (so who's watching?)
- Pattern interrupt: something on screen that doesn't belong in a Discord clip (a trailer, a ransom note, a crime scene)
- Bold claim, backed by a fact id: "you don't need a developer"
- Relatable pain: the chat at 3 AM with no mods
- Visual shock: the server getting nuked in frame 1

## 2. Say what Kyro is, early (added Dec 17, 2026)
Every ad says on screen, within the first 5 seconds, that Kyro is a **free, no-code Discord bot maker** (facts `kyro_free`, `kyro_no_code`).
- Work it into the hook or the second hook, not as a separate title card: "every mod is at the movies tonight... so who's watching?
  your own bot, free, no code" beats a slide that reads "Kyro: free bot maker".
- On screen counts (the mute test). Saying it out loud too is better.
- Don't lean on the word "hosting": kyrohosting.xyz reads like a web host. Say "bot maker" or "make your own Discord bot".
- Both captions mention the free plan too (for example "free to start, no code").
Why: an Instagram viewer answered a Kyro reel with "Vercel.com free btw", so they didn't know what Kyro is or that it's free.

## 3. Rules for the first 2 seconds
- Motion in frame 1. No logo, no greeting, no slow fade-in.
- The hook is written on screen from frame 1 (mute test: it must make sense with sound off).
- The subject (a Discord server) is recognisable in under 2 s.
- The voice starts by 0.3 s.

## 4. Flow map (15-35 s)
| Time | Beat | Job |
|---|---|---|
| 0-2 s | Hook | Stop the scroll, open a question |
| 3-6 s | Second hook | Raise the stakes or twist the first one (chaos, a countdown, "but then..."); free, no-code bot maker on screen by 5 s at the latest |
| middle | Proof | Fast beats, one per line of voice, each a small hook of its own; show progress (1/4, 2/4...) so people stay to the end |
| ~70% | Payoff | Answer the opening question, ideally with a joke or a cut in the music |
| last 5-8 s | Call to action | Product claim from facts.json, then kyrohosting.xyz on screen for at least 2 s |

## 5. Modular openings
Keep the body and the end card fixed and render 2-3 different first 5 seconds. When metrics come back, keep the opening that held viewers.

## 6. Check before rendering
- Read only the first frame: does it say what the video is about?
- By 5 s, has the screen said Kyro is a free, no-code Discord bot maker? Do both captions mention free?
- Watch with sound off: does it still make sense?
- Does the payoff answer the hook's promise? If the hook promises something the ad doesn't deliver, change the hook.
