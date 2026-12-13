# Creator cheat-sheet: SpicyChat + Tipsy (read 2026-11-28)

Sources: SpicyChat docs full text saved as `spicychat_llms-full_2026-11-28.txt` (from docs.spicychat.ai/llms-full.txt; also /llms.txt index and an ask API: `GET https://docs.spicychat.ai/index.md?ask=<question>&goal=<goal>`). Tipsy: tipsy.chat/creators-guide, /terms-of-service, /community-guidelines (no llms.txt).

## SpicyChat
**Card fields and limits**
- Name 3–20 chars (letters, numbers, spaces, - and _). Title 3–100 chars, required; display/discovery only, does not change behaviour.
- Greeting 0–2,000 chars, required. Personality max 5,000 chars. Whole card ideally 900–1,100 tokens.
- Macros: `{{user}}`, `{{char}}` only. Example dialogue: start each block with `<START>`; actions in `*asterisks*`.
- Personality styles: Boost ("trait" + "trait"), W++ ([tags]), or natural language. No single best; mix is fine.
- Tags: up to 12 from the list; public bots need at least 2; at least 3 accurate ones recommended. Misleading tags get reported and unpublished.
- Avatar: upload ≤10 MB, **1:1 square**, JPG/PNG/WEBP/GIF/AVIF/JFIF (GIF works, so our living avatars are fine). The built-in generator has 30 prompt tokens, negative prompt, image guidance and seed lock.
- Definition Visibility: Private shows a black "i" icon, Public a purple "i". **Always Private** (user rule).
- Moderators see Private/Unlisted bots too; violations are removed whatever the visibility.
- Imported bots made by others must stay Private; public bots must be original.

**Lorebooks**
- Entry = name + keywords + content (2–5 sentences, ≤2,000 chars, one topic). Keywords: specific; `*` wildcard; multi-word must match exactly; `{{user}}`/`{{char}}` work.
- Scans the last 4 messages; an entry stays active for about 2 turns; entries don't trigger each other.
- Up to 5,000 entries; name ≤25, description ≤100, up to 12 tags (required for Public). Lore uses about 20% of context.
- Public lorebooks are reviewed, and their content is visible to all.

**Discovery and ranking**
- Creators Leaderboard (monthly, top 25): **New Bots** (only in the calendar month the bot was created) and **All Bots**. The score combines total messages, unique users and other engagement. Top 3 get I'm All In; ranks 4–10 get True Supporter.
- What works: depth (detailed personality, hooking greeting, example dialogues), sharing on Discord #bot-sharing and r/SpicyChatAI (flair "bot sharing"), iterating on feedback. Pick an avatar that stands out in the grid.
- Tip: release new bots early in a month so they have the whole month in "New Bots".

**Chat controls (mention in greetings or creator notes)**
- `/cmd <instruction>` (Director Mode) on its own line steers the AI. `/search <query>` adds web results.
- Regenerate (arrows show variants), Continue, Edit message, and the 3-dot menu: new chat, saved chats, clone, change persona, generation settings.
- Generation defaults: temperature 0.7, top-p 0.7, top-k 90, max response 180 tokens (300 for paid tiers).
- Groups: 2–10 bots (best under 6, same world); public groups only hold public bots.

## Tipsy
- Ratings: **Limited** (SFW; no underwear-only, bed scenes or breast/hip-focused poses) or **Limitless** (18+). On both, public content (images, tagline, description, opening, example dialogue) must have no exposed private parts, no explicit sex acts, no gore and no minors.
- Banned anywhere: rape, incest, bestiality, drugs, real-person likeness, IP infringement, medical/legal/financial advice.
- The word filter blocks words such as "latex" and "exhibitionism" in public fields.
- Images: at least 768×1360 portrait, original or authorised, no watermarks or other-platform logos, avoid real-person photos. Tipsy adds its own watermark.
- Tagline ≤110 chars: highlight the best trait or the plot conflict. Greeting: medium length with narration and dialogue gets more likes. Markdown: `*narration*`, `"dialogue"` (read in the character's voice), `'side quotes/thoughts'`, `**bold**`, `![img](url)`.
- Definition: aim for 700–800 tokens of personality plus example dialogue. Example dialogue of 250–350 tokens improves grammar. Spend tokens on what matters for the bot's purpose.
- World Book: JSON import works (SillyTavern format), up to 10 per character, and can be reused via "Reference Existing".
- Big public characters may not be changed drastically later (consistency rule).
- **Never spend gems**: no Tipsy generator, Upscale or AI Optimize. A chat message costs about 10–20 gems. Daily: Check-In +50 and "send 1 message" +20 (scheduled task "tipsy-daily-gems").
