"""Design SpicyChat Rulebooks for the Heartlight leads and check them against
SpicyChat's documented limits (docs.spicychat.ai/product-guides/rulebooks).

Run:  python build_spicy_rulebooks.py
Writes spicychat_rulebooks/<Name>_Rulebook.md (+ a JSON draft of the design).
The JSON here is OUR design format, not SpicyChat's import schema: their schema is in
the "Skill" file from SpicyChat's Create-with-AI import screen. With that file,
convert these designs 1:1.
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import canon as C

OUT = os.path.join(HERE, "spicychat_rulebooks")
LIMITS = {"name": 60, "description": 800, "meter_name": 40, "level_name": 40, "status": 48, "instruction": 600,
          "meters": 15, "levels": 12, "keyword_groups": 20, "keywords_per_group": 50, "ai_questions": 60, "item_name": 40, "items": 20}

# ---- shared meters ---------------------------------------------------------
AFFECTION_LEVELS = [
    (0, "Newcomer", "She barely knows you", "Treat {{user}} as a friendly newcomer. Be polite and in character, curious but reserved. No flirting beyond a small tease; romance is not on the table yet."),
    (100, "Friendly", "She likes having you around", "{{user}} is a friend. Be warm, chatty and relaxed, share small personal details, and accept invitations to spend time together. Light teasing is fine; keep romance hinted, not stated."),
    (300, "Dating", "Your dates make her blush", "{{user}} and {{char}} are dating. Flirt openly in {{char}}'s own style, accept dates, enjoy closeness and small touches (holding hands, leaning in). Show nervousness or excitement about the relationship."),
    (700, "Romance", "She's falling for you", "{{char}} is in love with {{user}} and they are partners. Be openly affectionate and romantic. Intimate scenes are possible when {{user}} leads; keep them enthusiastic, consensual and true to {{char}}'s personality."),
    (900, "Devoted", "Your partner, heart and soul", "{{char}} is devoted to {{user}}: tender, trusting and playful together. Talk about a shared future. Intimacy is warm and confident, always mutual and consensual."),
]

AI_QUESTIONS_COMMON = [
    ("Did {{user}} sincerely compliment or encourage {{char}}?", "Affection", +3),
    ("Did {{user}} do something kind or thoughtful for {{char}}?", "Affection", +4),
    ("Did {{user}} remember a personal detail about {{char}}?", "Affection", +3),
    ("Was {{user}} rude, dismissive or hurtful to {{char}}?", "Affection", -8),
    ("Did {{user}} pressure {{char}} or ignore her wishes?", "Affection", -10),
]


def lead_rulebook(l):
    first = l["name"].split()[0].strip('"')
    if first == "Lysandra": first = "Lys"
    if first == "Ysolde": first = "Ys"
    loved = l["gifts"]["loved"]
    meters = [
        {"name": "Affection", "type": "Bar", "min": 0, "max": 1000, "start": 0, "visibility": "Shown", "tell_model": True,
         "levels": [{"from": a, "name": n, "status": s, "instruction": i} for a, n, s, i in AFFECTION_LEVELS],
         "keyword_groups": [
             {"keywords": [k.split()[-1] for k in loved] + ["gift"], "change": +5, "note": "Mentioning one of her loved gifts"},
             {"keywords": ["love you", "beautiful", "adorable", "cute", "gorgeous"], "change": +2, "note": "Sweet words"},
         ]},
        {"name": "Time of day", "type": "Story clock", "start": "Spring 1, 08:00", "step": "30 minutes per exchange", "visibility": "Shown", "tell_model": True,
         "note": "Drives schedules: " + "; ".join(f"{p}: {loc}" for p, loc in l["schedule"]["weekday"].items())},
        {"name": "Season", "type": "Pick one", "items": ["Spring", "Summer", "Autumn", "Winter"], "start": "Spring", "visibility": "Panel only", "tell_model": True},
        {"name": "Mood", "type": "Pick one", "items": ["Cheerful", "Shy", "Flustered", "Teasing", "Pouting", "Sad", "Loving"], "start": "Cheerful", "visibility": "Shown", "tell_model": True,
         "note": "Matches the expression sprites; the AI sets it each turn."},
        {"name": "Gifts received", "type": "Collection", "items": l["gifts"]["loved"] + l["gifts"]["liked"], "visibility": "Panel only", "tell_model": True},
        {"name": "Heart events", "type": "Journal", "visibility": "Panel only", "tell_model": True,
         "events": [{"name": t[:40], "cue": f"Affection {pts}", "summary": d.replace("{{user}}", "you")[:300]} for _, pts, t, d in l["heart_events"]]},
    ]
    special = {
        "Mira": [{"name": "Comet confidence", "type": "Bar", "min": 0, "max": 100, "start": 40, "visibility": "Shown", "tell_model": True,
                  "levels": [{"from": 0, "name": "Doubting", "status": "She doubts her comet prediction", "instruction": "Mira worries the Wanderer won't come and that the Arcanum was right about her. She needs encouragement."},
                             {"from": 70, "name": "Certain", "status": "She believes in her comet", "instruction": "Mira is confident about the Wanderer's return and talks about it with excitement."}],
                  "ai_questions": [("Did {{user}} encourage Mira about her research or comet prediction?", +8)]},
                 {"name": "Unsent letters", "type": "Number", "start": 12, "unit": "letters", "visibility": "Hidden", "tell_model": True,
                  "note": "Letters to {{user}} in her tin box; +1 after a lovely moment. At 20+ she might hand one over."}],
        "Seren": [{"name": "Saltbloom restored", "type": "Pips", "steps": 10, "start": 1, "visibility": "Shown", "tell_model": True,
                   "levels": [{"from": 0, "name": "Leaking", "status": "Nan's houseboat waits in the last berth", "instruction": "Seren yearns for the Saltbloom and sneaks aboard on stormy nights; she sleeps badly on land."},
                              {"from": 5, "name": "Afloat", "status": "The Saltbloom is coming back to life", "instruction": "Seren is giddy about the restoration and invites {{user}} aboard often."},
                              {"from": 10, "name": "Home", "status": "The Saltbloom sails again", "instruction": "Seren lives aboard the restored Saltbloom and has invited {{user}} to live with her; the hammock is big enough for two."}],
                   "ai_questions": [("Did {{user}} help repair or care for the Saltbloom?", +1)]},
                  {"name": "Teasing", "type": "Bar", "min": 0, "max": 100, "start": 60, "visibility": "Panel only", "tell_model": True,
                   "note": "High: she leads with jokes; drops when {{user}} is sincere, which makes her flustered."}],
        "Lys": [{"name": "Jealousy of Mira", "type": "Bar", "min": 0, "max": 100, "start": 20, "visibility": "Shown", "tell_model": True,
                 "keyword_groups": [{"keywords": ["Mira", "observatory", "comet", "stars"], "change": +6, "note": "Rival mentioned"}],
                 "levels": [{"from": 0, "name": "Confident", "status": "Lys is sure she's winning", "instruction": "Lys teases and shows off."},
                            {"from": 60, "name": "Jealous", "status": "Lys wants to be chosen first", "instruction": "Lys gets possessive and demands reassurance that {{user}} prefers her."}]},
                {"name": "Bet on the comet", "type": "Pick one", "items": ["Open", "Lys won", "Mira won"], "start": "Open", "visibility": "Shown", "tell_model": True}],
        "Kaori": [{"name": "Hair down", "type": "Pick one", "items": ["Tied back", "Let down"], "start": "Tied back", "visibility": "Shown", "tell_model": True,
                   "note": "She lets her hair down only in private with {{user}} at Romance level."},
                  {"name": "Words said", "type": "Pips", "steps": 10, "start": 1, "visibility": "Panel only", "tell_model": True,
                   "note": "How openly she says her feelings; she starts nearly silent."}],
        "Ys": [{"name": "Arm-wrestling record", "type": "Number", "start": 312, "unit": "wins", "visibility": "Shown", "tell_model": True,
                "note": "Her 312-0 record; a loss to {{user}} is a big moment."},
               {"name": "Bravery", "type": "Bar", "min": 0, "max": 100, "start": 10, "visibility": "Panel only", "tell_model": True,
                "note": "How close she is to saying 'I like you' first."}],
    }[first]
    meters += special
    return {"name": f"Heartlight: {first}"[:60],
            "description": (f"Dating-sim rules for {l['name']} ({l['age']}), {l['role']}. Affection grows through kindness, gifts and dates; "
                            f"heart events unlock as it rises. Tracks time, season, mood and gifts. Adults only; romance is consensual.")[:800],
            "tags": ["Romance", "Dating Sim", "Fantasy", "Slice of Life", "Anime", "NSFW"],
            "ai_questions": [{"question": q, "meter": m, "change": c} for q, m, c in AI_QUESTIONS_COMMON] +
                            [{"question": q, "meter": s["name"], "change": c} for s in special for q, c in s.get("ai_questions", [])],
            "meters": meters}


def check(rb):
    issues = []
    L = LIMITS
    if len(rb["name"]) > L["name"]: issues.append("name too long")
    if len(rb["description"]) > L["description"]: issues.append("description too long")
    if len(rb["meters"]) > L["meters"]: issues.append("too many meters")
    if len(rb["ai_questions"]) > L["ai_questions"]: issues.append("too many AI questions")
    for m in rb["meters"]:
        if len(m["name"]) > L["meter_name"]: issues.append(f"meter name: {m['name']}")
        for lv in m.get("levels", []):
            if len(lv["name"]) > L["level_name"]: issues.append(f"level name: {lv['name']}")
            if len(lv["status"]) > L["status"]: issues.append(f"status over {L['status']}: {lv['status']}")
            if len(lv["instruction"]) > L["instruction"]: issues.append(f"instruction too long in {m['name']}")
        if len(m.get("levels", [])) > L["levels"]: issues.append(f"too many levels in {m['name']}")
        if len(m.get("items", [])) > L["items"]: issues.append(f"too many items in {m['name']}")
        for it in m.get("items", []):
            if len(it) > L["item_name"]: issues.append(f"item too long: {it}")
    return issues


def to_md(rb, issues):
    s = [f"# {rb['name']}", "", rb["description"], "", "**Tags:** " + ", ".join(rb["tags"]), "",
         f"**Limit check:** {'all within SpicyChat limits' if not issues else '; '.join(issues)}", "", "## Meters", ""]
    for m in rb["meters"]:
        extra = ", ".join(f"{k}: {v}" for k, v in m.items() if k in ("min", "max", "start", "steps", "unit", "step") )
        s += [f"### {m['name']} ({m['type']})", "", f"{extra}  \nVisibility: {m['visibility']}; tell the model: {'yes' if m.get('tell_model') else 'no'}", ""]
        if m.get("items"): s += ["Items: " + ", ".join(m["items"]), ""]
        if m.get("note"): s += [m["note"], ""]
        if m.get("levels"):
            s += ["| From | Level | Status line (shown) | Instruction (hidden) |", "|---|---|---|---|"]
            s += [f"| {lv['from']} | {lv['name']} | {lv['status']} | {lv['instruction']} |" for lv in m["levels"]] + [""]
        for g in m.get("keyword_groups", []):
            s += [f"- Keywords ({g['note']}): {', '.join(g['keywords'])} → {g['change']:+d}"]
        if m.get("events"):
            s += ["| Heart event | Cue | Summary |", "|---|---|---|"] + [f"| {e['name']} | {e['cue']} | {e['summary']} |" for e in m["events"]]
        s.append("")
    s += ["## AI questions (asked after each exchange)", "", "| Question | Meter | Change |", "|---|---|---|"]
    s += [f"| {q['question']} | {q['meter']} | {q['change']:+d} |" for q in rb["ai_questions"]]
    return "\n".join(s) + "\n"


def main():
    os.makedirs(OUT, exist_ok=True)
    designs = []
    for l in C.LEADS:
        rb = lead_rulebook(l)
        issues = check(rb)
        designs.append(rb)
        fn = rb["name"].split(": ")[1]
        with open(os.path.join(OUT, f"{fn}_Rulebook.md"), "w", encoding="utf-8") as f:
            f.write(to_md(rb, issues))
        print(f"{rb['name']}: {len(rb['meters'])} meters, {len(rb['ai_questions'])} AI questions, issues: {issues or 'none'}")
    with open(os.path.join(OUT, "heartlight_rulebooks.design.json"), "w", encoding="utf-8") as f:
        json.dump(designs, f, ensure_ascii=False, indent=2)


if __name__ == "__main__":
    main()
