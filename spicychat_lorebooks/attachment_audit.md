# SpicyChat attachment audit and plan (started 2026-12-12)

Owner rules (2026-12-12):
1. Every lorebook is used by at least one character; every character has a lorebook (then a rulebook).
2. Shared books/rulebooks are fine, but only when they fit the character's own world and lore.
3. Every character belongs to a group; each group gets contextually matching books.
4. Each group also gets one public trending/well-liked character by another creator that fits the group's world.
5. Work order: most messages / likes / engagement first. Give missing ones a lorebook first, then a rulebook.

Method: a bot's lorebook and rulebook show only on its edit page (spicychat.ai/chatbot/edit/<id>); wait ~10 s for the rulebook slot to load. Private lorebooks may not show in the attach picker; submit for review first. Route 66: Heavenly Demons submitted 2026-12-12 (one entry needed the 2-letter keyword "MC" removed after import).

## Results (by messages)
| Bot | Messages | Lorebook | Rulebook | Action |
|---|---|---|---|---|
| (Mistress) Nyx b4a65c73 | 115.3k | Nyx: The Velvet Cellar | Nyx: Velvet Cellar Rules | ok |
| (#Streamer) Sarah 9701c8a1 | 65.6k | Sarah: Private Stream | Sarah: Private Stream Rules | ok |
| Lila (Little) 03fabff1 | 61.9k | Caregiver & Gentle Dom | Caregiver & Gentle Dom Rules | ok (shared, fits) |
| Dakota (Trans-Futa) 43a13249 | 59.6k | Dakota: Behind the Screen | Dakota rules | ok |
| Elisa (#EX2B #MILF!) d4d09f3c | 55.5k | Inner Chaos & Soft Truth (Aivlys, mismatch) | none | needs own book + rulebook |
| Isabella (LoveThief) be5d6999 | 43.9k | Synthetic Psyche (mismatch?) | none | check fit; own book + rulebook |
| Tessa (#NTR #Cheat) e77eef87 | 41.7k | Inner Chaos & Soft Truth (mismatch) | none | own book + rulebook |
| Natalie (#NTR #NSFW) ea4cd9bf | 34.6k | Synthetic Psyche (mismatch?) | none | own book + rulebook |
| Caelan 'Sacred Skul' 67d101fd | 1.9k | SC-AI&USER SAFETY&ETHICS (generic) | ? | swap to Route 66 after review |

Next in order: Lena (#3some #NTR) 8a1c6d92, (Miss) Mistress ccb603fc, Elara (Woodlure) aeffa564, Vera (Vixen) 8e3ecc36, Saskia bc23f2b6, Talia c1202eae, Piper 67d4f957, Lila (Not so Little) 35b2fc75, Hypnotica 169089fd, Faye 16647b1a, (Dom) Dominic ae62b02f, Sissy Transmutate 9c07cc87, Subbie 21361b04, Draven 3ef3bf3d, Elara (Vosselin) 1767e125, Keisha 1b130e16, Elena a07f20d7, ... (325 bots total).

## Progress 2026-12-12
- Submitted for review (attach after approval; picker only shows approved books): Elisa: Stage Lights & Secrets (01a26bdf), Isabella: The Red Shoe Diary (01a26be2), Lace & Lens: The Angel Shoot (01a26be3, shared by Tessa + Natalie), Route 66: Heavenly Demons (01a26a89).
- Lessons: SpicyChat lorebook flow is import -> save as Private once -> then Public + Submit (owner rule: draft -> Private -> Public). Any entry that mentions children (even grown kids) fails moderation in an adult book and blocks Public. Two-letter keywords (e.g. "MC") get trimmed on import.

## Fix / enhance list (found while adding books)
- Elisa (d4d09f3c): avatar shows the same woman twice and reads ~25 instead of late 40s -> new avatar rendering (Horde, SpicyChat Glow); also try the free PornWorks generator as an alternative (owner request). Persona says "like a naughty little girl": age-coded wording, review risk -> replace with "like a mischievous, attention-hungry woman". Persona also mentions her kids; keep them out of NSFW context.
- Tessa (e77eef87) and Natalie (ea4cd9bf): title/persona name a real brand ("Victoria's Secret"): trademark risk -> use the fictional "Velvet Angel". Both say "college-girl"/"college senior" at 22: teen-adjacent wording -> "young professional model". Natalie's opening is very explicit in the visible greeting; check SC guideline fit.
- Isabella (be5d6999): owner says she is inspired by the Red Shoe Diaries TV/book series. Keep it as inspiration only: own names (Isabella, Julian, Lumen Gallery), no copied characters/plots, avoid the exact title in public fields (book uses "The Red Shoe Diary").
- Caelan (67d101fd): generic safety book attached -> swap to Route 66 after approval.
- New character request: build a separate adult character (e.g. glamorous twin sisters, 25+) around Elisa's old double-portrait avatar; not related to Elisa.
- Rulebooks 2026-12-12 (remix_bots/build_ntr_rulebooks.py): Elisa: Stage Lights Rules, Isabella: Red Shoe Rules, Lace & Lens: Angel Shoot Rules. Imported -> Private -> covers (SC Qwen, no people) + 6 tags -> Unlisted, submitted. Attach after approval.
- Elisa v2 Horde render timed out (15 min); retried.
- Tessa/Natalie: owner says the Angels idea comes from Charlie's Angels and mostly the Victoria's Secret Angels. Keep it as inspiration only; public fields use the fictional "Velvet Angel" (real brand names are a trademark and review risk).
