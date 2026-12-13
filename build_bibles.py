"""Build every Heartlight document from canon.py.

Run:  python build_bibles.py
Writes:
  bible/World_Bible.md, bible/Rulebook.md
  bible/Characters/*.md               (lead bibles + NPC sheets)
  bible/Platforms/*.md                (SillyTavern, Sims 4, Second Life, other platforms)
  bible/data/canon.json               (everything, for any engine)
  bible/data/*.csv                    (gifts, schedules, events, heart events; Unreal DataTable friendly)
  lorebooks/heartlight_canon.json     (SillyTavern World Info: NPCs, calendar, magic, economy, places)
  cards_npc/*.png + json/             (V2 cards for every NPC, placeholder portrait)
"""
import csv, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import canon as C
from convert_cards import placeholder_png, write_png, with_legacy

B = os.path.join(HERE, "bible")
U = "{{user}}"


def player_text(text):
    """Replace {{user}} with 'the player' in documents, capitalised at sentence or cell starts."""
    import re
    text = text.replace(U + "'s", "the player's").replace(U, "the player")
    return re.sub(r"(^|[.!?]\s+|\|\s+|\n\s*[-*]?\s*|\"\s*)the player", lambda m: m.group(1) + "The player", text)


def w(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(player_text(text) if path.endswith(".md") else text)


def table(rows, head):
    out = ["| " + " | ".join(head) + " |", "|" + "---|" * len(head)]
    out += ["| " + " | ".join(str(c).replace("|", "/") for c in r) + " |" for r in rows]
    return "\n".join(out)


def bullets(items):
    return "\n".join(f"- {i}" for i in items)


def fname(name):
    return "".join(c for c in name.replace('"', "") if c.isalnum() or c in " -_").strip().replace(" ", "_")


# ---------------------------------------------------------------- world bible
def world_bible():
    W = C.WORLD
    s = [f"# {W['name']}: World Bible", "", f"*{W['tagline']}*", "", f"**Genre:** {W['genre']}", "",
         "## Tone and content rules", "", bullets(W["tone"]), "",
         "## Overview", "", W["overview"], "", "## The kingdom of Aster", "", W["kingdom"], "",
         "## History", "", table(W["history"], ["When", "What happened"]), "",
         "## Places", ""]
    for L in C.LOCATIONS:
        s += [f"### {L['name']} ({L['district']})", "", L["desc"], "", f"**Who you'll find there:** {L['who']}",
              (f"  \n**Background art:** `{L['bg']}`" if L["bg"] else "  \n**Background art:** not yet made"), ""]
    cal = C.CALENDAR
    s += ["## Calendar", "", cal["structure"], "", table(cal["day_phases"].items(), ["Phase", "Time"]), "",
          "**Seasonal constellations:** " + ", ".join(f"{k}: {v}" for k, v in cal["constellations"].items()), "",
          table([(se, d, n, x) for se, d, n, x in cal["events"]], ["Season", "Day", "Event", "What happens"]), "",
          "## Magic", "", C.MAGIC["principle"], "", table(C.MAGIC["schools"], ["School", "How it works", "Who uses it"]), "",
          "**Limits:**", "", bullets(C.MAGIC["limits"]), "",
          "## Economy", "", C.ECONOMY["currency"], "", table(C.ECONOMY["prices"], ["Item", "Price"]), "", C.ECONOMY["player_income"], "",
          "## Institutions", "", table(C.INSTITUTIONS, ["Name", "About"]), "",
          "## Cast", "", "### Romance leads", "",
          table([(("★ " if l["featured"] else "") + l["name"], l["age"], l["role"], l["dere"]) for l in C.LEADS], ["Name", "Age", "Role", "Type"]),
          "", "★ = featured lead", "", "### Townsfolk and NPCs", "",
          table([(n["name"], n["age"], n["role"]) for n in C.NPCS], ["Name", "Age", "Role"]), "",
          "## Relationships", "", table(C.RELATIONSHIPS, ["Who", "With", "How they get along"]), ""]
    w(os.path.join(B, "World_Bible.md"), "\n".join(s))


# ---------------------------------------------------------------- character bibles
def lead_bible(l):
    s = [f"# {l['name']}{'  ★ featured lead' if l['featured'] else ''}", "", f"**{l['role']}**", "",
         table([("Age", l["age"]), ("Birthday", l["birthday"]), ("Pronouns", l["pronouns"]), ("Dere type", l["dere"]),
                ("Home", l["home"]), ("Work", l["work"]), ("Hair colour", l["colors"]["hair"]), ("Eye colour", l["colors"]["eyes"]),
                ("Accent colours", ", ".join(l["colors"]["accents"]))], ["", ""]), "",
         "## Appearance", "", l["appearance"], "", "## Personality", "", l["personality"], "",
         "## Voice", "", bullets(l["speech"]), "",
         "## Likes and dislikes", "", "**Likes:** " + ", ".join(l["likes"]), "", "**Dislikes:** " + ", ".join(l["dislikes"]), "",
         "## Gifts", "", table([(k.capitalize(), ", ".join(v)) for k, v in l["gifts"].items()], ["Reaction", "Items"]), "",
         "## Schedule", "", table([(ph, l["schedule"]["weekday"][ph], l["schedule"]["restday"][ph]) for ph in C.CALENDAR["day_phases"]],
                                  ["Phase", "Weekdays", "Restday"]), "",
         "## Family and ties", "", l["family"], "", "## Secret", "", l["secret"], "", "## Story arc", "", l["arc"], "",
         "## Heart events", "", table([(f"{n}", f"{pts}", t, d) for n, pts, t, d in l["heart_events"]], ["#", "Affection", "Event", "What happens"]), "",
         "## Date ideas", "", bullets(l["dates"]), "",
         "## Relationships", "", bullets([f"**{b}**: {t}" for a, b, t in C.RELATIONSHIPS if l["name"].split()[0].strip('"') in (a,)] +
                                         [f"**{a}**: {t}" for a, b, t in C.RELATIONSHIPS if l["name"].split()[0].strip('"') == b]) or "- (none listed)", "",
         "## Connected NPCs", "", bullets([f"**{n['name']}**, {n['role']}" for n in C.NPCS if l["id"] in n["linked"]]) or "- (none)", "",
         "## Files", "", f"- Card: `{l['card']}.card.json` / spicy: `cards_spicy/json/{l['card']}.spicy.card.json`",
         f"- Lorebook: `lorebooks/{l['card']}.lorebook.json`", ""]
    return "\n".join(s)


def npc_sheet(n):
    has_art = os.path.exists(os.path.join(HERE, "art", "npcs", f"npc_{n['id']}_card.png"))
    art = [f"![{n['name']}](../../../art/npcs/npc_{n['id']}_card.png)", ""] if has_art else []
    s = [f"# {n['name']}", ""] + art + [f"**{n['role']}**", "", table([("Age", n["age"]), ("Connected to", ", ".join(
        next(l["name"] for l in C.LEADS if l["id"] == i) for i in n["linked"]) or "-"), ("Romanceable", n.get("romanceable", "no"))], ["", ""]), "",
         "## Look", "", n["look"], "", "## Personality", "", n["personality"], "", "## Story hook", "", n["hook"], "",
         "## Sample greeting", "", n["greeting"], ""]
    return "\n".join(s)


# ---------------------------------------------------------------- rulebook
def rulebook():
    R = C.RULES
    a = R["affection"]
    s = ["# Heartlight Rulebook", "", "Game systems for the Unreal build, and house rules for tabletop or roleplay use.", "",
         "## Affection", "", a["scale"], "", table(a["tiers"], ["Tier", "Points", "Unlocks"]), "", table(a["gains"], ["Action", "Affection"]), "", a["notes"], "",
         "## Rivalry and jealousy", "", R["rivalry"], "", "## Wardrobe unlocks", "", table(R["wardrobe"], ["Outfit", "Unlocked at"]), "",
         "## Time", "", R["time"], "", table(C.CALENDAR["day_phases"].items(), ["Phase", "Time"]), "",
         "## Heart events", ""]
    for l in C.LEADS:
        s += [f"### {l['name']}", "", table([(n, p, t) for n, p, t, _ in l["heart_events"]], ["#", "Affection", "Event"]), ""]
    s += ["## Gifts at a glance", "", table([(l["name"], ", ".join(l["gifts"]["loved"]), ", ".join(l["gifts"]["disliked"])) for l in C.LEADS],
                                             ["Lead", "Loved", "Disliked"]), "",
          "## Festival calendar", "", table([(se, d, n) for se, d, n, _ in C.CALENDAR["events"]], ["Season", "Day", "Event"]), "",
          "## AI chat (local LLM) rules", "", bullets(R["llm"]), "", "## Content rules", "", bullets(R["content"]), ""]
    w(os.path.join(B, "Rulebook.md"), "\n".join(s))


# ---------------------------------------------------------------- platform guides
def guide_sillytavern():
    s = ["# Heartlight on SillyTavern", "",
         "1. **Cards:** import the PNGs from `export/Heartlight_SillyTavern/` (Normal, Night-in or Spicy).",
         "2. **Lorebooks:** World Info, then Import: `heartlight_world.json`, `heartlight_canon.json` (NPCs, calendar, magic, economy) and each girl's own lorebook. Turn the two world books on globally; link each personal book to its character with the globe icon.",
         "3. **NPCs:** import the cards in `cards_npc/` for side characters (portraits are placeholders until art is made).",
         "4. **Backgrounds:** upload the `*_1920.jpg` files from `art/backgrounds` and `art/characters`.",
         "5. **Sprites:** put each transparent sticker in `characters/<Name>/` as `neutral.png`; add more expressions later.",
         "6. **Group chat:** create a group with the five leads, set the Silver Tankard background, and use the scenario: \"An evening at the Silver Tankard; Nell is playing, Kaori is behind the bar.\"", ""]
    w(os.path.join(B, "Platforms", "SillyTavern.md"), "\n".join(s))


def guide_sims4():
    s = ["# Heartlight in The Sims 4", "",
         "A recreation guide: build the cast in Create a Sim and the town as lots. Trait, aspiration and career names are from the base game and common packs; check what you have installed. Fantasy outfits and hair usually need custom content (CC).", "",
         "## Where to build", "",
         bullets(["**Brindleton Bay** (Cats & Dogs) for the harbor, pier and Seren's apothecary.",
                  "**Windenburg** (Get Together) for the old-town Market Square, the Silver Tankard and the forge.",
                  "**Henford-on-Bagley** (Cottage Living) for the cozy cottage and meadow feel.",
                  "Base game only: any world works; use Willow Creek and build the observatory as a tall round lot."]), "",
         "## Lots", "", table([("Silver Tankard", "Bar / lounge"), ("Driftwood Remedy", "Retail (Get to Work) or residential with a shop corner"),
                               ("Brann Forge", "Residential + workshop (Fabricator from Eco Lifestyle)"), ("Observatory", "Residential, tall round tower with telescope"),
                               ("The Honeycomb", "Café lot"), ("Moonwell", "Spa lot (Spa Day) or a hot-spring build"), ("Player cottage", "Small residential")],
                              ["Place", "Lot type"]), "",
         "## The cast", ""]
    for l in C.LEADS:
        ss = l["sims4"]
        s += [f"### {l['name']}{' ★' if l['featured'] else ''}", "",
              table([("Life stage", "Young Adult" if l["age"] < 30 else "Young Adult or Adult"), ("Traits", ", ".join(ss["traits"])),
                     ("Aspiration", ss["aspiration"]), ("Career", ss["career"]), ("Skills to build", ", ".join(ss["skills"])),
                     ("Hair / eyes (hex)", f"{l['colors']['hair']} / {l['colors']['eyes']}"), ("Lives at", l["home"])], ["", ""]), "",
              f"**CAS notes:** {l['appearance']}", "", f"**Play notes:** {ss['notes']}", ""]
    s += ["## Townies", "", table([(n["name"], "Elder" if isinstance(n["age"], int) and n["age"] >= 60 else ("Adult" if isinstance(n["age"], int) and n["age"] >= 31 else ("Pet (cat)" if n["id"] == "peri" else "Young Adult")), n["role"])
                                   for n in C.NPCS], ["Name", "Life stage", "Role"]), ""]
    w(os.path.join(B, "Platforms", "Sims4.md"), "\n".join(s))


def guide_secondlife():
    s = ["# Heartlight in Second Life", "",
         "Ready-to-paste text for running Heartlight as a roleplay community: a group charter, region rules, and a profile per character.", "",
         "## Group charter (paste into the group description)", "", "```",
         f"HEARTLIGHT ~ cozy seaside fantasy romance roleplay",
         C.WORLD["tagline"], "",
         "Slice-of-life, festivals, gossip and slow-burn romance in a small town above the Glassmere Sea.",
         "All characters must be adults (18+), in look and in story. No exceptions.",
         "Romance is consensual and negotiated OOC. No combat, gore or cruelty.",
         "Lore: see the Heartlight World Bible notecard.", "```", "",
         "## Region rules", "",
         bullets(["Keep romantic roleplay beyond flirting inside regions rated **Adult**, and follow Linden Lab's maturity ratings and community standards.",
                  "Every avatar must clearly read as an adult.",
                  "Stay in character in public areas; use (( )) for OOC.",
                  "Respect consent and limits: ask OOC before anything intimate; a 'no' or a fade-to-black is always fine.",
                  "Festival nights follow the Heartlight calendar (see the World Bible)."]), "",
         "## Character profiles (paste into About / Picks)", ""]
    for l in C.LEADS:
        s += [f"### {l['name']}", "", "```",
              f"{l['name']}, {l['age']}, {l['role']}.",
              l["personality"],
              f"Look: {l['appearance']}",
              f"Find her: {l['schedule']['weekday']['Afternoon']} (afternoons), {l['schedule']['weekday']['Evening']} (evenings).",
              f"RP hook: {l['dates'][0]}. Gift idea: {l['gifts']['loved'][0]}.",
              "```", "",
              f"**Avatar notes:** hair {l['colors']['hair']}, eyes {l['colors']['eyes']}, accents {', '.join(l['colors']['accents'])}. Use a mesh body and head with adult proportions; anime-style heads fit the art.", ""]
    s += ["## Character sheet notecard template", "", "```", "Name:", "Age (18+):", "Role in Heartlight:", "Look:", "Personality:",
          "Relationships:", "Limits / consent notes (OOC):", "```", ""]
    w(os.path.join(B, "Platforms", "SecondLife.md"), "\n".join(s))


def guide_other():
    s = ["# Heartlight on other platforms", "",
         table([("SpicyChat and similar 18+ chat sites", "Import the PNGs from `export/Heartlight_SpicyChat/`, or paste from the `.md` sheets."),
                ("Character.AI-style sites (SFW)", "Use the Normal cards' text; leave out the Spicy content to follow their rules."),
                ("Tabletop / play-by-post RPG", "Use the World Bible + Rulebook; the affection system works as a simple point track."),
                ("Visual novel engines (Ren'Py etc.)", "Backgrounds and stickers are ready as layers; heart events are the scene list."),
                ("Unreal Engine", "Import `bible/data/*.csv` as DataTables (gifts, schedules, events, heart events); `canon.json` holds everything else."),
                ("Writing (fan fiction, novel)", "The bibles are the series guide; keep the content rules.")],
               ["Platform", "How to use the Heartlight files"]), "",
         "Always keep the content rules: adults only, consensual romance, no violence. Each platform also has its own rules; follow them.", ""]
    w(os.path.join(B, "Platforms", "Other_Platforms.md"), "\n".join(s))


# ---------------------------------------------------------------- data exports
def data_exports():
    d = os.path.join(B, "data")
    os.makedirs(d, exist_ok=True)
    full = {k: getattr(C, k) for k in ["WORLD", "LOCATIONS", "CALENDAR", "MAGIC", "ECONOMY", "INSTITUTIONS", "LEADS", "NPCS", "RELATIONSHIPS", "RULES"]}
    with open(os.path.join(d, "canon.json"), "w", encoding="utf-8") as f:
        json.dump(full, f, ensure_ascii=False, indent=2)

    def csvw(name, head, rows):
        with open(os.path.join(d, name), "w", encoding="utf-8", newline="") as f:
            cw = csv.writer(f)
            cw.writerow(head)
            cw.writerows(rows)

    csvw("gifts.csv", ["Name", "Lead", "Item", "Reaction"],
         [(f"{l['id']}_{i}", l["id"], item, r) for l in C.LEADS for r, items in l["gifts"].items() for i, item in enumerate(items)])
    csvw("schedules.csv", ["Name", "Lead", "DayType", "Phase", "Location"],
         [(f"{l['id']}_{dt}_{ph}", l["id"], dt, ph, loc) for l in C.LEADS for dt, phases in l["schedule"].items() for ph, loc in phases.items()])
    csvw("events.csv", ["Name", "Season", "Day", "Event", "Description"],
         [(f"ev_{i}", se, dy, n, x) for i, (se, dy, n, x) in enumerate(C.CALENDAR["events"])])
    csvw("heart_events.csv", ["Name", "Lead", "Number", "AffectionRequired", "Title", "Description"],
         [(f"{l['id']}_he{n}", l["id"], n, p, t, x) for l in C.LEADS for n, p, t, x in l["heart_events"]])


# ---------------------------------------------------------------- lorebook + NPC cards
def lore_entry(uid, keys, content, comment, constant=False):
    return {"uid": uid, "key": keys, "keysecondary": [], "comment": comment, "content": content, "constant": constant,
            "vectorized": False, "selective": True, "selectiveLogic": 0, "addMemo": True, "order": 100, "position": 0,
            "disable": False, "excludeRecursion": False, "preventRecursion": False, "delayUntilRecursion": False,
            "probability": 100, "useProbability": True, "depth": 4, "group": "", "groupOverride": False, "groupWeight": 100,
            "scanDepth": None, "caseSensitive": None, "matchWholeWords": None, "useGroupScoring": None, "automationId": "",
            "role": None, "sticky": 0, "cooldown": 0, "delay": 0, "displayIndex": uid}


def canon_lorebook():
    E = []
    lead_surnames = {l["name"].split()[-1] for l in C.LEADS}  # Solenne, Aldwyn, Aurel, Vell, Brann
    titles = {"Old", "Sister", "Mayor", "Captain", "Commander", "Professor", "Lady"}
    for n in C.NPCS:
        parts = n["name"].replace('"', "").split()
        keys = {n["name"].replace('"', "")}
        if '"' in n["name"]:
            keys.add(n["name"].split('"')[1])                      # nickname, e.g. Peri
        keys |= {p for p in parts if p not in titles and p not in lead_surnames and len(p) > 2}
        E.append((sorted(keys), f"{n['name']} ({n['age']}): {n['role']}. {n['look']} {n['personality']} {n['hook']}", "npc"))
    for se, dy, name, desc in C.CALENDAR["events"]:
        keys = [part.strip() for part in name.split(" & ")] + [f"{se} {dy}"]
        E.append((keys, f"{name} ({se} {dy}): {desc}", "calendar"))
    for school, how, who in C.MAGIC["schools"]:
        E.append(([school.split(" (")[0]], f"{school}: {how} Used by: {who}.", "magic"))
    E.append((["magic rules", "love potion", "curse", "spell"], " ".join(C.MAGIC["limits"]), "magic"))
    E.append((["crown", "crowns", "marks", "price", "cost", "money"], C.ECONOMY["currency"] + " Prices: " + "; ".join(f"{a} {b}" for a, b in C.ECONOMY["prices"]) + ".", "economy"))
    for L in C.LOCATIONS:
        E.append(([L["name"].replace("The ", "").split(",")[0]], f"{L['name']}: {L['desc']} {L['who']}", "place"))
    for name, about in C.INSTITUTIONS:
        E.append(([name.replace("The ", "")], f"{name}: {about}", "institution"))
    E.append((["calendar", "season", "weekday", "date"], C.CALENDAR["structure"], "calendar"))
    book = {"entries": {str(i): lore_entry(i, k, c, cm) for i, (k, c, cm) in enumerate(E)}}
    with open(os.path.join(HERE, "lorebooks", "heartlight_canon.json"), "w", encoding="utf-8") as f:
        json.dump(book, f, ensure_ascii=False, indent=2)
    return len(E)


PALETTE = [(120, 140, 170), (200, 170, 120), (150, 190, 160), (190, 140, 160), (140, 160, 200)]


def npc_cards():
    out = os.path.join(HERE, "cards_npc")
    os.makedirs(os.path.join(out, "json"), exist_ok=True)
    for i, n in enumerate(C.NPCS):
        age = n["age"] if isinstance(n["age"], int) else None
        card = {"spec": "chara_card_v2", "spec_version": "2.0", "data": {
            "name": n["name"].replace('"', ""),
            "description": f"{{{{char}}}} lives in the seaside town of Heartlight." + (f" Age: {age}." if age else f" Age: {n['age']}.") + f"\nRole: {n['role']}.\n\nAppearance: {n['look']}\n\n{n['personality']}\n\nStory hook: {n['hook']}",
            "personality": n["personality"],
            "scenario": f"{{{{user}}}} has recently moved to Heartlight and meets {{{{char}}}} for the first time.",
            "first_mes": n["greeting"],
            "mes_example": "",
            "creator_notes": f"Heartlight NPC. {n['role']}. All characters are adults.",
            "system_prompt": "You are {{char}}, a supporting character in the cozy fantasy town of Heartlight. Stay in character; write actions in *asterisks*. Keep replies short and warm. All characters are adults.",
            "post_history_instructions": "", "alternate_greetings": [], "tags": ["Heartlight", "NPC", "Fantasy", "Slice of life"],
            "creator": "Heartlight", "character_version": "0.1", "extensions": {"heartlight": {"npc_id": n["id"], "linked": n["linked"]}}}}
        base = os.path.join(out, fname(n["name"]))
        with open(os.path.join(out, "json", fname(n["name"]) + ".card.json"), "w", encoding="utf-8") as f:
            json.dump(card, f, ensure_ascii=False, indent=2)
        portrait = os.path.join(HERE, "art", "npcs", f"npc_{n['id']}_card.png")
        img = open(portrait, "rb").read() if os.path.exists(portrait) else placeholder_png(400, 600, PALETTE[i % len(PALETTE)])
        write_png(img, [("chara", with_legacy(card))], base + ".png")
    return len(C.NPCS)


def main():
    world_bible()
    for l in C.LEADS:
        w(os.path.join(B, "Characters", fname(l["name"]) + ".md"), lead_bible(l))
    for n in C.NPCS:
        w(os.path.join(B, "Characters", "NPCs", fname(n["name"]) + ".md"), npc_sheet(n))
    rulebook()
    guide_sillytavern(); guide_sims4(); guide_secondlife(); guide_other()
    data_exports()
    n_lore = canon_lorebook()
    n_cards = npc_cards()
    print(f"bible: world, rulebook, {len(C.LEADS)} lead bibles, {len(C.NPCS)} NPC sheets, 4 platform guides, data exports")
    print(f"lorebook heartlight_canon.json: {n_lore} entries; NPC cards: {n_cards}")


if __name__ == "__main__":
    main()
