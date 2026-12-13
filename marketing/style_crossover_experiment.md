# Style crossover experiment (started 2026-12-12)

Owner idea: in a saturated place, a style nobody else uses can stand out. So every platform's signature look is tried once or twice on every other platform we know, and we compare results later.

## Signature styles (AI Horde styles on the owner's account unless noted)
| Code | Style | Home platform | Horde style |
|---|---|---|---|
| PC | Phone Candid: low res, mirror selfie, no filter, face half hidden | Botreon | Heartlight Phone Candid (9cfc279b), ICBINP XL |
| GL | 2.5D glamour, warm light, close crop | SpicyChat | Heartlight x SpicyChat Glow (baea4b2b) |
| DR | Dark-romance novel cover, cinematic semi-real men | Tipsy | Heartlight x Tipsy Dark Romance Male (58cbfc08), Tipsy Cinematic (690e1064) |
| GO | Gothic painterly | AfterHours | Heartlight x AfterHours Gothic (47346204) |
| AN | Clean anime cel shading | Wibu, Character.AI | Heartlight Portrait (43d7ed26), Tall Card (557dd427) |
| SR | Semi-real anime | PolyBuzz | Heartlight x Tipsy Semi-Real Anime (de97a45f) |

## Platform limits that shape each cell
- SpicyChat: realistic renders are fine and trend (8/24 trending tagged "Real", Nyx), but guideline 5 bans images that could be mistaken for real people. PC goes there as a polished realistic render with the same framing and mood (mirror selfie, hand over face), not raw phone-photo realism.
- Wibu: anime only. Character.AI: SFW only, no pay.
- Tipsy, PolyBuzz, Character.AI: public fields SFW.
- Botreon: anything clearly adult; avatars pass an in-browser crop (animation lost).
- Every image: fictional, clearly adult, no real-person likeness. Botreon/college-age characters are stated adults; no teen-coded cues.

## Matrix (target platform x style). One or two characters per cell.
| Target \ Style | PC | GL | DR | GO | AN | SR |
|---|---|---|---|---|---|---|
| Botreon | home: Elio Navarro (live, Public) | todo | Cassian Moreau (live, Public) | Nyx (live, Public; candle loop still) | todo | Seren Aldwyn (live, Public) |
| SpicyChat | todo (polished-render variant) | home | todo | todo | todo | todo |
| Tipsy | todo | todo | home | todo | todo | todo |
| PolyBuzz | Elio Navarro (live, Public) | todo | todo | todo | todo | home |
| CrushOn | todo | todo | todo | todo | todo | todo |
| AfterHours | todo | todo | todo | home | todo | todo |
| Wibu | n/a (anime only) | n/a | n/a | n/a | home | n/a |
| Character.AI | todo (SFW) | todo | todo | todo | home | todo |

## Tracking
For each cell record: character, link, date live, style code, and chats/messages at day 7, 14 and 30 (from each platform's creator stats). Compare against the same platform's home-style characters of similar age. A style "wins" a platform if it beats the home-style median at day 30.

| Date | Platform | Character | Style | Link | Day 7 | Day 14 | Day 30 |
|---|---|---|---|---|---|---|---|
| 2026-12-12 | Botreon | Elio Navarro | PC | https://botreon.com/b/elio-navarro | | | |
| 2026-12-12 | PolyBuzz | Elio Navarro | PC | https://www.polybuzz.ai/character/chat/elio-navarro-bpX5b | | | |
| 2026-12-12 | Botreon | Mistress Nyx | GO-ish (Juggernaut cinemagraph still) | https://botreon.com/b/mistress-nyx | | | |
| 2026-12-12 | Botreon | Cassian Moreau | DR | https://botreon.com/b/cassian-moreau-8 | | | |
| 2026-12-12 | Botreon | Seren Aldwyn | SR (semi-real painterly) | https://botreon.com/b/seren-aldwyn | | | |

Nyx and both Elio bots went Public on 2026-12-12, and Cassian and Seren later that day (owner OK each time; checked with logged-out requests). Checks due: day 7 = 2026-12-19, day 14 = 2026-12-26, day 30 = 2027-01-11. These run as one-time scheduled tasks in the Claude app (heartlight-stats-day7, -day14, -day30, 10:00 local, read-only, Auto mode); they fill this table and add the verdict at day 30. If the app is closed at that time, the task runs at the next launch. For the scheduled checks: read every Botreon row in the table below with GET /api/bot/byid/<slug> (slugs: mistress-nyx, elio-navarro, cassian-moreau-8, seren-aldwyn), and every PolyBuzz row from the Character Bank card. All five rows went Public on 2026-12-12, so all are due on the same three dates. Baseline at go-public (all from our own test chats): Botreon Nyx 4 interactions / 1 user, Botreon Elio 2 interactions / 1 user (from /api/bot/byid/<slug>), PolyBuzz Elio 0 / 0 on the Character Bank card. Cassian and Seren went Public later the same day (owner OK), baseline 0 interactions / 1 user each (our test chats), so their day 7/14/30 checks fall on the same dates. Nyx's counter stayed at 4 after one more test message (prompt v2 check), so Botreon "interactions" seems to count chats or update late, not per message. New cells start tracking on the day they go Public.

## Rule-edge log (owner 2026-12-12: rules are guidelines; test the edge, log every rejection, never repeat one)
| Date | Platform | What we tried | Result | Lesson |
|---|---|---|---|---|
| 2026-12-12 | SpicyChat | Check of "SC bans photoreal" | Wrong: 8/24 trending bots tagged "Real"; Nyx (top bot) realistic render; Elara passed review | Written rule (guideline 5) is enforced only against real-person lookalikes / photo-real fakes. Polished realistic renders pass. |
| 2026-12-12 | Botreon | APNG candle loop as avatar | Accepted, but the in-browser crop makes it a still | Animated avatars need a platform without a crop step. |
| 2026-12-12 | Botreon | Editing Nyx (switch to Public) | Save button did nothing: no request, no error shown. Botreon's own auto-generated prompt was 11,723 chars, over its 10,000 limit, and the form only flags that inside the collapsed "Meer opties voor karakter & scenario" section | Long descriptions make the auto prompt overflow and lock the bot. Fix: turn Auto-genereren off and paste a trimmed prompt (Nyx v2, 9,031 chars; original kept). Keep Beschrijving + Begroeting short enough, or check the prompt length right after creating a bot. |

| 2026-12-12 | Botreon | Porting Cassian Moreau under his own name | Created fine, but a different public "Cassian Moreau" (omegaverse, 57k interactions) already owns the plain slug; ours is cassian-moreau-8 | Search the name on Botreon before porting. Two creators picking the same name hints it is a common AI-made name; for new originals, test names for uniqueness first. |
| 2026-12-12 | Botreon | Auto prompt size on new bots | Cassian 6,395 and Seren 8,224 chars, both under the 10,000 cap | Auto prompt is 2.5 to 3.5 times Beschrijving + Begroeting; keep those under about 2,800 together. |

Hard lines that are never tested: minors or teen-coded content, real-person likeness or deepfakes, non-consent.
