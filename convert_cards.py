"""Convert character cards between SillyTavern and SpicyChat-style sites.

Reads:  PNG cards (V2 'chara' or V3 'ccv3' chunk) and JSON cards in any common
        format: Character Card V3, V2, TavernAI V1, or Pygmalion-style
        (char_name / char_persona / world_scenario / char_greeting / example_dialogue).

Usage:
  python convert_cards.py to-st <files...> --out DIR [--image IMG]
      SillyTavern set: PNG with both V2 ('chara') and V3 ('ccv3') data + a V2 JSON.
  python convert_cards.py to-sc <files...> --out DIR [--image IMG]
      SpicyChat set: PNG with V2 data plus the older field names, a flat JSON,
      and a copy-paste .md of every field for sites without card import.

--image is only needed for JSON input without a picture; otherwise the card's
own image is reused. No extra packages needed.
"""
import argparse, base64, json, os, struct, sys, zlib

PNG_SIG = b"\x89PNG\r\n\x1a\n"
V2_FIELDS = ["name", "description", "personality", "scenario", "first_mes", "mes_example",
             "creator_notes", "system_prompt", "post_history_instructions", "alternate_greetings",
             "tags", "creator", "character_version", "extensions"]


# ---------- PNG helpers ----------
def chunks(png):
    i = len(PNG_SIG)
    while i < len(png):
        n = struct.unpack(">I", png[i:i + 4])[0]
        yield png[i + 4:i + 8], png[i:i + 12 + n], png[i + 8:i + 8 + n]
        i += 12 + n


def text_chunk(keyword, text):
    body = keyword.encode("latin-1") + b"\x00" + text.encode("latin-1")
    return struct.pack(">I", len(body)) + b"tEXt" + body + struct.pack(">I", zlib.crc32(b"tEXt" + body) & 0xFFFFFFFF)


def read_png_card(png):
    found = {}
    for ctype, _, body in chunks(png):
        if ctype == b"tEXt":
            key, _, val = body.partition(b"\x00")
            if key in (b"chara", b"ccv3"):
                found[key.decode()] = json.loads(base64.b64decode(val).decode("utf-8"))
    if not found:
        raise ValueError("no character data found in this PNG")
    return found.get("ccv3") or found["chara"]


def write_png(png, payloads, out):
    parts = [PNG_SIG]
    for ctype, raw, body in chunks(png):
        if ctype == b"tEXt" and body.split(b"\x00", 1)[0] in (b"chara", b"ccv3"):
            continue
        if ctype == b"IEND":
            for key, obj in payloads:
                parts.append(text_chunk(key, base64.b64encode(json.dumps(obj, ensure_ascii=False).encode("utf-8")).decode("ascii")))
        parts.append(raw)
    with open(out, "wb") as f:
        f.write(b"".join(parts))


def placeholder_png(w=400, h=600, rgb=(169, 147, 214)):
    def ch(t, b): return struct.pack(">I", len(b)) + t + b + struct.pack(">I", zlib.crc32(t + b) & 0xFFFFFFFF)
    raw = b"".join(b"\x00" + bytes(rgb) * w for _ in range(h))
    return PNG_SIG + ch(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0)) + ch(b"IDAT", zlib.compress(raw)) + ch(b"IEND", b"")


def to_png_bytes(path):
    with open(path, "rb") as f:
        data = f.read()
    if data.startswith(PNG_SIG):
        return data
    # Other formats (webp/jpg): convert with Windows' built-in codecs via make_card
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from make_card import to_png
    return to_png(path)


# ---------- normalisation ----------
def normalize(obj):
    """Any known card format -> Character Card V2 dict."""
    spec = obj.get("spec", "")
    if spec in ("chara_card_v2", "chara_card_v3") and isinstance(obj.get("data"), dict):
        src = obj["data"]
        data = {k: src.get(k) for k in V2_FIELDS}
        if src.get("character_book"):
            data["character_book"] = src["character_book"]
        if spec == "chara_card_v3":  # keep V3-only fields so a later V3 export loses nothing
            extra = {k: v for k, v in src.items() if k not in V2_FIELDS + ["character_book"]}
            if extra:
                data["extensions"] = dict(data.get("extensions") or {}, v3_extra=extra)
    else:  # V1 TavernAI or Pygmalion-style flat card
        g = lambda *keys: next((obj[k] for k in keys if obj.get(k)), "")
        data = {
            "name": g("name", "char_name"),
            "description": g("description", "char_persona"),
            "personality": g("personality"),
            "scenario": g("scenario", "world_scenario"),
            "first_mes": g("first_mes", "char_greeting"),
            "mes_example": g("mes_example", "example_dialogue"),
            "creator_notes": g("creator_notes", "creatorcomment"),
            "tags": obj.get("tags") or [],
        }
    defaults = {"name": "", "description": "", "personality": "", "scenario": "", "first_mes": "", "mes_example": "",
                "creator_notes": "", "system_prompt": "", "post_history_instructions": "", "alternate_greetings": [],
                "tags": [], "creator": "", "character_version": "", "extensions": {}}
    for k, v in defaults.items():
        if data.get(k) is None:
            data[k] = v
    return {"spec": "chara_card_v2", "spec_version": "2.0", "data": data}


