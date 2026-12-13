"""Build godot/heartlight/data/game_data.json from canon.py and the character cards.

Run:  python build_godot_data.py
The Godot demo reads only this file, so editing canon.py + rerunning keeps the game in sync.
"""
import json, os, shutil, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import canon as C

OUT = os.path.join(HERE, "godot", "heartlight", "data", "game_data.json")

# where each character stands in the harbor demo: (x, z, height above ground) in metres.
# Quay top is y=0 for z >= -3.5; the Saltbloom is moored alongside at x -3..7, z -7.1..-3.5 (deck level with the quay).
# seren: a free deck spot on the Saltbloom between the herb pots and planters
SPOTS = {"seren": (4.6, -4.6, 0.0), "mira": (-6.0, 3.0, 0.0), "lys": (6.0, 6.0, 0.0), "kaori": (-14.6, 15.2, 0.0), "ys": (14.0, 14.5, 0.0),
         "old_marrow": (-7.0, -8.5, 0.0), "aldric": (9.5, -1.8, 0.0), "odile": (2.6, 9.5, 0.0), "nell": (-8.5, 15.0, 0.0),
         "hettie": (5.0, 15.5, 0.0), "peri": (-4.8, 3.6, 0.0), "sister_wren": (-17.0, 9.0, 0.0), "pip": (9.5, 16.0, 0.0)}


def card(name):
    with open(os.path.join(HERE, f"{name}.card.json"), encoding="utf-8") as f:
        return json.load(f)["data"]


def main():
    leads = {}
    for l in C.LEADS:
        d = card(l["card"])
        short = l["name"].split('"')[1] if '"' in l["name"] else l["name"].split()[0]
        leads[l["id"]] = {
            "name": l["name"].replace('"', ""), "short": short, "age": l["age"], "role": l["role"], "featured": l["featured"],
            "color": l["colors"]["hair"], "spot": SPOTS.get(l["id"], (0, 0, 0)),
            "greeting": d["first_mes"], "speech": l["speech"], "likes": l["likes"], "gifts": l["gifts"],
            "heart_events": [{"n": n, "need": p, "title": t, "text": x} for n, p, t, x in l["heart_events"]],
            "dates": l["dates"],
            "persona": d["description"].replace("{{char}}", short) + "\n\nPersonality: " + d["personality"],
        }
    npcs = {}
    for n in C.NPCS:
        if n["id"] not in SPOTS:
            continue
        npcs[n["id"]] = {"name": n["name"].replace('"', ""), "role": n["role"], "greeting": n["greeting"], "hook": n["hook"],
                         "spot": SPOTS[n["id"]], "personality": n["personality"]}
    gifts = sorted({g for l in C.LEADS for k in ("loved", "liked") for g in l["gifts"][k]})
    data = {"world": {"name": C.WORLD["name"], "tagline": C.WORLD["tagline"]},
            "calendar": {"phases": list(C.CALENDAR["day_phases"].keys()), "seasons": ["Spring", "Summer", "Autumn", "Winter"],
                         "events": [{"season": s, "day": d, "name": n, "text": x} for s, d, n, x in C.CALENDAR["events"]]},
            "tiers": [{"name": n, "from": int(r.split("-")[0])} for n, r, _ in C.RULES["affection"]["tiers"]],
            "gift_points": {"loved": 80, "liked": 45, "neutral": 20, "disliked": -40},
            "gift_shop": gifts, "leads": leads, "npcs": npcs}
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    # the game's lorebooks (SillyTavern world info), named by character id: data/lore/world.json + <id>.json
    lore_dir = os.path.join(os.path.dirname(OUT), "lore")
    os.makedirs(lore_dir, exist_ok=True)
    for src, dst in [("heartlight_world.json", "world.json")] + [(f"{l['card']}.lorebook.json", f"{l['id']}.json") for l in C.LEADS]:
        p = os.path.join(HERE, "lorebooks", src)
        if os.path.exists(p):
            shutil.copyfile(p, os.path.join(lore_dir, dst))
    print(f"game_data.json: {len(leads)} leads, {len(npcs)} NPCs, {len(gifts)} gifts, {len(data['calendar']['events'])} events")


if __name__ == "__main__":
    main()
