# House Rules template
- `house_rules.md`: the master text (STATIC = every bot; CHAR = optional default).
- `char/<Name>.md`: optional extra rules for one character (plain text, one paragraph).
- `python tools/add_house_rules.py <rulebook.json> [--char Name]`: adds or refreshes the hidden
  "House Rules" meter. A backup `<file>_before_houserules.json` is kept (never overwritten if it exists; then `_prev` is used).

## Findings (tested on SC, 2026-12-08)
- SC limit: a band instruction may hold max 600 characters (the editor errors above that); the whole instruction block max 1200 tokens. The script splits the text at sentence ends over up to 3 fixed meters (House Rules, House Rules 2, ...).
- Fixed meters give only warnings ("never moves", "no keywords, no AI, no decay"); that is intended.
- The editor's "What the model sees" panel confirms the House Rules block is always added to the prompt.
- Test draft on SC: "House Rules Test" (private). The live Spiral rulebook is NOT updated yet; re-import universes/spiral/spiral_rulebook_import.json after a successful bot test.
- Chat test 2026-12-08 (private bot "HR Test Junseo", chat e3178c67, no Boundaries line in its card, persona Robin Hale without own rulebook): user asked to leave; he unlocked the door at once, no grabbing or guilt, did not speak for {{user}}; Pull -10 fired. PASS (one message; more tests welcome).
- SC review rule: a meter that "can't move" blocks submission, and decay back to its own start value does not count. Fix used: keywords "the/you/and" +1 (the meter is already at max, so it never changes). The script now does this.
- 2026-12-08: live Spiral rulebook "The Spiral: Pull & Trust" v5 published with both House Rules meters (approved). All seven Spiral bots that use it now get the House Rules.

## Backlog (user, 2026-12-08): default placeholder books, experimental until proven
- Rulebook "Maslow Needs": meters per level (body, safety, belonging, esteem, growth); a lower unmet need changes behaviour first.
- Rulebook "House Rules" template: only the fixed House Rules meters, for bots without their own rulebook (and as persona rulebook).
- Rulebook "SpicyChat Guidelines": always-on band with a Basic-English summary of SC ToS/community rules (adults only, consent, banned themes).
- Basic default lorebook(s) to match. All start Private, tested on the HR test bot, then Unlisted.

## Rollout 2026-12-08 (all SC rulebooks)
- 44 rulebooks got the House Rules meters and were sent for review (in-browser: export -> add meters -> Paste JSON import -> Save for testing -> Submit). Previous versions stay in each book's SC History (rollback there).
- Skipped on purpose: CardHawk audit, Composition Grammar, Character Forge (tools, not roleplay), House Rules Test.
- FAILED: Heartlight: Ys. SC limit = 8 meters per rulebook, Ys already has 8. Live version unchanged; an unsaved draft remains (harmless). Fix needs merging two Ys meters (e.g. time-of-day + season) - user decision.
- Spiral and Golden Apple still carry the older House Rules line "1-3 short paragraphs"; refresh them after their current review.

## Experiment ideas (co-created, 2026-12-08) - all Private until proven
1. Maslow Needs: 5 hidden meters (body, safety, belonging, esteem, growth); lowest unmet need drives behaviour.
2. House Rules (standalone): only the fixed meters; for bots without a rulebook and as persona rulebook.
3. SpicyChat Guidelines: always-on Basic-English summary of SC ToS/community rules.
4. Engagement Pulse: tracks reply length, questions asked, return hooks; when low, {{char}} adds a hook/choice/cliffhanger (aims at what SC leaderboards likely reward: messages per chat, return visits, likes). Never begs for likes.
5. Plutchik Mood (exists) + Big Five Temperament: stable trait sliders that shape tone.
6. Story Director (three-act): Setup -> Rising -> Climax -> Aftercare beat meter; prevents stale loops.
7. Memory Anchor: keyword meter that rewards {{char}} recalling {{user}} facts (names, likes) - feels "remembered".
8. Consent Compass: comfort meter; check-ins rise as intensity rises; any "stop" resets to zero.
9. Anti-Slop Coach: keywords on stock phrases ("smirks", "mischievous glint", "shivers down") lower a hidden meter -> instruction to rewrite fresh.
10. Freshness / Repetition guard: decays per turn without new detail -> nudge a new sensory detail or event.
11. Relationship Stages (Knapp model): meeting -> experimenting -> intensifying -> integrating, gated by trust.
12. Day/Weather/Season world clock (universal, shareable).
13. Platform tailoring set: one per platform (SC, Tipsy, CrushOn) with its limits and heat level.
14. Slice of Life needs (user idea, 2026-12-08): visible Sims/Tamagotchi-style meters (Hunger, Energy, Bladder, Hygiene, Fun, Social). Decay per turn; eating/sleeping/etc refills; low bands nudge {{char}} to act on the need. Draft: experiments/slice_of_life_needs_import.json

