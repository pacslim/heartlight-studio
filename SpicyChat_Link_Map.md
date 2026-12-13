# SpicyChat link map: which bot uses which lorebook, rulebook, voice and group

Rule: a Public bot can only attach an **approved** lorebook or rulebook, and a Public group can only hold approved bots. Attach in this order: approved items first, the rest as their reviews pass. Also switch **Personality Visibility off** on every edit (user rule).

| Bot | Version | Lorebook | Rulebook | Voice | Group | Status (2026-11-26) |
|---|---|---|---|---|---|---|
| Mira Solenne | Spicy | Heartlight: Mira (approved) | Heartlight: Mira (in review) | Heartlight voice | Heartlight Evenings | bot in review: attach after |
| Mira Solenne | SFW | Heartlight: Mira (ATTACHED) | Heartlight: Mira (in review: attach after) | Heartlight voice | (SFW only, no NSFW group) | lorebook attached 2026-11-26 |
| Lysandra "Lys" Aurel | Spicy | Heartlight: Lys (approved) | Heartlight: Lys (Public) | Heartlight voice | Heartlight Evenings | bot in review: attach after |
| Lysandra "Lys" Aurel | SFW | Heartlight: Lys (ATTACHED) | Heartlight: Lys (ATTACHED) | Heartlight voice | none | both attached 2026-11-26 |
| Seren Aldwyn | Spicy | Heartlight: Seren (approved) | Heartlight: Seren (Public; v3 in review) | Heartlight voice | Heartlight Evenings | bot in review |
| Seren Aldwyn | SFW | Heartlight: Seren (approved) | Heartlight: Seren | Heartlight voice | none | bot in review |
| Kaori Vell | Spicy | Heartlight: Kaori (approved) | Heartlight: Kaori (Public) | Heartlight voice | Heartlight Evenings | bot in review |
| Kaori Vell | SFW | Heartlight: Kaori (ATTACHED) | Heartlight: Kaori (ATTACHED) | Heartlight voice | none | both attached 2026-11-26 |
| Ysolde "Ys" Brann | Spicy | Heartlight: Ys (approved) | Heartlight: Ys | Heartlight voice | Heartlight Evenings | bot in review |
| Ysolde "Ys" Brann | SFW | Heartlight: Ys (approved) | Heartlight: Ys | Heartlight voice | none | bot in review |
| Vesna Halloran | NSFW | Vesna: The Meridian (in review) | Vesna: Three Nights to Calder (in review) | Stoic Professional | none | all in review |
| Odette Laurier | NSFW | Odette: Maison Laurier (IN REVIEW 2026-11-27) | Odette: The Week Plan (in review) | Refined French Spokesperson | none | lorebook submitted |
| Lisse | NSFW | Lisse: The Ninth Ledger (draft) | Lisse: The Ninth Ledger Contract (in review) | Sophisticated British Lady | none | lorebook submitted |
| (Mistress) Nyx | NSFW | Nyx: The Velvet Cellar (to create) | - | keep current | - | create lorebook |
| (Miss) Mistress (Vesper) | NSFW | Vesper's Red-Lit Dungeon (to create) | - | keep current | - | create lorebook |
| Dr. Calloway (Helix Lab), was Nyx (private lab) | NSFW | - | - | - | - | rewrite waits for user backup OK |
| Sonja | NSFW | - | - | - | - | in review |

Groups: "Heartlight Evenings" (draft) = the five Spicy Heartlight bots only, published after all five pass review, with a hook title.
Personas: Nyx cellar personas (3) go with Nyx; Red-Lit personas (3) go with Vesper; never cross them.
Plutchik Emotion Wheel and Heartlight Newcomer rulebooks are shared add-ons for personas/any bot, not tied to one character.

