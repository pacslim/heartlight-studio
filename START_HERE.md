# Heartlight: start here

Everything made so far for the Heartlight A(i)-Life dating sim, where it lives, and what is still on your list.

## What exists

| Area | What | Where |
|---|---|---|
| World | Single source of truth (world, calendar, magic, economy, 5 leads, 15 NPCs, rules) | `canon.py` |
| Bibles | World Bible, Rulebook, 5 lead bibles, 15 NPC sheets, platform guides (SillyTavern, Sims 4, Second Life, others), Unreal CSVs | `bible/` |
| Cards (SillyTavern) | 15 cards: Normal, Night-in, Spicy × 5 girls (V2 + V3) + lorebooks | `export/Heartlight_SillyTavern.zip` |
| Cards (SpicyChat & similar) | Same 15 cards with legacy fields + copy-paste sheets | `export/Heartlight_SpicyChat.zip` |
| NPC cards | 15 NPC cards with portraits | `cards_npc/` |
| Lorebooks (SillyTavern) | World (27), canon (55), one per girl, game lorebook (20) | `lorebooks/`, `st_game/` |
| Lorebooks (SpicyChat) | One merged lorebook per girl (87–92 entries) | `spicychat_lorebooks/` |
| Rulebooks (SpicyChat) | Designs for all 5 girls (meters, levels, AI questions) | `spicychat_rulebooks/` |
| SillyTavern game | Quick Replies (9 buttons), game lorebook, guide | `export/Heartlight_SillyTavern_Game.zip` |
| Expression sprites | 28 emotions × 5 girls (12 real + 16 mapped) | `sprites/*.zip` |
| Art | Portraits, Night-in looks, flirty avatars, stickers, 20+ backgrounds, NPC portraits, style tests | `art/` |
| Style | House style, prompt template, character locks | `style_bible.md` |
| 3D models (Blender) | The Saltbloom (Seren's houseboat) and the player, rigged with Idle + Walk; GLB, FBX, DAE, parts and textures separate | `blender/`, `export/Heartlight_3D_Saltbloom.zip`, `export/Heartlight_3D_Player.zip` |
| 3D girls (Blender) | Mira, Seren, Lys, Kaori and Ys as low-poly anime models with Idle + Walk; GLB, FBX, DAE, parts | `blender/models/girls/`, `export/Heartlight_3D_Girls.zip` |
| Godot demo | Playable harbor: walk, talk, gifts, dates, heart events, day/night, chat with your local AI (or the free AI Horde when KoboldCpp is off), lines read aloud (R), manga look without black outlines on the characters, 3D girls (flat pictures for portraits and emotions), Classic overhead camera like the old Final Fantasy games in sharp graphics (P for an optional retro pixel look), tutorial, the Silver Tankard tavern (purse, drinks, dancing, Nell's stage), the Saltbloom (Seren's walk-in herb-tea bar) | installed at `C:\Users\pacsl\Games\heartlight` (previous build in `heartlight_previous`); zip `export/Heartlight_Godot_Demo.zip`; source `godot/heartlight/` |
| Mods | Your own girls and townsfolk, SillyTavern/chub/SpicyChat character cards (PNG/JSON, V1-V3), lorebooks, 3D models (.glb .vrm .fbx; .dae .obj .blend via Convert_Models.bat), card export (Export_Cards.bat); tutorial + examples | `godot/heartlight/MODDING.md`, `godot/heartlight/mods/` |
| AI handoff | Everything another AI (ChatGPT/Codex, Gemini, Copilot, Cursor, Claude) needs to continue, plus a paste-in brief; AGENTS.md / CLAUDE.md / GEMINI.md point to it | `AI_HANDOFF.md` |
| Project source | Code, builders, data, docs, cards and lorebooks in one zip (no big art/3D files) | `%USERPROFILE%\Games\Heartlight_Project_Source.zip`, `export/` |
| OpenSim NPC chat | The girls as prims who chat in local chat through your KoboldCpp, 12 moods each | `opensim/`, `export/Heartlight_OpenSim_NPC_Chat.zip` |
| Unreal plan | Step 1 style-test guide (Godot was chosen instead; kept for later) | `style-test-guide.md` |
| Casting board | Interactive outfit/prompt board | https://claude.ai/artifact/44NVKL1ayXtF1B1A18G3rs |
| Tools | Card maker, two-way converter, all builders, rebuild + rollback | `make_card.py`, `convert_cards.py`, `build_*.py`, `rebuild_all.py` |
| Backups | Previous version of every generated file | `_versions/previous/` |

**Rebuild everything after editing `canon.py`:** `python rebuild_all.py` (snapshots first). **Undo the last rebuild:** `python rebuild_all.py --rollback`.

## Your to-do list

### Keep the files safe (do this first)
- [ ] This session's folder is temporary and is removed when the session is deleted. Download the zips, or have the session moved to a folder of your choice. The whole project source is also saved as `C:\Users\pacsl\Games\Heartlight_Project_Source.zip` (code, data, docs, cards; the big art/3D files are in the other zips).

### SpicyChat
- [ ] Download the Rulebook **Skill** file (Rulebooks → Create/Import → *Create with AI*) and drop it into the chat, so the 5 Rulebooks can be converted to importable JSON.
- [ ] Import the Spicy cards (PNG) from `export/Heartlight_SpicyChat/3_Spicy/`, or paste from the `.md` sheets.
- [ ] Create one lorebook per girl from `spicychat_lorebooks/<Name>_lorebook.md` (or try the `.json` with one entry first) and attach it in Character Editor → Advanced → Lorebook.

### SillyTavern
- [ ] Import the cards (`export/Heartlight_SillyTavern/`).
- [ ] World Info → import `heartlight_world.json`, `heartlight_canon.json`, each girl's lorebook and `heartlight_game.lorebook.json`.
- [ ] Quick Replies → import `Heartlight_QuickReplies.json` (or create the buttons from the guide).
- [ ] Character Expressions → open each girl's chat → *Upload sprite pack (ZIP)* with her zip from `sprites/`; set classification to *Main API* or *Local*.
- [ ] Upload backgrounds (`*_1920.jpg`).
- [ ] Play a test round (Start → Talk → Give gift → Next time) and report any error messages.

### Midnight and Tipsy Chat
- [ ] Try importing a PNG card from the SpicyChat set; if it isn't supported, paste from the `.md` sheets.
- [ ] Check each platform's content rules before uploading the spicy versions.

### Sims 4 and Second Life
- [ ] Follow `bible/Platforms/Sims4.md` and `SecondLife.md`; check the trait, career and pack names against what you have installed.

### Godot demo
- [ ] Play it: double-click `C:\Users\pacsl\Games\heartlight\Play_Heartlight.bat` (start KoboldCpp first if you want to type to the girls). The tutorial shows the controls; F1 shows it again.
- [ ] Report anything odd (with a screenshot if you can). It passes 343 automatic checks but hasn't been played by hand yet.
- [ ] New versions: put `Install_Heartlight.bat` next to `Heartlight_Godot_Demo.zip` (Downloads is fine) and double-click it. It installs to `C:\Users\pacsl\Games\heartlight`, keeps your old version as `heartlight_previous`, keeps your own mods, makes a desktop shortcut and never touches your save. To unzip by hand instead, use a short folder such as `C:\Games`, never inside an older copy (Windows skips files whose full path is over 260 characters).
- [ ] Optional: in Godot's Project Manager, remove the two old Heartlight entries marked missing.

### Mods (optional)
- [ ] Try a mod: in `C:\Users\pacsl\Games\heartlight\mods\` rename `_example_character_cards` to `example_character_cards` (Corin appears on the plaza), or drop any character card into a mod's `cards\` folder. Tutorial: `MODDING.md`.

### OpenSim
- [ ] On a local OpenSim (same PC as KoboldCpp), follow `opensim/README.md`: allow `127.0.0.1:5001` in OpenSim.ini, build one girl, and send me any error from the script window (the script hasn't run in-world yet).

### Unreal Engine (later, if ever)
- [ ] Hardware: the current PC (AMD Vega 8 integrated graphics) can't run UE5 + a local LLM; plan for a dedicated NVIDIA GPU with 12–16 GB VRAM.
- [ ] Then start with `style-test-guide.md` (step 1); the CSVs in `bible/data/` import as DataTables later.

### PC upkeep
- [ ] **First:** stop the Advanced SystemCare duplicate clean (started 25 Nov 08:26). It moves one copy of every "duplicate" to the Recycle Bin, including files programs need (Python stopped working).
- [ ] Then double-click `C:\Users\pacsl\Games\Restore_After_Cleanup.bat`: it lists what it can put back (about 27,000 items: Python, open-webui, AppData, VS Code, Codex, AMD drivers, caches) and asks before changing anything. It never overwrites, and leaves Windows.old and your Downloads/Documents/Saved Games in the bin.
- [ ] In future, exclude program folders, `AppData`, `C:\Python314` and `C:\Users\pacsl\Games` from duplicate cleaning.
- [ ] Only after that, empty the Recycle Bin once you've checked it: old test copies, temp files, demo versions older than the last two, and the export zips from before their paths were fixed (all restorable until you empty it).
- [ ] Windows Update cache (1.4 GB): Start → *Disk Cleanup* → *Clean up system files* → tick *Windows Update Cleanup* (needs administrator rights).
- [ ] `Downloads\New folder (4)` is 15.7 GB; check what's in it.

## Known small flaws (fix on request)
- Pip's portrait has a sun graphic behind him; Nell's hair came out pinkish instead of chestnut; Old Marrow looks sturdier than "tiny".
- Mira's sticker has a faint light halo at close range.
- Ys's flirty avatar: briefs came out black instead of orange.
- The SillyTavern game scripts follow the official STscript reference but have not been run inside SillyTavern yet.
