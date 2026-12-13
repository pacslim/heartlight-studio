"""Add or refresh the hidden, always-on "House Rules" meter in an SC rulebook import JSON (v5, 2026-12-12).
Usage: python tools/add_house_rules.py <rulebook.json> [...] [--char Name]
Keeps a backup before changing a file. Text comes from house_rules/house_rules.md (+ char/<Name>.md).

v5 writes the owner's improved one-meter design (from the SC "Default Hybrid Template"):
id "house-rules", hidden, start 100, decay 0, an AI rule with change 0 as its driver,
bands "Broken" (0-99) and "Kept" (100). Old meters house_rules, house_rules_2, house_rules_3 are replaced.
Do not run it on rulebooks that already passed review (owner rule). Previous version: add_house_rules_v4_split.py.
"""
import json, os, shutil, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MASTER = os.path.join(ROOT, "house_rules", "house_rules.md")
LIMIT = 590   # SC: band instruction max 600 chars


def section(text, name):
    part = text.split("## " + name, 1)
    return part[1].split("\n## ", 1)[0].strip() if len(part) > 1 else ""


def texts(char):
    master = open(MASTER, encoding="utf-8-sig").read()
    kept, broken, when = section(master, "KEPT"), section(master, "BROKEN"), section(master, "AI_WHEN")
    extra = section(master, "CHAR")
    if char:
        p = os.path.join(ROOT, "house_rules", "char", char + ".md")
        if os.path.exists(p):
            extra = open(p, encoding="utf-8").read().strip()
    if extra:
        kept = (kept + " " + extra.replace("\n", " ")).strip()
    for name, t in (("KEPT", kept), ("BROKEN", broken), ("AI_WHEN", when)):
        if not t:
            sys.exit(f"house_rules.md: section {name} is empty")
        if len(t) > LIMIT:
            sys.exit(f"{name} text is {len(t)} chars (max {LIMIT}); shorten it")
    return kept, broken, when


def meter(kept, broken, when):
    return {"id": "house-rules", "type": "bar", "label": "House Rules", "color": "gray", "tracks": "chat",
            "visible": False, "min": 0, "max": 100, "def": 100, "decay": 0, "keywords": [],
            "ai": {"on": True, "rules": [{"id": "consent-kept", "d": 0, "when": when}], "lo": -100, "hi": 99},
            "bands": [{"label": "Broken", "to": 99, "instr": broken, "caption": "Consent first",
                       "revealed": True, "override": False},
                      {"label": "Kept", "to": 100, "instr": kept, "caption": "House Rules kept",
                       "revealed": True, "override": False}]}


def backup(path):
    base = path[:-5]
    b = base + "_before_houserules_v5.json"
    if os.path.exists(b):
        b = base + "_prev.json"
    shutil.copy2(path, b)
    return b


def apply(path, char):
    data = json.load(open(path, encoding="utf-8-sig"))
    rb = data["rulebook"]
    old = [x for x in rb.get("meters", []) if str(x.get("id", "")).replace("-", "_").startswith("house_rules")]
    keep = [x for x in rb.get("meters", []) if x not in old]
    rb["meters"] = [meter(*texts(char))] + keep
    b = backup(path)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(f"{os.path.basename(path)}: House Rules v5 set (replaced {len(old)} old meter(s)), "
          f"{len(rb['meters'])} meters now, backup {os.path.basename(b)}")


if __name__ == "__main__":
    args, char = sys.argv[1:], None
    if "--char" in args:
        i = args.index("--char"); char = args[i + 1]; del args[i:i + 2]
    if not args:
        sys.exit(__doc__)
    for p in args:
        apply(p, char)
