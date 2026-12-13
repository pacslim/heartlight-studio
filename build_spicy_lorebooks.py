"""Build one SpicyChat lorebook per Heartlight lead.

SpicyChat allows ONE lorebook per character, so each one merges: the world book,
her personal lorebook, the NPCs connected to her, and the places and events.
Limits applied (docs.spicychat.ai/product-guides/lorebook): name <= 25 chars,
description <= 100, entry content <= 2000 chars, keywords matched in the last
4 messages, '*' wildcards allowed, multi-word keywords match as exact phrases.

Run:  python build_spicy_lorebooks.py
Writes spicychat_lorebooks/<Name>_lorebook.md (copy-paste) and .json (generic
name/keywords/content list; adapt to SpicyChat's import format once known).
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import canon as C

OUT = os.path.join(HERE, "spicychat_lorebooks")
LB = os.path.join(HERE, "lorebooks")


def load(name):
    with open(os.path.join(LB, name), encoding="utf-8") as f:
        return [(e["key"], e["content"], e.get("comment", "")) for e in json.load(f)["entries"].values()]


def entry_name(keys, comment):
    best = max(keys, key=len) if keys else comment
    return (best[:1].upper() + best[1:])[:40]


def short_name(lead):
    return lead["name"].split('"')[1] if '"' in lead["name"] else lead["name"].split()[0]


def build_for(lead, world, canon_entries):
    first = short_name(lead)
    personal = load(f"{lead['card']}.lorebook.json")
    picked, seen = [], set()

    def add(keys, content, comment, source):
        k = tuple(k.lower() for k in keys)
        if k in seen:
            return
        seen.add(k)
        picked.append({"name": entry_name(keys, comment), "keywords": keys, "content": content[:2000], "source": source})

    for keys, content, comment in personal:
        add(keys, content, comment, "personal")
    for keys, content, comment in canon_entries:
        add(keys, content, comment, "canon")  # only entries whose keywords appear in chat get loaded
    for keys, content, comment in world:
        add(keys, content, comment, "world")
    return {"name": f"Heartlight: {first}"[:25],
            "description": f"World, places, NPCs and {first}'s secrets for Heartlight."[:100],
            "entries": picked}


def to_md(book):
    s = [f"# {book['name']}", "", book["description"], "",
         f"{len(book['entries'])} entries. Paste each into SpicyChat's lorebook editor (Name, Keywords, Content). "
         "Keywords are checked in the last 4 messages; free accounts have room for roughly 740 tokens of lore at a time, so only the matching entries load.", ""]
    for e in book["entries"]:
        s += [f"## {e['name']}", "", "**Keywords:** " + ", ".join(e["keywords"]), "", e["content"], ""]
    return "\n".join(s)


def main():
    os.makedirs(OUT, exist_ok=True)
    world = load("heartlight_world.json")
    canon_entries = load("heartlight_canon.json")
    for l in C.LEADS:
        book = build_for(l, world, canon_entries)
        too_long = [e["name"] for e in book["entries"] if len(e["content"]) > 2000]
        fn = book["name"].split(": ")[1]
        with open(os.path.join(OUT, f"{fn}_lorebook.md"), "w", encoding="utf-8") as f:
            f.write(to_md(book))
        with open(os.path.join(OUT, f"{fn}_lorebook.json"), "w", encoding="utf-8") as f:
            json.dump(book, f, ensure_ascii=False, indent=2)
        print(f"{book['name']}: {len(book['entries'])} entries, longest {max(len(e['content']) for e in book['entries'])} chars, over limit: {too_long or 'none'}")


if __name__ == "__main__":
    main()
