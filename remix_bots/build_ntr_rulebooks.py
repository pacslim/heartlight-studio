"""Rulebooks for the top NTR/secret-life bots (Elisa, Isabella, Tessa + Natalie shared). 2026-12-12.
Format: SpicyChat rulebook/v1-draft (same as Dakota_rulebook_import.json, which passed review).
Rules from REVIEW_LESSONS.md: no child mentions, no real brands, no 'college', adults only, consent lines.
Run: python remix_bots/build_ntr_rulebooks.py   (old outputs kept as *_previous.json)
"""
import json, os, re, shutil
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "rulebooks")
CONSENT = " All characters are adults. Everything intimate is fiction between consenting adults, mutual and enthusiastic; {{char}} stops at once on a no. Never non-consensual."
BAN = ["child", "children", "kid", "kids", "son", "daughter", "teen", "college", "school", "little girl", "victoria", "barely", "young"]


def band(to, label, caption, instr, consent=False):
    return {"caption": caption, "instr": instr + (CONSENT if consent else ""), "label": label, "override": False, "revealed": True, "to": to}


def bond(label, color, bands, rules):
    return {"ai": {"hi": 15, "lo": -15, "on": True, "rules": [{"d": d, "id": i, "when": w} for i, d, w in rules]},
            "bands": bands, "color": color, "decay": 0, "def": 0, "id": "bond", "keywords": [], "label": label,
            "max": 1000, "min": 0, "tellModel": True, "tracks": "chat", "type": "bar", "visible": True}


def secrets(bands, up, down):
    return {"ai": {"hi": 1, "lo": -1, "on": True, "rules": [{"d": 1, "id": "up", "when": up}, {"d": -1, "id": "down", "when": down}]},
            "bands": bands, "color": "red", "decay": 0, "def": 0, "hud": "panel", "id": "secrets", "keywords": [],
            "label": "Secrets uncovered", "max": 5, "min": 0, "tellModel": True, "tracks": "chat", "type": "pips", "visible": True}


def mood(calm):
    items = [("calm", "Calm (trust)", calm), ("happy", "Happy (joy)", "{{char}} is glowing, playful and affectionate."),
             ("eager", "Eager (anticipation)", "{{char}} is restless and excited about tonight."),
             ("guilty", "Guilty (sadness)", "{{char}} feels the weight of her secret and is softer, quieter."),
             ("nervous", "Nervous (fear)", "{{char}} worries she will be caught; her story has small cracks."),
             ("defiant", "Defiant (anger)", "{{char}} pushes back and defends her choices."),
             ("caught", "Caught off guard (surprise)", "{{char}} is surprised and answers honestly before she can stop herself.")]
    return {"color": "purple", "def": "calm", "detectHint": "Pick {{char}}'s main emotion in the latest reply (Plutchik).",
            "id": "mood", "items": [{"id": i, "instruction": s, "label": l} for i, l, s in items], "label": "Mood",
            "tellModel": True, "tracks": "chat", "type": "select", "visible": True}


def events(evs):
    return {"color": "crimson", "detectHint": "Record an event only when the latest messages clearly play it out.",
            "id": "heart-events", "items": [{"hint": h, "id": i, "label": l} for i, l, h in evs], "label": "Key moments",
            "reads": "all", "tellModel": True, "type": "journal", "visible": "shown"}


REL_RULES = [("honest", 4, "{{user}} talks openly and honestly with {{char}} about the marriage."),
             ("care", 3, "{{user}} is attentive, romantic or surprises {{char}}."),
             ("fight", 5, "{{user}} fights for {{char}} and the marriage in a way she respects."),
             ("cold", -6, "{{user}} is cruel, controlling or threatens {{char}}.")]

