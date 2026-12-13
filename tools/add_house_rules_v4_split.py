"""Add or refresh the hidden, always-on "House Rules" meter in an SC rulebook import JSON.
Usage: python tools/add_house_rules.py <rulebook.json> [...] [--char Name]
Keeps a backup before changing a file. Text comes from house_rules/house_rules.md (+ char/<Name>.md)."""
import json, os, shutil, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MASTER = os.path.join(ROOT, "house_rules", "house_rules.md")
LIMIT = 590   # SC: band instruction max 600 chars; text is split over fixed meters
MAX_METERS = 3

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
    return text

def chunks(text):
    import re
    out, cur = [], ""
    for sent in re.split(r"(?<=[.!?])\s+", text.replace("\n", " ").strip()):
        if len(sent) > LIMIT:
            sys.exit("One sentence is longer than %d chars: %s" % (LIMIT, sent[:60]))
        if cur and len(cur) + 1 + len(sent) > LIMIT:
            out.append(cur); cur = sent
        else:
            cur = (cur + " " + sent).strip()
    if cur: out.append(cur)
    if len(out) > MAX_METERS:
        sys.exit("House Rules need %d meters (max %d); shorten the text." % (len(out), MAX_METERS))
    return out

def meter(text, n):
    mid = "house_rules" if n == 1 else "house_rules_%d" % n
    label = "House Rules" if n == 1 else "House Rules %d" % n
    return {"id": mid, "label": label, "type": "bar", "color": "teal",
            "min": 0, "max": 100, "def": 100, "decay": 0, "tracks": "chat",  # SC review needs a driver: common-word keywords (+1, already at max) count as one
            "tellModel": True, "visible": False, "keywords": [{"delta": 1, "words": ["the", "you", "and"]}],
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
    ms = [meter(t, i + 1) for i, t in enumerate(chunks(rules_text(char)))]
    meters = [x for x in rb.get("meters", []) if not str(x.get("id", "")).startswith("house_rules")]
    rb["meters"] = ms + meters
    b = backup(path)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(f"{os.path.basename(path)}: House Rules set in {len(ms)} meter(s) {[len(m['bands'][0]['instr']) for m in ms]} chars, backup {os.path.basename(b)}")

if __name__ == "__main__":
    args, char = sys.argv[1:], None
    if "--char" in args:
        i = args.index("--char"); char = args[i + 1]; del args[i:i + 2]
    if not args:
        sys.exit(__doc__)
    for p in args:
        apply(p, char)