def v2_to_v3(card):
    d = dict(card["data"])
    ext = dict(d.get("extensions") or {})
    extra = ext.pop("v3_extra", {})
    d["extensions"] = ext
    d.update({"group_only_greetings": [], "nickname": "",
              "assets": [{"type": "icon", "uri": "ccdefault:", "name": "main", "ext": "png"}]})
    d.update(extra)
    return {"spec": "chara_card_v3", "spec_version": "3.0", "data": d}


def with_legacy(card):
    d = card["data"]
    legacy = {"name": d["name"], "description": d["description"], "personality": d["personality"],
              "scenario": d["scenario"], "first_mes": d["first_mes"], "mes_example": d["mes_example"],
              "char_name": d["name"], "char_persona": d["description"], "world_scenario": d["scenario"],
              "char_greeting": d["first_mes"], "example_dialogue": d["mes_example"]}
    return {**legacy, **card}


def copy_paste_md(card):
    d = card["data"]
    persona = d["description"] + (("\n\nPersonality: " + d["personality"]) if d["personality"] else "")
    lines = [f"# {d['name']}", "", "Paste into the matching fields on SpicyChat or a similar site.", "",
             "## Name", "", d["name"], "",
             "## Tagline / title", "", (d.get("creator_notes") or "").split(" 18+")[0], "",
             "## Personality / definition", "", persona, "",
             "## Scenario", "", d["scenario"], "",
             "## Greeting / first message", "", d["first_mes"], ""]
    for i, g in enumerate(d.get("alternate_greetings") or [], 1):
        lines += [f"## Alternate greeting {i}", "", g, ""]
    lines += ["## Example dialogue", "", "```", d["mes_example"], "```", "",
              "## Tags", "", ", ".join(d.get("tags") or []), ""]
    book = (d.get("character_book") or {}).get("entries") or []
    if book:
        lines += ["## Lore / memory entries", ""]
        lines += [f"- *{', '.join(e.get('keys', []))}*: {e.get('content', '')}" for e in book]
        lines.append("")
    if d.get("system_prompt"):
        lines += ["## System prompt (if the site has one)", "", d["system_prompt"], ""]
    return "\n".join(lines)


# ---------- main ----------
def load(path):
    if path.lower().endswith(".json"):
        with open(path, encoding="utf-8") as f:
            return json.load(f), None
    png = to_png_bytes(path)
    return read_png_card(png), png


def safe(name):
    return "".join(c for c in name if c not in '<>:"/\\|?*').strip() or "card"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("mode", choices=["to-st", "to-sc"])
    ap.add_argument("files", nargs="+")
    ap.add_argument("--out", required=True)
    ap.add_argument("--image")
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    for path in a.files:
        raw, png = load(path)
        card = normalize(raw)
        if png is None:
            png = to_png_bytes(a.image) if a.image else placeholder_png()
        base = os.path.join(a.out, safe(os.path.splitext(os.path.basename(path))[0]))
        if a.mode == "to-st":
            write_png(png, [("chara", card), ("ccv3", v2_to_v3(card))], base + ".png")
            with open(base + ".json", "w", encoding="utf-8") as f:
                json.dump(card, f, ensure_ascii=False, indent=2)
        else:
            sc = with_legacy(card)
            write_png(png, [("chara", sc)], base + ".png")
            with open(base + ".json", "w", encoding="utf-8") as f:
                json.dump(sc, f, ensure_ascii=False, indent=2)
            with open(base + ".md", "w", encoding="utf-8") as f:
                f.write(copy_paste_md(card))
        print(f"{a.mode}: {os.path.basename(path)} -> {os.path.basename(base)}.png  ({card['data']['name']})")


if __name__ == "__main__":
    main()
