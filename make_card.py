"""Build a SillyTavern / TavernAI character card PNG.

Usage:
    python make_card.py <portrait.png|.webp|.jpg> <card.json> <output.png>

Embeds the Character Card V2 JSON as a base64 'chara' tEXt chunk (the format
SillyTavern, KoboldCpp, Agnai, RisuAI etc. import). No extra packages needed:
non-PNG images are converted with Windows' built-in WIC codecs via PowerShell.
"""
import base64, json, os, struct, subprocess, sys, tempfile, zlib

PNG_SIG = b"\x89PNG\r\n\x1a\n"


def to_png(src: str) -> bytes:
    with open(src, "rb") as f:
        data = f.read()
    if data.startswith(PNG_SIG):
        return data
    out = os.path.join(tempfile.mkdtemp(), "converted.png")
    ps = (
        "Add-Type -AssemblyName PresentationCore;"
        f"$s=[IO.File]::OpenRead('{os.path.abspath(src)}');"
        "$d=[Windows.Media.Imaging.BitmapDecoder]::Create($s,'None','OnLoad');"
        "$e=New-Object Windows.Media.Imaging.PngBitmapEncoder;"
        "$e.Frames.Add($d.Frames[0]);"
        f"$o=[IO.File]::Create('{out}');$e.Save($o);$o.Close();$s.Close()"
    )
    subprocess.run(["powershell", "-NoProfile", "-Command", ps], check=True)
    with open(out, "rb") as f:
        return f.read()


def chunks(png: bytes):
    i = len(PNG_SIG)
    while i < len(png):
        length = struct.unpack(">I", png[i:i + 4])[0]
        ctype = png[i + 4:i + 8]
        yield ctype, png[i:i + 12 + length]
        i += 12 + length


def text_chunk(keyword: str, text: str) -> bytes:
    body = keyword.encode("latin-1") + b"\x00" + text.encode("latin-1")
    return struct.pack(">I", len(body)) + b"tEXt" + body + struct.pack(">I", zlib.crc32(b"tEXt" + body) & 0xFFFFFFFF)


def with_legacy_fields(card: dict) -> dict:
    """Copy the V2 fields to top level under their V1 and Pygmalion-style names too.
    Apps that only read older card formats (some chat sites) then still find them."""
    d = card.get("data", {})
    legacy = {
        "name": d.get("name", ""), "description": d.get("description", ""),
        "personality": d.get("personality", ""), "scenario": d.get("scenario", ""),
        "first_mes": d.get("first_mes", ""), "mes_example": d.get("mes_example", ""),
        "char_name": d.get("name", ""), "char_persona": d.get("description", ""),
        "world_scenario": d.get("scenario", ""), "char_greeting": d.get("first_mes", ""),
        "example_dialogue": d.get("mes_example", ""),
    }
    return {**legacy, **card}


def main():
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    img, card_path, out = sys.argv[1:]
    png = to_png(img)
    with open(card_path, encoding="utf-8") as f:
        card = json.load(f)
    card = with_legacy_fields(card)
    payload = base64.b64encode(json.dumps(card, ensure_ascii=False).encode("utf-8")).decode("ascii")
    parts = [PNG_SIG]
    for ctype, raw in chunks(png):
        if ctype == b"tEXt" and raw[8:].split(b"\x00", 1)[0] in (b"chara", b"ccv3"):
            continue  # replace any existing card data
        if ctype == b"IEND":
            parts.append(text_chunk("chara", payload))
        parts.append(raw)
    with open(out, "wb") as f:
        f.write(b"".join(parts))
    print(f"Wrote {out} with card '{card['data']['name']}'")


if __name__ == "__main__":
    main()