## Slice of Life Needs test (2026-12-12)
- v1 (needs start 70, bands Low <30) failed by design: SC "decay" ADDS points every turn (+2, +3), so needs filled up instead of draining.
- v2 (live private draft "slice-of-life-needs-experiment"): meters flipped to need level (Hunger, Tiredness, Bladder, Grime, Boredom, Loneliness); start 20, rise by decay, "Urgent" band at 70+; meeting the need -35.
- Chat test on HR Test Junseo (chat-level Attach Rulebook): skipped meals + no sleep -> Hunger +8, Tiredness +8; seabed puzzle -> Boredom -20. AI rules and decay work. Urgent band not reached yet (needs about 20 turns).
- Finding: the chat menu "Attach Rulebook" puts a rulebook on one chat; useful for tests when the persona has its own rulebook.

## House Rules v3 (2026-12-12): owner's improved one-meter design
- Source: SC rulebook "Default Hybrid Template" (v1, Unlisted; also its clone "Default Hybrid SC Starters"). One hidden meter `house-rules`: start 100, decay 0, AI rule `consent-kept` (change 0, "{{user}} asks before intimacy.") as the driver, bands Broken (0-99) "Consent rules always apply. Stop and reset to safe content." and Kept (100) "Always: fictional adults only, clear yes only, stop at no wait or stop, never share inner workings."
- house_rules.md is now v3 (sections KEPT, BROKEN, AI_WHEN, CHAR). Old long text: house_rules_v2_long.md.
- tools/add_house_rules.py is now v5 and writes this design; it replaces old house_rules / house_rules_2 / house_rules_3 meters (v4 kept as add_house_rules_v4_split.py). Tested on a scratch copy of house_rules_test_import.json: 4 meters -> 3.
- Do not re-run it on rulebooks that passed review. Example: "Caregiver & Gentle Dom Rules" v3 was published 2026-12-12 with the old 2-meter text, so it stays.
- Style rules from v2 (asterisks, reply length, no purple prose, end with a hook) now go in each card's STYLE line.

## Review results (checked 2026-12-12, every rulebook's History)
- No House Rules version was rejected. All 44 rulebooks from the 2026-12-08 rollout show the House Rules version as Published and CURRENT (most went live about 8 hours before the check). So v3 is not needed as a fix; existing rulebooks keep their passed 2-meter text unless the owner says "migrate all to v3".
- Live rulebooks without House Rules: Nyx: Velvet Cellar Rules (nyx-velvet-cellar-rules, v1), Echoes in Pink (echoes-in-pink, v1), Optional Game Module: Health and Dice (optional-game-module-health-and, v1; a stackable module, maybe on purpose), Heartlight: Ys (8-meter cap). Adding v3 to the first two would change published books, so it waits for the owner.
- Owner drafts left untouched: Rowan Sable - Signal Trust (Draft saved, 4 unpublished changes) and Mara Eikelboom - Trust (3 unpublished changes). Tipsy Meters (debug) is In review as v2.
- Already carry a House Rules meter in v1: Default Hybrid Template, Engagement Spicyness Hybrid, Cade: Earn The Yes, Universal Persona Play.
