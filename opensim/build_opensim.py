"""Build the OpenSim package: persona notecards per Heartlight girl, and (optionally)
test them against a running KoboldCpp exactly the way Heartlight_NPC_Chat.lsl calls it.

Run:  python build_opensim.py          (notecards only)
      python build_opensim.py --test   (also send one test message per girl to 127.0.0.1:5001)
Writes opensim/notecards/<Name>_persona.txt  -> paste into a notecard named "persona".
"""
import json, os, re, sys, textwrap, time, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "opensim", "notecards")
CARDS = {"mira_solenne": "Mira", "seren_aldwyn": "Seren", "lys_aurel": "Lys", "kaori_vell": "Kaori", "ysolde_brann": "Ys"}
EMOTIONS = "neutral, joy, love, desire, embarrassment, nervousness, surprise, sadness, anger, curiosity, amusement, excitement"
LINE = 230          # notecard lines are read in pieces of at most 255 bytes
MAX_DESC = 900      # keep the prompt short: CPU KoboldCpp must answer within OpenSim's 60 s HTTP timeout


def short(text, limit):
    if len(text) <= limit:
        return text
    cut = text[:limit]
    end = max(cut.rfind(". "), cut.rfind("! "), cut.rfind("? "))
    return cut[:end + 1] if end > limit // 2 else cut


def persona(card_key, call):
    with open(os.path.join(HERE, f"{card_key}.card.json"), encoding="utf-8") as f:
        d = json.load(f)["data"]
    full = d["name"].replace('"', "")
    desc = d["description"].replace("{{char}}", call)
    desc = re.sub(r"(^|[.!?]\s+){{user}}", r"\1A newcomer", desc).replace("{{user}}", "a newcomer")
    desc = re.sub(r"\s+", " ", desc).strip()
    text = (f"You are {call} ({full}) from the cozy fantasy seaside town of Heartlight, now visiting a virtual world. "
            f"{short(desc, MAX_DESC)} Personality: {d['personality']}. "
            "Stay in character. Reply in 1-3 short sentences, actions in *asterisks*. "
            f"Begin every reply with ONE emotion tag in square brackets, chosen from: {EMOTIONS}. "
            "All characters are adults; romance is consensual and follows the other person's pace.")
    return full, call, text


def lsl_body(system, speaker, msg, model="local", max_tokens=110):
    """Same JSON the LSL script builds (esc() + string concatenation)."""
    msgs = [{"role": "system", "content": system + f"You are talking with {speaker} in local chat."},
            {"role": "user", "content": f"{speaker}: {msg}"}]
    return json.dumps({"model": model, "max_tokens": max_tokens, "temperature": 0.8, "messages": msgs})


def main():
    os.makedirs(OUT, exist_ok=True)
    built = {}
    for key, call in CARDS.items():
        full, call, text = persona(key, call)
        lines = [full, call] + textwrap.wrap(text, LINE)
        path = os.path.join(OUT, f"{call}_persona.txt")
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write("\n".join(lines) + "\n")
        built[call] = " ".join(lines[2]) and " ".join(lines[2:]) + " "
        print(f"{call}: {len(lines)} lines, {len(text)} chars, longest line {max(len(l.encode('utf-8')) for l in lines)} bytes")
    if "--test" not in sys.argv:
        return
    for call in ("Mira", "Seren"):
        body = lsl_body(built[call], "Pac", f"hi {call}! what are you up to today?").encode("utf-8")
        t0 = time.time()
        req = urllib.request.Request("http://127.0.0.1:5001/v1/chat/completions", data=body,
                                     headers={"Content-Type": "application/json"})
        with urllib.request.urlopen(req, timeout=120) as r:
            raw = r.read()
        reply = json.loads(raw)["choices"][0]["message"]["content"]
        print(f"\n{call}: {time.time() - t0:.1f} s, response {len(raw)} bytes (OpenSim default limit 2048, script asks 4096)")
        print("  " + reply.strip().replace("\n", " ")[:300])


if __name__ == "__main__":
    main()
