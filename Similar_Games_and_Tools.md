# How similar games and maker tools do it (notes for Heartlight)

Goal: borrow proven ideas instead of inventing our own. Researched 2026-11-26. The sources are at the end; some are community pages, so check details before relying on them.

## Already in Heartlight
| Idea | Where it comes from | In Heartlight |
|---|---|---|
| Hearts, gift likes, birthdays, festivals, heart events | Harvest Moon / Story of Seasons, Stardew Valley | affection 0-1000, gifts, festivals, heart events |
| Shopkeeper behind the counter, opening hours | Stardew Valley, Harvest Moon | Kaori's bar (Silver Tankard); Seren's tea bar on the Saltbloom (new) |
| Characters go to places at set times | Stardew schedule files | `Game.TAVERN_SCHEDULE` (evenings at the tavern), Seren deck ↔ bar |
| Text read aloud by the computer's own voices, switched with one key | Ren'Py "self-voicing" (V key, uses the OS speech synthesizer) | `voice.gd`, R key, Windows voices; Edge voices optional |
| `{{user}}` / `{{char}}` macros in cards and prompts | SillyTavern, SpicyChat | filled in before the AI sees them (`Game.for_ai`); `{{character}}` also works |
| Character cards and lorebooks | SillyTavern (V2/V3 cards, World Info) | import, export, lore in the prompt |

## Worth taking next (most useful first)
1. **Schedules as data, like Stardew Valley.** Stardew keeps one schedule file per character. Each entry is a time, a map, a tile x/y, the direction to face on arrival, and an optional animation. Animations have three parts: arrive, loop, leave. A `square_X_Y` entry lets the NPC wander inside a small rectangle. **For Heartlight:** turn the canon schedules in `canon.py` (morning, afternoon, evening and night, weekday and restday) into one schedule table per character in `game_data.json`, holding spot, facing, idle and optional wander. Every girl and townsperson then moves through the day, not only the tavern guests. Mods can use the same format.
2. **Event pages, like RPG Maker.** An event has pages. Each page has conditions (switches, self switches, variables), a picture, a trigger (action button, player touch, autorun, parallel) and a list of commands. The last page whose conditions are met is the active one. Move routes can wait until the walk is finished. **For Heartlight:** a small `events` list in `mod.json`: when (place, time, affection, flag) → do (say, walk to, give item, set flag, start a heart event). Modders could then add scenes without writing code. This also replaces the special cases like the tavern and the Saltbloom.
3. **Ready-made dialogue tools for Godot.** If authored dialogue grows, use an existing tool rather than our own format:
   - **Dialogue Manager** (MIT licence, GDScript, stable) is the safest choice.
   - **Yarn Spinner** also runs in other engines.
   - **Dialogic 2** is still marked alpha.
4. **Mute per character, like Ren'Py voice tags.** Ren'Py lets players mute single characters. **For Heartlight:** a `voice_mute` list in settings, and later a small voice menu.
5. **More tavern macros.** SillyTavern also has `{{random:a,b,c}}` (pick one at random). Supporting it in mod lines gives variety for free.
6. **Shops as menus with stock.** The farming games sell through a counter menu with daily stock. Hettie's bakery, Ys's forge and the Driftwood Remedy could reuse the tea-bar code: owner behind the counter, opening hours, a few items for marks, gifts bought with the purse.

## What we deliberately don't copy
- Any game's characters, art, names or maps. Heartlight only uses the ideas: schedules, counters, event pages, self-voicing.
- RPG Maker's tile maps. Heartlight is 3D in Godot. Its "map" is `main.gd` plus the interiors (`tavern.gd`, `saltbloom.gd`).

## Sources
- Stardew Valley wiki: [Modding:NPC data](https://stardewvalleywiki.com/Modding:NPC_data), [Modder Guide/Game Fundamentals](https://stardewvalleywiki.com/Modding:Modder_Guide/Game_Fundamentals), [Modding:Event data](https://stardewvalleywiki.com/Modding:Event_data), schedule format as quoted in [this wiki revision](https://stardewvalleywiki.com/Special:MobileDiff/62439...152760)
- RPG Maker: [MZ help, event settings](https://rpgmakerofficial.com/product/MZ_help-en/01_09_03.html), [MV help, map event settings](https://rpgmakerofficial.com/product/MV_Help/page/01_09_03.html), [Cutscene basics](https://www.rpgmakerweb.com/blog/cutscene-basics), [VisuStella Events and Movement Core](https://www.yanfly.moe/wiki/Events_and_Movement_Core)
- Ren'Py: self-voicing and voice docs ([voice.rst](https://sources.debian.org/src/renpy/7.1.3%2Bdfsg-2/sphinx/source/voice.rst), [self-voicing translation page](https://translations.launchpad.net/renpy-doc/trunk/+pots/self-voicing/es))
- Godot dialogue tools: [Dialogue Manager](https://store.godotengine.org/asset/nathanhoad/dialogue-manager/), [Yarn Spinner for Godot](https://yarnspinner.dev/docs/godot/), [Dialogic](https://github.com/Jowan-Spooner/dialogic)
- SillyTavern: [Macros](https://docs.sillytavern.app/usage/core-concepts/macros/)