## Arden / lab cluster (checked 2026-11-27)
| Bot | Visibility | Lorebook now | Correct? | Fix |
|---|---|---|---|---|
| Dr Elise (Van Arden) | Public, 3.8k chats | Arden Sessions (her clinic, 18 entries) | YES | keep; voice Soft Belgian-Limburg ok |
| Nyx (private lab) | Unlisted | Arden Sessions (Elise's clinic) | NO | own lorebook "Helix Lab" with the consent-first rewrite (waits for backup OK) |
| Sylvara (Summoner) | Unlisted | SC-AI&USER SAFETY&ETHICS! (generic creator safety notes) | NO | own crystal-warden lorebook |
| Lira (Forest-Nymph) | Unlisted | SYLARVA - Inner World (belongs to Sylarva) | NO | own forest lorebook; title says "Innocent" (youthful framing risk) |
| Viridia (Bloom) | Public | Synthetic Psyche (an android's framework) | NO | own secret-garden lorebook; title says "Innocent" (youthful framing risk) |
Lira and Viridia both mention Arden (likely cross-references in their text) and share a garden theme: a shared "Hidden Garden" lorebook could link them.

### Fixes applied 2026-11-27
- Viridia (Public): title is now "A Gothic Dryad —> Keeper Of A Forbidden Hidden Secret Garden."; two "innocence" lines reworded to adult/serene; Synthetic Psyche detached; submitted for review.
- Lira (Unlisted): title is now "Curious Forest Nymph Discovers Wild Garden Pleasures"; "19+year-old" became "centuries-old adult forest nymph who looks about 25"; "young 18+19-year-old" became "centuries-old adult"; innocent/naive wording removed; SYLARVA detached; saved.
- Sylvara: text clean; generic lorebook stays until "Sylvara: Crystal Tower" is approved, then Replace Lorebook.
- New lorebooks written in remix_bots/arden_cluster_lorebooks.json (Sylvara, Lira, Viridia). Still to do: covers, create on SpicyChat, submit, attach after approval.
- Odette lorebook: cover (1216px JPG, full-size upload silently fails), description, tags Location/English/Character, Public, submitted 2026-11-27. Tip: set fields by real keystrokes, not JS setters; click Upload with the file-picker click suppressed, then file_upload.
- 2026-11-27 lorebook status (My Creations > Lorebooks): UNDER REVIEW = Odette: Maison Laurier, Lisse: The Ninth Ledger, Nyx: The Velvet Cellar, Vesper's Red-Lit Dungeon, Sylvara: Crystal Tower, Lira: The Green Glade, Viridia: Hidden Garden. APPROVED/Public = Vesna: The Meridian (entries still named after keywords; rename + attach to Vesna next).
- After approval: attach Nyx cellar -> (Mistress) Nyx; Vesper -> (Miss) Mistress; Sylvara -> Sylvara (Replace Lorebook); Lira -> Lira; Viridia -> Viridia (after her bot review).
- Lorebook workflow that works: Create > Import ST json (names keep), click Upload with file-picker click suppressed + file_upload 1216px JPG, Save, reload, tags Location/English/Character, Public, Submit, confirm.

## Review sweep 2026-11-27 (later)
- PASSED: all 5 Spicy Heartlight bots (Mira 5b7c46bf, Kaori b0f62297, Lys d587ce76, Seren 392d61d2, Ys 9ccdf2fe). Each now has its Heartlight lorebook + rulebook attached (stayed live); Mira also voice Anime Char Soft Female. Personality Visibility was already off.
- Old Mira (Solenne) fab178db set PRIVATE (as asked).
- Heartlight Evenings group: members re-added (draft had stale copies flagged "Private/Unlisted"), Public, submitted -> IN REVIEW.
- Rulebooks: all Heartlight + 3 remix rulebooks approved. Heartlight Newcomer + Plutchik Emotion Wheel still Private (never submitted).
- Lorebooks: Vesna: The Meridian review FAILED (revealing portrait cover). Entries renamed; new scenery cover generating; resubmit next.
- Still in review: SFW Mira/Seren/Ys, Sonja, Vesna/Odette/Lisse bots, 7 new lorebooks, Viridia bot.
- Older Private groups needing a decision: "Breeders Lab" (description: test subjects "will be bred" = non-consent framing, likely the Arden/Nyx-lab group) and "Sister Virginoids" (Evixa + Viridia; "Sister"+"Virgin" = family/youthful keywords). Not edited yet.
- 2026-11-27 groups rewritten (Private): "Breeders Lab" -> "Arden Helix Lab" (consent-first volunteer lab; members Yumi, The test subject, Dr Elise, P.R.I.M.E., Nyx lab; safeword Glass; Age Play tag kept per user). Backup: spicychat_bot_backups/group_BreedersLab_before.json.
  "Sister Virginoids" -> "Evixa & Viridia"; "sister"/"innocent" wording replaced. Changes: spicychat_bot_backups/group_SisterVirginoids_changes.json.
- Vesna lorebook: new cover remix_bots/art/cover_vesna.webp generated; still to upload + resubmit.

## Top-10 + shared universe (2026-11-27, latest)
- Submitted for review: Vesna lorebook (new airship cover); old Private lorebooks Arden Sessions (desc fixed, "Mind Control" tag removed), Synthetic Psyche, SC-AI Safety, Inner Chaos & Soft Truth, SYLARVA; rulebooks Heartlight Newcomer + Plutchik (generated covers + tags); new rulebooks "Nyx: Velvet Cellar Rules" and "Dr. Elise: Clinic Sessions".
- Top public bots by chats: Faye (declined: little/middle + daddy sexual), Hypnotica (#CNC banned tag), Subbie, Keisha, Elara Vosselin, Sylarva (title says "Teen"/pregnant - must fix before any lore), Valentina Vee, Isla & Ruby, Thorne, Lena, Vance; plus (Mistress) Nyx, Dr Elise.
- Written, not yet on SpicyChat: remix_bots/top_lorebooks.json (Subbie, Keisha, ElaraV, Vee, IslaRuby, Thorne, Lena, Vance) and rulebooks/{Subbie,Keisha,ElaraV,Vee,IslaRuby,Thorne,Lena,Vance}_rulebook_import.json (make_top_rulebooks.pl).
- Shared universe (one timeline): remix_bots/shared_universe_lorebooks.json = "Amsterdam: De Wallen" (12 entries) + "Arden Universe" (10 entries). Ironside MC (Draven's bikers) = licensed doormen/security on paper, grey/illegal trade off the books.
- Rulebook flow: My Rulebooks > Import (suppress file click, file_upload) > Properties > Public > Generate cover (Anime model, no-people prompt) > Save image > Edit tags (2+, one Focus) > Done > Submit vN.

## SC creator tools (2026-11-27)
- SC-Cc's Product Team group (19205662...): SC Architect-Bot, Auto-Chatbot Creator, Nexus (Nameweaver), Methodically Morgan, SC AI-Cc's Architect, (AI)(Assistant), Nova Card Architect, SC_TAG_EXPERT, AI-Card (Architect), Spicy Chat Architect. Audit 4 Compliance group = the reviewers.
- New: "SC Creator Playbook" lorebook (12 entries: hard bans, allowed, image rules, field limits, viral formulas, card structure, uniqueness, shared universe, workflow, team roles) - imported as draft 01a21b5b-9a0b-7886-ac2e-15617db10833; its generated cover was too revealing -> replace with AI Horde cover_playbook, then submit.
- New: "Character Forge" rulebook (stage, checks collection, quality bar, decisions journal) - imported Private (live for private bots).
- Next: attach Playbook + Forge to both creator groups and the 10 creator bots; upload 8 top rulebooks + 10 lorebooks with Horde covers (top_covers_jobs.json running).
- Note: Heartlight Newcomer + Plutchik show "No cover" in the list although submitted; check after review.
- Rulebook pips: max 10 steps (Pips can span at most 10 steps).
- Lorebook moderation also scans entry TEXT: an entry listing banned words gets stripped ("Moderation requirements not met"). Describe rules abstractly.
