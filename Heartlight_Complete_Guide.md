# Heartlight: complete guide

Everything made for **Heartlight**, a cozy fantasy dating sim with a local AI. It covers what each package is, how to use it, and which versions exist. All characters are adults; romance is consensual.

Leads: **Mira Solenne** (24, astronomer), **Seren Aldwyn** (26, herbalist on the houseboat Saltbloom), **Lys Aurel** (22, sun priestess), **Kaori Vell** (28, harbor guard captain), **Ys Brann** (30, blacksmith). There are also 15 townsfolk.

---

## 1. Packages (in `export/`)

Every package has a `_previous` version so you can roll back (the Godot demo also keeps `_older`).

| Package | What it is | Use it in |
|---|---|---|
| `Heartlight_SillyTavern.zip` | 15 character cards (Normal, Night-in, Spicy × 5 girls), V2 + V3 PNG, plus lorebooks | SillyTavern |
| `Heartlight_SpicyChat.zip` | Same 15 cards with legacy fields, plus copy-paste `.md` sheets | SpicyChat, Midnight, Tipsy Chat |
| `Heartlight_SillyTavern_Game.zip` | Game lorebook, 9 Quick Reply buttons, guide, sprite packs (28 emotions per girl) | SillyTavern as a game |
| `Heartlight_Bible_Pack.zip` | World bible, rulebook, character and NPC bibles, platform guides (SillyTavern, Sims 4, Second Life, others), Unreal CSVs, this overview | Reference for every platform |
| `Heartlight_Art.zip` | Portraits, Night-in looks, flirty avatars, stickers, 20+ backgrounds, NPC portraits | Anywhere |
| `Heartlight_3D_Saltbloom.zip` | Seren's houseboat (GLB, glTF, FBX, DAE, parts, one palette texture) | Godot, Unity, Unreal, Blender, Second Life/OpenSim (DAE) |
| `Heartlight_3D_Player.zip` | Player character, rigged, Idle + Walk | Same |
| `Heartlight_3D_Girls.zip` | The 5 girls as 3D anime models, rigged, Idle + Walk, with parts and previews | Same |
| `Heartlight_Godot_Demo.zip` | The playable game (see section 3) | Godot 4.7 |
| `Heartlight_OpenSim_NPC_Chat.zip` | LSL script, persona notecards, 12 mood pictures per girl | Your own local OpenSim |

---

## 2. Chat platforms

### SillyTavern
1. Import the cards from the SillyTavern package.
2. **World Info** → import `heartlight_world.json`, `heartlight_canon.json`, each girl's lorebook and `heartlight_game.lorebook.json`.
3. **Quick Replies** → import `Heartlight_QuickReplies.json` (Start, Talk, Give gift, Next time, ...).
4. **Character Expressions** → open her chat → *Upload sprite pack (ZIP)* with her zip from `sprites/`; set classification to *Main API* or *Local*.
5. Upload the backgrounds (`*_1920.jpg`).
6. Connect to your KoboldCpp (port 5001).

