# SpicyChat (SC) and Tipsy (TC) backlog, 2026-12-12

Sources: HUMAN_TODO.md, spicychat_lorebooks/attachment_audit.md, SpicyChat_Pending_After_Review.md, AI_HANDOFF.md session log, REVIEW_LESSONS.md.
Status key: done offline = files finished and ban-word checked here; needs browser upload = only a browser step is left; needs owner OK = owner must decide or tick.
Browser items are ordered by bot message count (highest first). Counts come from attachment_audit.md or the AI_HANDOFF Tipsy inventory; "new" = no chats yet.

## A. Browser steps, ordered by bot message count

| # | Platform | Id / file | Msgs | Status | Exact next browser step |
|---|---|---|---|---|---|
| 1 | SC | Elisa d4d09f3c; lorebook "Elisa: Stage Lights & Secrets" 01a26bdf, "Elisa: Stage Lights Rules" | 55.5k | needs browser upload (books in review) | Check both books passed review. Open spicychat.ai/chatbot/edit/d4d09f3c, replace the lorebook (now "Inner Chaos & Soft Truth") and attach the rulebook. In the same save, reword "like a naughty little girl" to "like a mischievous, attention-hungry woman", remove kid mentions, and set the new avatar (spicychat_lorebooks/new/elisa_v3_anime.webp or elisa_v3_real.webp; check the age reads late 40s). Local lorebook copy now has the kid entries removed (old one: spicychat_lorebooks/new/elisa_lorebook_prev.json). |
| 2 | SC | Isabella be5d6999; "Isabella: The Red Shoe Diary" 01a26be2, "Isabella: Red Shoe Rules" | 43.9k | needs browser upload (books in review) | After approval, open edit page, swap "Synthetic Psyche" for the Red Shoe lorebook, attach the rulebook, save. Keep "Red Shoe Diaries" out of public fields. |
| 3 | SC | Tessa e77eef87; "Lace & Lens: The Angel Shoot" 01a26be3 + "Lace & Lens: Angel Shoot Rules" | 41.7k | needs browser upload + bot text fix | After approval: attach both. Same save: replace "Victoria's Secret" with "Velvet Angel" in title and persona, replace "college-girl/college senior" with "young professional model" style wording that avoids "young" (use "runway model, 26"). |
| 4 | SC | Natalie ea4cd9bf (same books as Tessa) | 34.6k | needs browser upload + bot text fix | After approval: attach both. Same save: Victoria's Secret to Velvet Angel, 22 and college senior to 26 and runway model (the local lorebook already says 26; the card must match), soften the explicit opening in the visible greeting. |
| 5 | SC | Audit "next in order" (no books yet): Lena (#3some #NTR) 8a1c6d92, (Miss) Mistress ccb603fc, Elara (Woodlure) aeffa564 (books attached 2026-11-29: verify only), Vera 8e3ecc36, Saskia bc23f2b6, Talia c1202eae, Piper 67d4f957, Lila (Not so Little) 35b2fc75, Hypnotica 169089fd, Faye 16647b1a, (Dom) Dominic ae62b02f (books attached: verify), Sissy Transmutate 9c07cc87, Subbie 21361b04, Draven 3ef3bf3d, Elara (Vosselin) 1767e125, Keisha 1b130e16, Elena a07f20d7 | below 34.6k each (look up in Creator Analytics) | needs browser upload (books must be built first for most) | Open each edit page in message order, record lorebook and rulebook, then give each a book (a fitting existing one, or build a new one with remix_bots/build_ntr_rulebooks.py as the template). Do not touch the Lena, little/middle-space bots (owner request declined 2026-11-28). |
| 6 | TC | Draven "Ruin" Voss (Tipsy, pending) | new, 5.3k on SC | needs browser upload | When review finishes: attach the World Book from universes/route66/route66_worldbook.json (v3). |
| 7 | SC | Caelan 'Sacred Skul' 67d101fd; "Route 66: Heavenly Demons" (Private, 8 entries, submitted) | 1.9k | needs browser upload | After the book is approved: edit page, "Replace Lorebook" (generic SC-AI&USER SAFETY&ETHICS) with Route 66. Check which book is there first. |
| 8 | TC | Caelan Ryder (Tipsy, pending) | new | needs browser upload | Same World Book as Draven, after review. |
| 9 | SC | Pippa (Sprinkles), universes/birthday_clown/pippa_card.json | new | done offline (child-free v2) | Create bot: paste fields from pippa_card.json, avatar universes/birthday_clown/pippa.webp (check the clown v3 re-roll first), save Private, then Public with Personality Visibility OFF, tags as listed in the file. | Avatar chosen 2026-12-12: universes/birthday_clown/pippa_rednose_pw.png.
| 10 | TC | Rory "Bingo" Callahan (counterparts.json, key rory_tipsy; avatar universes/birthday_clown/rory.webp) | new | done offline (child-free v2) | Create on tipsy.chat (draft box 9/30 on 2026-12-12, room left), paste the fields, Limited, Public. Owner standing OK covers the adult/rights tick. |
| 11 | SC | Three NTR cards: Raven (Boudoir), Marisol (Ibiza), Ivy & Iris (Hart); lorebook "Hart & Ink: The Studio Stories" | new | done offline (cards and lorebook written and ban-word clean) | Avatars first: download from the owner's PornWorks feeds (signed links, see HUMAN_TODO), check one adult, sharp. Then lorebook import to Private, then Public; then bots Unlisted, personality OFF; attach after approval. Files: remix_bots/ntr_new/ntr_new_cards.json, hart_ink_lorebook.json. |
| 12 | SC | Coralie (Saltwind Salon) bot b2b3c2a9-3435-4b99-928d-ddaed0631a61 + lorebook 01a2683f-84ca-7134-923b-e9e7064a7653 | new | needs owner OK | Owner ticks the guidelines box, test chat once, then Public. |
| 13 | SC | Wren (Stray) 43045125 | in Glimpse entry | needs browser upload | Confirm "Wren: Fourth Street" and "Wren: Stairwell Rules" are approved, attach both, switch to Public (personality OFF), one save. |
| 14 | SC | Ilyra 73d94a51, Ovi 7ccc7544, Vivian eb7d3329 (voice and books), Lena Key Holder, Cole, Della, Velvet Cellar cast | new | needs browser upload | Check review results; for each approved bot attach lorebook + rulebook and pick a voice in ONE save. |
| 15 | TC | Velvet Thunder Revue + Marcus "Boombox" Reyes | new | done on Tipsy (pending) | Nothing until review; then check for rejection and log it in REVIEW_LESSONS.md. |
| 16 | TC | Other pending (Rafe, Ovi, Willem, Rico, Laurens, Adriaen, Matteo, Mira, Dominic, Lucan, Vance, Nyx) | listed on Tipsy | needs browser upload | Open profile, record approvals and rejections, log new rejections in REVIEW_LESSONS.md. |
| 17 | SC | Glimpse Showdown entries (deadline passed 10 Dec) | n/a | expired | Skip. |
| 18 | SC | Aivlys (Uni) cd16e348 (Private) | n/a | needs owner OK | Owner says "Aivlys public"; then switch and submit. |

## B. Fixed offline this session (backups kept)

| Platform | File | Fix | Backup |
|---|---|---|---|
| SC | universes/birthday_clown/pippa_card.json | Removed every child/kid/school mention (REVIEW_LESSONS rule 2); the party is now an adult surprise birthday | pippa_card_v1_kids.json |
| TC and SC personas | universes/birthday_clown/counterparts.json (Rory, Tom, Claire) | Same child-free rewrite | counterparts_v1_kids.json; script build_clown_v2_adults_only.py |
| TC | tipsy/velvet_thunder/velvet_thunder_card.json, variants.json, build_card.py, build_variants.py | "broke kid" to "broke dancer", "architecture student" to "trainee architect", "night-school nursing student" to "night-shift nursing trainee", "kids shrieking" to "neighbours shrieking" | *_prev files next to each |
| SC | spicychat_lorebooks/new/elisa_lorebook.json | Deleted "The kids" entry; removed kid mentions from two others | elisa_lorebook_prev.json |
| SC | spicychat_lorebooks/new/lace_lens_lorebook.json | Natalie 22 college senior to 26 Velvet Angel runway model; "college ex" to "ex" | lace_lens_lorebook_prev.json |
| SC | remix_bots/ntr_new/ | Three full NTR cards + shared lorebook built from cards_draft.md | ntr_new_cards_prev.json on rebuild |

## C. Needs owner OK or owner action (not browser work for me)
- Aivlys public (HUMAN_TODO section 2).
- Coralie guidelines tick (row 12).
- Clown re-roll v3 (weighted nose, flower, balloon animals) must be viewed before Pippa/Rory go up; Toon Blend tests and tools/toon_composite.gd not yet run. Avatar chosen 2026-12-12: universes/birthday_clown/pippa_rednose_pw.png.
- Velvet Lightning and Rosie variants need art (Horde kudos allowed), then publishing.
- Lira reword ("petite" etc.) already done with owner OK; Hypnotica / Yumi / Sakura wording choice (Pending list item 10) still open.
- Mass {{character}} reword run paused by owner 2026-11-28 (58 bots left; small batches, unlisted first).
- Nyx Founder Pack price decision (HUMAN_TODO 2026-12-12).
- Re-render Elisa avatar with Horde (Juggernaut), not PornWorks (age check failed); owner wanted PornWorks tried too.
- New twin-sisters character (25+) from Elisa's old double-portrait avatar (spicychat_lorebooks/new/elisa_old_avatar_*.webp): not started.

## D. Not done / could not verify
- Message counts are from the 2026-12-12 audit only; bots 5 onward need fresh numbers from Creator Analytics.
- Review status of every "in review" item is unknown without the browser; check before attaching.
- The old live Elisa and Lace & Lens books were already submitted; the local fixes only apply to a resubmit, and Natalie's new age must also be changed on her bot card.

- 2026-12-12: Pippa (Sprinkles) created on SC, Private, id e8950bbe-b795-4f1c-85f1-c0b6f252d8b2, red-nose PornWorks avatar. Next: review, then Public.
- 2026-12-12: Pippa set Public, submitted for review.
- 2026-12-13: Rory "Bingo" Callahan created on Tipsy (Public, Limited, 8 tags), status Pending review. SC lorebooks (Elisa, Isabella, Lace & Lens, Route 66) still Under Review.
- Owner rule 2026-12-13: always make remixes/variants of trending characters; sometimes publish a Tipsy Story instead of a Character.
- 2026-12-13: Trending remix packs built (remix_bots/trending_2026_12/: Severin Castellane contract husband, The Villainess Rewrites Her Ending [Tipsy Story], Rhys Wolfe situationship), each with card + user personas + lorebook + rulebook + image prompts. Not uploaded; avatars next.
- 2026-12-13: marketing/platform_profiles_2026-12-13.md: coverage per platform + "WSFM (Weird Science 'N Freakin' Magick)" studio-voice bios per platform (draft; needs owner OK on brand name before applying account settings). C.AI and Poe have no character yet.
- 2026-12-13: Tipsy World Book "Route 66: Heavenly Demons" (8 entries, from route66_worldbook.json v3) attached to Draven (1797082366685830430) and Caelan (1797082240847581040); both back in Pending after the update. Items 6 and 8 done. Velvet Thunder Revue and Marcus show no Pending label (approved). Rory still Pending. SC books (Elisa, Isabella, Lace & Lens, Route 66) still Under Review, so items 1-4 and 7 still wait.
- 2026-12-13: SC Wren (43045125): generic safety lorebook+rulebook replaced with "Wren: Fourth Street" + "Wren: Stairwell Rules" (Public, personality off already). Item 13 done. SC Vivian (eb7d3329): "Vivian: After Midnight" lorebook + "Vivian: After Midnight Rules" attached; voice NOT picked (owner choice). Ovi book still Private (not approved/submitted). Ilyra, Cole, Della: no own books found.
- 2026-12-13: SC Coralie (owner OK in chat): old draft refilled from coralie_sc_fields.json, 9 tags, Venus Shore rulebook removed, guidelines ticked, created (873ec54b-7ff9-4c66-b759-c69d9789fe32), test chat OK (lore Viktor/lease works), Public + personality off, submitted for review. Item 12 done. SC Vivian: voice "Soothing Oracle" (owner OK). Trending pack avatars rendered (remix_bots/trending_2026_12/art).
- 2026-12-13: Trending avatars checked. Rhys and Villainess re-rolled (Rhys looked like Severin; Villainess had fake text and an extra man). Old versions kept as _prev. Next: Tipsy drafts for Severin, Rhys and Villainess (Story), then the SC versions.
- 2026-12-13 Tipsy: Severin (1797173548235738010), Rhys, Villainess Story (cast Aurelian+Kael, new Horde art art/aurelian.webp, art/kael.webp) created Public/Limited with World Books; all Pending. Severin: pistol removed from opening (Limited rule), voice Smoky Authority Male, test chat OK. TODO: voices for Rhys/Story; greeting image + Example Dialogue per Tipsy guide; Dynamic Cover + intro video need GIF/MP4 (ffmpeg install was blocked; owner OK needed; use real animated parts + camera + light fx, not plain zoom); SC versions of 3 packs; promote Tipsy/PolyBuzz chars.
- 2026-12-13 Tipsy dynamic covers + intro videos live: Severin (v1 camera drift + light), Villainess (v1 drift + motes), Rhys (v2: still camera, masked rain, light, 24fps) + voices Severin=Smoky Authority Male, Rhys=Gentle Resonance Male. Tool tools/cover_fx/make_cover.py (ffmpeg via imageio-ffmpeg; v1 kept). Clips in remix_bots/trending_2026_12/covers (_v1 kept). Owner rule: no zoom, real masked motion, 24fps (memory animation-real-motion). TODO: redo Severin/Villainess covers v2 (window rain/city twinkle masked, candle/sunset glow), Story voice, greeting image + Example Dialogue, SC versions, promotion plan from docs/owner_research/ (owner research + AI-BOT-WORKFLOW-INSTRUCTIONS.md saved).
- 2026-12-13: Severin+Villainess covers v3 (breathing + local light pulse + twinkle/motes, no zoom; make_cover.py --breath/--glow) uploaded to Tipsy as Dynamic Cover + Intro. Research digest docs/RESEARCH_DIGEST_2026-12.md. Todo from it: Creator's Note, Reply Settings, ex-dialogue 250-350 tok, greeting image, Advent event, Spanish variants.
- 2026-12-13: Tipsy Severin/Rhys: Creator's Note, Reply Settings, Example Dialogue, greeting image (verified after reload). Villainess Story: note + greeting image; rules+examples put in Background (Story has no such fields). Tipsy coins VERIFIED: 6% of gems, cash 400:1 or 1:1 gems (research said 3%/no cash). Advent banner not opening; creator-event status unknown. Next covers: real figure animation (img2vid).
- 2026-12-13: CrushOn profile -> Milscap/Pacslim + WSFM bio. Tipsy Draft Box 10 = all already published (leftovers). Animation research: tools/ANIMATION_RESEARCH_2026-12-13.md (Horde keys drift=FAIL, LivePortrait HF anon=Error; need HF sign-in or Kling account). Todo: Wibu/Babechat bios.
- 2026-12-13: Kaggle notebook notebookcaf4000ea9 (private, GPU T4x2, Save&Run All v1) runs LivePortrait on private dataset heartlight-severin-still; Colab blocked for browser control. Kaggle profile branded. HF profile needs owner password confirm.
- 2026-12-13: GitHub/HF profiles branded; private repo pacslim/wsfm-anim-tools; inventory in docs/GITHUB_INVENTORY_2026-12-13.md
