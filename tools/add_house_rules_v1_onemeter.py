"""Add or refresh the hidden, always-on "House Rules" meter in an SC rulebook import JSON.
Usage: python tools/add_house_rules.py <rulebook.json> [...] [--char Name]
Keeps a backup before changing a file. Text comes from house_rules/house_rules.md (+ char/<Name>.md)."""
import json, os, shutil, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MASTER = os.path.join(ROOT, "house_rules", "house_rules.md")
LIMIT = 1500  # conservative; check against the SC editor

def section(text, name):
    part = text.split("## " + name, 1)
    return part[1].split("\n## ", 1)[0].strip() if len(part) > 1 else ""

def rules_text(char):
    master = open(MASTER, encoding="utf-8-sig").read()
    text = section(master, "STATIC")
    extra = section(master, "CHAR")
    if char:
        p = os.path.join(ROOT, "house_rules", "char", char + ".md")
        if os.path.exists(p):
            extra = open(p, encoding="utf-8").read().strip()
    if extra:
        text += "\n" + extra
    if len(text) > LIMIT:
        sys.exit(f"House Rules text is {len(text)} chars (limit {LIMIT}); shorten it.")
    return text

def meter(text):
    return {"id": "house_rules", "label": "House Rules", "type": "bar", "color": "teal",
            "min": 0, "max": 100, "def": 100, "decay": 0, "tracks": "chat",
            "tellModel": True, "visible": False, "keywords": [],
            "ai": {"on": False, "lo": -10, "hi": 10, "rules": []},
            "bands": [{"label": "Always", "caption": "House rules", "to": 100,
                       "override": False, "revealed": False, "instr": text}]}

def backup(path):
    base = path[:-5]
    b = base + "_before_houserules.json"
    if os.path.exists(b):
        b = base + "_prev.json"
    shutil.copy2(path, b)
    return b

def apply(path, char):
    data = json.load(open(path, encoding="utf-8-sig"))
    rb = data["rulebook"]
    m = meter(rules_text(char))
    meters = [x for x in rb.get("meters", []) if x.get("id") != "house_rules"]
    rb["meters"] = [m] + meters
    b = backup(path)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(f"{os.path.basename(path)}: House Rules set ({len(m['bands'][0]['instr'])} chars), backup {os.path.basename(b)}")

if __name__ == "__main__":
    args, char = sys.argv[1:], None
    if "--char" in args:
        i = args.index("--char"); char = args[i + 1]; del args[i:i + 2]
    if not args:
        sys.exit(__doc__)
    for p in args:
        apply(p, char)