### SpicyChat, Midnight, Tipsy Chat
- Import the PNG cards, or paste from the `.md` sheets (they follow each site's field limits).
- Lorebooks: `spicychat_lorebooks/<Name>_lorebook.md` (one merged lorebook per girl).
- Rulebooks: designs in `spicychat_rulebooks/`. To convert them to importable JSON, send me SpicyChat's Rulebook **Skill** file.
- Check each site's content rules before uploading the Spicy versions.

### Sims 4 and Second Life
Follow `bible/Platforms/Sims4.md` and `SecondLife.md`. Check the trait, career and pack names against what you have installed.

---

## 3. The Godot game (demo)

**Play:** double-click `C:\Users\pacsl\Games\heartlight\Play_Heartlight.bat`. The previous build is kept in `heartlight_previous`.
- New copy from the zip: unzip into a **short** folder such as `C:\Games`, never inside an older copy. Windows skips files whose full path is longer than 260 characters.
- Start **KoboldCpp** first if you want to type to the girls; the game finds it by itself.

**What's in it**
- The harbor town: grass, a tiled plaza, cobbled quay, shops, fountain, pier and the Saltbloom houseboat (board it over the gangway at the bow).
- The 5 girls as **3D models** that turn to face you; their **flat pictures** are the portrait and 12 emotions in conversations. The 15 townsfolk are flat cut-outs.
- Talk, gifts (loved/liked/neutral/disliked), dates from 300 affection, heart events, festivals.
- **The Silver Tankard** (E at its door): Kaori's tavern, open from noon until night. In the evening Nell plays and most of the girls come by (Mira on Tideday and Hearthday). With your purse (60 marks a day, more for an afternoon shift) you can order the stew, buy her a drink, ask her to dance (from 100 affection), and tip Nell; every 100 marks in tips she sings a new song about you and your sweetheart.
- **Day and night run in real time**: one game day takes 24 real minutes (6 per time of day). The clock pauses in conversations and the HUD shows when the next time of day starts; N skips ahead.
- Only the 5 heroines are romanceable (affection, gifts, dates, heart events). The 15 townsfolk are supporting characters you can talk and AI-chat with; this is by design.
- **AI chat** in every conversation: type in the box, press Enter. She answers in character and her expression follows her mood.
- **Manga look**: cel shading, screentone shadows, ink outlines, a white speech panel.
- **Classic camera** (default): the fixed overhead view of the old Final Fantasy games, no perspective, sharp graphics. Press **P** for the optional retro pixel look (big pixels, 15-bit colour).
- **Tutorial** at the start of a new game (Skip button, F1 shows it again).
- Saving: automatic, with a `.bak` backup. F9 twice starts a new game.

**Controls**
| Key | Action |
|---|---|
| WASD / arrows | Walk |
| E / Enter | Talk to the person nearby, or go through a door |
| Right-drag, or left-drag on open ground | Turn the camera |
| Mouse wheel, + / − | Zoom |
| Z / C | Rotate (Classic view settles on the nearest corner) |
| V | Camera: Classic → Follow → Free |
| Home | Reset the camera |
| N / Tab / F5 | Next time of day / everyone's affection / save |
| F1 | Tutorial |
| Esc | Close the conversation |
| Buttons at the bottom right | Turn, Zoom, Reset, Camera mode |

**Settings** (`data/settings.json`)
- `"camera"`: `classic`, `follow` or `free`
- `"retro_pixels"`: `0` = sharp graphics (the default); 2–4 = start with the retro pixel look (P switches it in the game)
- `"girls_3d"`: `false` for flat cut-outs
- `"manga_style"`: `false` for the soft look
- `"tutorial"`: `false` to never show it
- `"day_minutes"`: real minutes per game day (`24` default, `360` = like Second Life, `0` = only N moves time)
- `"llm_max_tokens"`: reply length (`300`); a reply that still runs out is trimmed back to its last full sentence
- `"llm_enabled"`, `"llm_url"`, `"llm_max_tokens"`: the AI connection

**Mods** (tutorial: `MODDING.md` in the game folder)
- Put a folder into `mods\`:
  - `mod.json` for your own girls, townsfolk, lines, gifts and festivals;
  - **character cards** (SillyTavern, chub, TavernAI, SpicyChat; PNG or JSON) in `cards\` become girls to date, and in `townsfolk\` townsfolk. A card of an existing girl (for example her Night-in card) updates her;
  - **SillyTavern lorebooks** in `lorebooks\`;
  - pictures, and **3D models** (`.glb .gltf .vrm .fbx` directly, `.dae .obj .blend` after **Convert_Models.bat**).
- **Export_Cards.bat** saves every character as a SillyTavern card.
- Folders starting with `_` are off (template and examples).
- The AI also gets facts from the game's own lorebooks (`data\lore\`) when their key words come up.

**Tests:** 343 automatic checks, run with `godot --headless --path . res://tests/smoke_test.tscn`. They save to their own file and never touch your save.

---

## 4. 3D models (Blender)

- Builders: `blender/build_saltbloom.py`, `build_player.py`, `build_girls.py` (`-- mira`, `seren`, `lys`, `kaori` or `ys`).
- Run with `blender-launcher.exe -b --factory-startup -P <script>`. `hl_blender.py` must sit next to the script.
- Outputs:
  - GLB / glTF for Godot, Unity and the web
  - FBX for Unreal and Unity
  - DAE for OpenSim and Second Life (as props; a wearable SL avatar needs the SL skeleton)
  - each part separately, plus one palette texture
- Each model folder has a README. Older versions are in `blender/models/_versions/`.

---

## 5. OpenSim NPC chat

Each girl becomes a prim that chats in local chat through **your** KoboldCpp, with 12 mood pictures.
1. In `OpenSim.ini`, set `[Network] OutboundDisallowForUserScriptsExcept = 127.0.0.1:5001` and `[ScriptsHttpRequestModule] RequestsTimeOut = 60000`, then restart the region.
2. Upload her 12 textures. Then make a box 1.75 × 0.02 × 1.75, add the script, and a notecard named `persona` with her persona text.
3. Say her name nearby or touch her.

This only works on an OpenSim running on the same PC as KoboldCpp, not on hosted grids. The script hasn't run in-world yet, so please send me any error. Details: `opensim/README.md`.

---

## 6. Editing and rebuilding

- `canon.py` is the single source for the world and characters. After editing it, run `python rebuild_all.py` (it snapshots first); `python rebuild_all.py --rollback` undoes the last rebuild.
- Godot data: `python build_godot_data.py`.
- Godot demo zip: `godot/build_demo_zip.ps1` (makes a clean, pre-imported build).
- Working with another AI (for example when one hits its usage limit): `AI_HANDOFF.md` has the project map, rules, commands, status and a paste-in brief. `AGENTS.md`, `CLAUDE.md` and `GEMINI.md` point to it. The full source is in `Heartlight_Project_Source.zip`.

## 7. Versions kept (rollback)
- Every package: `_previous.zip` (Godot demo also `_older.zip`).
- Generated files: `_versions/previous/`.
- Godot scripts and screenshots: `godot/_versions/` (last two versions).
- 3D models: `blender/models/_versions/`.
- Your game: `C:\Users\pacsl\Games\heartlight_previous`. Your save: `%APPDATA%\Godot\app_userdata\Heartlight\heartlight_save.json`, plus `.bak` and a backup from 25 Nov.

## 8. Still open
- SpicyChat Rulebooks need the Skill file from you.
- OpenSim: first in-world test.
- Play the Godot demo by hand and report anything odd.
- Small art flaws listed in `START_HERE.md`.
- Never use a **duplicate file cleaner** on program folders, AppData, `C:\Python314` or the game: it removes files programs need.
