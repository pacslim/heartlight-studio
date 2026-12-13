# Heartlight girls in OpenSim, chatting through your local AI

Each girl is a flat prim with her picture. Say her name in local chat (or touch her) and she answers in character through **KoboldCpp on your own PC**. Her picture changes with her mood (12 emotions).

**Where it works:** a **local OpenSim** that runs on the same PC as KoboldCpp (a standalone OpenSim, or DreamGrid). It does **not** work on hosted grids like Alife Virtual or OSGrid regions running elsewhere, nor in Second Life: their servers cannot reach the KoboldCpp on your PC.

## Package contents
| File | What it is |
|---|---|
| `Heartlight_NPC_Chat.lsl` | The chat script (one per girl) |
| `notecards/<Name>_persona.txt` | Her character, for a notecard named **persona** |
| `textures/<Name>/<emotion>.png` | 12 transparent 1024×1024 pictures: neutral, joy, love, desire, embarrassment, nervousness, surprise, sadness, anger, curiosity, amusement, excitement |
| `build_opensim.py` | Rebuilds the notecards from the Heartlight cards; `--test` checks them against KoboldCpp |

## 1. KoboldCpp
Start KoboldCpp with your model as usual (port **5001**). Ollama or LM Studio also work: change `LLM_URL` (and `MODEL`) at the top of the script.

## 2. Allow OpenSim scripts to reach KoboldCpp (once)
OpenSim blocks script HTTP calls to your own PC (127.0.0.0/8) by default. In your region's **OpenSim.ini** add:

```ini
[Network]
    ; let scripts call the local AI (KoboldCpp) - only this address and port
    OutboundDisallowForUserScriptsExcept = 127.0.0.1:5001
    ; optional: allow longer AI replies (default 2048 bytes is enough for short replies)
    HttpBodyMaxLenMAX = 16384

[ScriptsHttpRequestModule]
    ; give a CPU-only KoboldCpp up to 60 s to answer (default 30000, maximum 60000)
    RequestsTimeOut = 60000
```

If a `[Network]` section already exists, add the lines inside it instead of creating a second one. Restart the region afterwards.

**DreamGrid:** DreamGrid writes its own OpenSim.ini files for each region. Check your DreamGrid manual for where custom OpenSim.ini settings go, so they are not overwritten.

These settings come from OpenSim's own `OpenSim.ini.example` and `OpenSimDefaults.ini`. Opening only `127.0.0.1:5001` keeps all other local addresses blocked.

## 3. Build her in-world (Firestorm)
1. **Build → Upload → Bulk upload** the 12 PNGs from `textures/Mira/` (free on your own OpenSim). Keep the file names: the script looks for textures called `neutral`, `joy`, `love` and so on.
2. Rez a **box**. Size **X 1.75, Y 0.02, Z 1.75** m, standing upright. Name it anything; the script renames it to her.
3. **Texture tab:** Alpha mode **Alpha masking** (cutoff about 128) gives clean edges. Full bright is optional.
4. **Content tab:**
   - drag in the 12 textures
   - **New Script**, replace its text with `Heartlight_NPC_Chat.lsl`, save
   - **New Note**, name it **persona**, paste the text of `notecards/Mira_persona.txt`, save
5. She says *"Mira Solenne is ready"* to you, and floating text shows her name.

Repeat with another prim for Seren, Lys, Kaori or Ys.

## 4. Talk
- Say her name nearby: `hi Mira, what are you reading?`
- Or touch her to start a conversation. She then hears everything you say within 15 m, until you're quiet for 5 minutes.
- Replies take about 15–30 s on your CPU KoboldCpp (tested: Mira 24 s, Seren 18 s). The floating text shows *(thinking...)* meanwhile.
- Settings at the top of the script: `HEAR_RANGE`, `MAX_TOKENS` (reply length), `IDLE_SECONDS`, `MAX_HISTORY`.

## Troubleshooting (she tells you, the owner)
| Message | Fix |
|---|---|
| `AI error 499` | Usually blocked or timed out. Check the OpenSim.ini lines (step 2), restart the region, and make sure KoboldCpp is running. |
| `HTTP request was refused` | Too many requests too fast: OpenSim allows about one per second per prim. Wait a moment. |
| `Add a notecard named "persona"` | The notecard must be called exactly **persona**. |
| Her picture doesn't change | The textures must be in her Content with the exact emotion names. |

## Status
- The AI request this script sends was tested against your KoboldCpp (L3-8B-Stheno): correct replies, 565–651 bytes, 18–24 s.
- The LSL script itself has not been run in-world yet (there's no OpenSim server on this PC), so the first time you try it, send me any error from the script window.
