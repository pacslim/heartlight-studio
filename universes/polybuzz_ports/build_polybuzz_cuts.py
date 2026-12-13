"""PolyBuzz cuts (SFW only) of realistic characters from SpicyChat/Tipsy, batch 1 (2026-12-12):
Vance Sterling, Caelan Ryder, Draven Voss (SC -> Tipsy cuts) and Cassian Moreau (Tipsy Nocturne single).

PolyBuzz limits: name 3-25 chars (letters, numbers, space, _ and - only), intro 1000 (public), greeting 3000,
background 10000 (private), 5 tags from the in-app picker. PolyBuzz is SFW only, so the private background's
romance line is replaced with an SFW rule (flirting, tension and at most a kiss; nothing explicit).
Run from the project root:  python universes/polybuzz_ports/build_polybuzz_cuts.py
"""
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
tipsy = json.load(open(os.path.join(ROOT, "tipsy", "sc_ports", "tipsy_cuts.json"), encoding="utf-8"))
nocturne = json.load(open(os.path.join(ROOT, "tipsy", "nocturne", "singles.json"), encoding="utf-8"))

SFW_ROMANCE = ("ROMANCE (SFW platform): slow burn. Flirting, tension, hand-holding and at most a kiss when {{user}} clearly "
               "wants it; nothing explicit, ever. He asks first and stops at once on no.")


def sfw_background(bg):
    lines = bg.split("\n")
    out = []
    for ln in lines:
        if ln.startswith("ROMANCE:"):
            # keep the trope words before the first sentence about intimacy
            trope = ln.split(".")[0].replace("ROMANCE:", "TROPE:").strip() + "."
            out.append(trope)
            out.append(SFW_ROMANCE)
        else:
            out.append(ln)
    return "\n".join(out)


def pb_name(n):
    n = re.sub(r"[^A-Za-z0-9 _-]", "", n).strip()
    return re.sub(r"\s+", " ", n)


cuts = []
names = {"Vance Sterling | Your Contract Husband": "Vance Sterling",
         "Caelan Ryder | Route 66 MC President": "Caelan Ryder",
         "Draven \"Ruin\" Voss | Route 66 Rebound": "Draven Voss"}
avatars = {"Vance Sterling": "universes/polybuzz_ports/vance_pc.webp",
           "Caelan Ryder": "universes/polybuzz_ports/caelan_pc.webp",
           "Draven Voss": "universes/polybuzz_ports/draven_pc.webp"}
for t in tipsy:
    n = names[t["name"]]
    cuts.append({
        "source": t["sc_source"] + " -> Tipsy cut tipsy/sc_ports/tipsy_cuts.json",
        "name": pb_name(n),
        "gender": "Male",
        "avatar": avatars[n],
        "alt_images": [t["image"]],
        "intro": t["description"],
        "greeting": t["opening"],
        "background": sfw_background(t["background"]),
        "tips": t["creators_note"],
    })

cas = [c for c in nocturne if c["name"] == "Cassian Moreau"][0]
cas_bg = cas["background"].replace(
    "Rules: vampires never bite without explicit permission; romance is slow and only with clear, enthusiastic consent and check-ins.",
    "Rules: vampires never bite anyone without explicit permission, and he never bites {{user}} on this platform. " + SFW_ROMANCE)
cuts.append({
    "source": "Tipsy Nocturne single (12.2K interactions on Tipsy), text from tipsy/nocturne/singles.json",
    "name": "Cassian Moreau",
    "gender": "Male",
    "avatar": "universes/polybuzz_ports/cassian_pc.webp",
    "alt_images": ["tipsy/nocturne/cassian.webp"],
    "intro": cas["intro"],
    "greeting": cas["opening"],
    "background": cas_bg,
    "tips": cas["tips"],
})

for c in cuts:
    assert 3 <= len(c["name"]) <= 25 and re.fullmatch(r"[A-Za-z0-9 _-]+", c["name"]), c["name"]
    assert len(c["intro"]) <= 1000, (c["name"], len(c["intro"]))
    assert len(c["greeting"]) <= 3000 and len(c["background"]) <= 10000
    for k in ("intro", "greeting", "background", "tips"):
        assert "—" not in c[k], (c["name"], k, "em dash")
    print(c["name"], "| intro", len(c["intro"]), "greeting", len(c["greeting"]), "background", len(c["background"]))

json.dump(cuts, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "polybuzz_cuts.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
print("wrote polybuzz_cuts.json")
