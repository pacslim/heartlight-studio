"""Build the Mistress Nyx Founder Pack (player pack). Stdlib only.
Run: python packs/nyx_founder/build_nyx_pack.py
Keeps one version back: an existing dist/ is moved to dist_prev/.
"""
import base64, hashlib, json, os, shutil, struct, zipfile, zlib

HERE = os.path.dirname(os.path.abspath(__file__))
SRC, DIST = os.path.join(HERE, "src"), os.path.join(HERE, "dist")
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))

card_src = json.load(open(os.path.join(SRC, "nyx_card_source.json"), encoding="utf-8"))
card = {"spec": "chara_card_v2", "spec_version": "2.0", "data": {
    "name": "Nyx",
    "description": card_src["personality"],
    "personality": "",
    "scenario": card_src["scenario"],
    "first_mes": card_src["greeting"],
    "mes_example": card_src["example"],
    "creator_notes": card_src["creator_notes"],
    "system_prompt": "", "post_history_instructions": "",
    "alternate_greetings": [], "tags": card_src["tags"],
    "creator": "milscap", "character_version": "1.0-founder",
    "extensions": {}}}
lore = json.load(open(os.path.join(ROOT, "remix_bots", "lorebooks", "Nyx_Cellar_lore_ST.json"), encoding="utf-8-sig"))


def png_with_card(png, data):
    """Insert tEXt 'chara' (V2) and 'ccv3' chunks before IEND."""
    assert png[:8] == b"\x89PNG\r\n\x1a\n"
    b64 = base64.b64encode(json.dumps(data, ensure_ascii=False).encode()).decode()
    v3 = dict(data, spec="chara_card_v3", spec_version="3.0")
    b64v3 = base64.b64encode(json.dumps(v3, ensure_ascii=False).encode()).decode()

    def chunk(kind, body):
        return struct.pack(">I", len(body)) + kind + body + struct.pack(">I", zlib.crc32(kind + body) & 0xFFFFFFFF)
    end = png.rfind(b"IEND") - 4
    return png[:end] + chunk(b"tEXt", b"chara\x00" + b64.encode()) + chunk(b"tEXt", b"ccv3\x00" + b64v3.encode()) + png[end:]


if os.path.isdir(DIST):
    shutil.rmtree(DIST + "_prev", ignore_errors=True)
    shutil.move(DIST, DIST + "_prev")
os.makedirs(DIST)
files = {
    "Nyx_card_V2.png": png_with_card(open(os.path.join(SRC, "nyx_avatar.png"), "rb").read(), card),
    "Nyx_card_V2.json": json.dumps(card, ensure_ascii=False, indent=1).encode(),
    "Nyx_Velvet_Cellar_lorebook_ST.json": json.dumps(lore, ensure_ascii=False, indent=1).encode(),
    "Nyx_rulebook_SpicyChat.json": open(os.path.join(ROOT, "remix_bots", "rulebooks", "MistressNyx_rulebook_import.json"), "rb").read(),
    "Nyx_portrait.png": open(os.path.join(SRC, "nyx_avatar.png"), "rb").read(),
    "Nyx_square.png": open(os.path.join(SRC, "nyx_sc.png"), "rb").read(),
    "README.md": open(os.path.join(SRC, "README.md"), "rb").read(),
    "LICENSE.txt": open(os.path.join(SRC, "LICENSE.txt"), "rb").read(),
}
manifest = []
for name, data in files.items():
    open(os.path.join(DIST, name), "wb").write(data)
    manifest.append({"file": name, "bytes": len(data), "sha256": hashlib.sha256(data).hexdigest()})
json.dump(manifest, open(os.path.join(DIST, "MANIFEST.json"), "w"), indent=1)
zpath = os.path.join(DIST, "Nyx_Founder_Pack_v1.zip")
with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as z:
    for name in list(files) + ["MANIFEST.json"]:
        z.write(os.path.join(DIST, name), "Nyx_Founder_Pack/" + name)
with zipfile.ZipFile(zpath) as z:
    assert z.testzip() is None
    print(len(z.namelist()), "files in zip,", os.path.getsize(zpath), "bytes")
