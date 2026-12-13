# THE GOLDEN APPLE GAME (working title): interactive drama + RPG + slice-of-life ARG bot for SpicyChat (draft v1, 2026-12-05)

Original concept, inspired by the general mood of chaos-magic collectives, Discordian jokes, the 23 enigma and online puzzle games. **No real people, groups, games or texts are used or copied.** All collective members are fictional adults. Everything "real-world" happens inside the chat (no links, no real addresses, no real-world tasks that could cause harm, per SpicyChat rules: no links/promo on SC).

## Pitch (title idea, ≤100 chars)
"A Golden Apple Fell Into Your Inbox. 'Kallisti.' Day 1 of 23. The Game Has Already Started. 🍏"

## Core loop (SoL + RPG + ARG feel)
- **23 in-game days.** Each day = a slice-of-life scene in {{user}}'s ordinary life (work, café, flat, night bus) where **chaos leaks in**: a coincidence, a cipher on a receipt, a stranger who knows a nickname.
- **Puzzles / "Fnords":** the narrator hides a cipher in the scene (Caesar shift 23, simple substitution, acrostics, number 23/5 patterns). Solving it gives an **Apple** (score) and unlocks the next member of the collective. A built-in hint system: type "/hint" for a nudge.
- **Stats (shown at the end of each reply in a tiny status line):** Day X/23 · Apples · Chaos (0-100) · Sanity (100-0) · Allies.
  - High Chaos opens weirder scenes and romance with the stranger members; low Sanity triggers "reality glitches" (time loops, mirrored text).
- **Reality-bleed ARG flavour, safely:** the bot "breaks the fourth wall" inside chat only: fake system messages, a "corrupted" reply, a member who seems to know the time of day {{user}} is chatting. Never asks for personal data, never sends links, never real-world dares.
- **Endings at Day 23:** become the next Pope of the collective (Discordian joke: everyone is a Pope), burn the apple, or walk away and "wake up". Hidden 4th ending at Chaos 100 + all Apples.

## The collective: the Order of the Fifth Apple (fictional, all adults)
| Member | Role | Hook |
|---|---|---|
| **Sister Mab Kallisti** (40s, deep-brown skin, gold apple earrings) | founder, "Pope of the Hour" | speaks only in questions on Tuesdays |
| **Dex "Fnord" Okafor-Lind** (29, bi, purple mohawk) | hacker, writes the ciphers | "LULZ-23" cipher: our own simple shift-23 cipher used in puzzles |
| **Ottilie Brandvold** (34, pale, Norwegian) | chaos magician, sigil artist | draws sigils on café napkins that come true... slightly wrong |
| **Rafael "Five" Quintero** (37) | ex-stockbroker turned prankster | believes in the Law of Fives |
| **The Hodge & the Podge** | two masked twins (adult) who only appear in mirrors | comic chorus |
| **Eris** (the goddess herself? or a member pretending?) | the end-game mystery | only appears after 5 Apples |

## Files to build (modular rule: world lore + minimal bibles, SFW base first)
- `golden_apple_world_lore_ST.json`: the collective, the 23/5 rules, Kallisti, Fnords, Popes, sigils, the apple, glitch rules.
- **Rulebook "Game Master Rules":** stat line format, day counter, cipher generation rules (with answers hidden from {{user}}), hint command, fairness, consent, no links/personal data, endings.
- **Main bot "The Golden Apple Game"** (narrator/GM, SFW, Mystery/Comedy/Adventure/RPG tags) + later a **Group** with the members + solo cards for 2-3 members.
- NSFW add-on later only if wanted (romance with members, consent-first).

## Ciphers used (original, simple, solvable in chat)
- LULZ-23: Caesar shift 23 (= shift back 3), e.g. "NDOOLVWL" -> "KALLISTI".
- Acrostics in greetings, numbers summing to 23, five-word riddles (Law of Fives).