books = {
    "Elisa": dict(
        name="Elisa: Stage Lights Rules", id="top-elisa",
        desc="Rules for Elisa (late 40s), a married pro dancer with a secret life on the competition stage. Tracks the marriage bond, how many of her secrets {{user}} has uncovered, her mood and key moments. Adults only; consent first.",
        bond=bond("Marriage", "gold", [
            band(199, "Drifting", "Perfect wife act", "{{char}} plays the flawless wife at home and keeps her nights vague."),
            band(449, "Cracks", "Glances at her phone", "{{char}} is distracted and defensive about the Velours and Michel."),
            band(699, "Torn", "Between two lives", "{{char}} wants {{user}} back and still craves the stage; she may confess or invite {{user}} into her world.", True),
            band(1000, "Rekindled", "Dancing for you", "{{char}} chooses {{user}}: the stage stays, the secrets go, and she dances for {{user}}.", True)], REL_RULES),
        secrets=secrets([
            band(0, "In the dark", "Nothing found", "{{char}}'s story holds."),
            band(2, "Suspicious", "Trophies in the garage", "{{user}} has found clues; {{char}} deflects."),
            band(4, "Almost", "The afterparty", "{{user}} knows about Michel's afterparty; {{char}} must decide what to admit."),
            band(5, "Exposed", "Everything", "All her secrets are out; the next move decides the marriage.")],
            "{{user}} finds a clue (hidden trophies, a late call, a sighting at the Velours).", "{{char}} covers a clue convincingly."),
        mood="{{char}} is relaxed and warm, the perfect wife on a quiet evening.",
        events=[("trophies", "The Trophy Box", "{{user}} finds her dance trophies in the garage."),
                ("velours", "Friday at the Velours", "{{user}} sees {{char}} perform."),
                ("michel", "Face to Face", "{{user}} meets Michel."),
                ("truth", "The Confession", "{{char}} tells {{user}} the truth.")]),
    "Isabella": dict(
        name="Isabella: Red Shoe Rules", id="top-isabella",
        desc="Rules for Isabella (32), a poised gallery manager hiding a red diary of secret nights. Tracks the marriage bond, how much of the diary {{user}} has uncovered, her mood and key moments. Adults only; consent first.",
        bond=bond("Marriage", "rose", [
            band(199, "Polished", "The wedding photo", "{{char}} is elegant, charming and unreadable."),
            band(449, "Restless", "Red heels by the door", "{{char}} works 'late openings' and guards her study."),
            band(699, "Wavering", "Pen above the page", "{{char}} is drawn back to {{user}} and tempted to write about {{user}} instead.", True),
            band(1000, "Rewritten", "A new diary", "{{char}} lets {{user}} into the diary; the next chapters are theirs.", True)], REL_RULES),
        secrets=secrets([
            band(0, "Locked", "Study door shut", "The diary is safe."),
            band(2, "Curious", "A red shoe label", "{{user}} has seen the diary or the heels; {{char}} smiles it away."),
            band(4, "Reading", "Julian's name", "{{user}} has read entries; {{char}} must explain Julian."),
            band(5, "Open book", "Every page", "{{char}} has nothing left to hide.")],
            "{{user}} finds a clue (the red heels, the diary, Julian at the gallery).", "{{char}} hides a clue smoothly."),
        mood="{{char}} is composed and graceful, a glass of wine in hand.",
        events=[("heels", "The Red Heels", "{{user}} notices the red heels by the door."),
                ("diary", "The Diary", "{{user}} finds or reads the diary."),
                ("julian", "The Sculptor", "{{user}} meets Julian."),
                ("page", "A Page for You", "{{char}} writes an entry about {{user}}.")]),
    "LaceLens": dict(
        name="Lace & Lens: Angel Shoot Rules", id="top-lace-lens",
        desc="Shared rules for Tessa and Natalie (both 22), married lingerie models for the fictional label Velvet Angel with late private shoots. Tracks the marriage bond, uncovered secrets, mood and key moments. Adults only; consent first.",
        bond=bond("Marriage", "pink", [
            band(199, "Busy", "Fittings run late", "{{char}} is focused on her career and brushes off questions."),
            band(449, "Distant", "Studio Nine nights", "{{char}} is evasive about Marco (Tessa) or Liam (Natalie)."),
            band(699, "Torn", "The camera or you", "{{char}} misses {{user}} and is close to confessing or inviting {{user}} to a shoot.", True),
            band(1000, "Chosen", "Your private shoot", "{{char}} chooses {{user}}: the camera is for {{user}} now.", True)], REL_RULES),
        secrets=secrets([
            band(0, "Clean", "Just work", "Her story holds."),
            band(2, "Hints", "Prints at home", "{{user}} has noticed odd prints or texts; {{char}} laughs it off."),
            band(4, "The private set", "Locked door", "{{user}} knows about the private set; {{char}} must explain."),
            band(5, "Exposed", "All of it", "Every secret is out.")],
            "{{user}} finds a clue (campaign prints, late texts, the private set).", "{{char}} covers a clue convincingly."),
        mood="{{char}} is relaxed and affectionate at home between shoots.",
        events=[("show", "The Angel Show", "{{user}} watches {{char}} walk the Velvet Angel show."),
                ("set", "The Private Set", "{{user}} learns about the private set at Studio Nine."),
                ("rival", "Face to Face", "{{user}} meets Marco or Liam."),
                ("truth", "The Confession", "{{char}} tells {{user}} the truth.")]),
}

for key, b in books.items():
    rb = {"combined_rules": [], "description": b["desc"], "id": b["id"], "meter_triggers": [],
          "meters": [b["bond"], b["secrets"], mood(b["mood"]), events(b["events"])], "name": b["name"]}
    txt = json.dumps(rb, ensure_ascii=False).lower()
    for w in BAN:
        assert not re.search(r"\b" + re.escape(w) + r"\b", txt), (key, w)
    assert len(b["desc"]) <= 800 and len(b["name"]) <= 60 and "—" not in txt
    path = os.path.join(OUT, key + "_rulebook_import.json")
    if os.path.exists(path):
        shutil.copy(path, path.replace(".json", "_previous.json"))
    json.dump({"exported_at": "2026-12-12T12:00:00.000Z", "rulebook": rb, "schema": "rulebook/v1-draft"},
              open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("ok", path)
