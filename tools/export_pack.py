"""Copy every local file listed for a character in exports/registry.json into exports/<character_id>/,
plus a platforms.json with its links, so packs, bonuses and alternative versions can be compiled from one place.

Usage:
    python tools/export_pack.py <character_id>     # one character
    python tools/export_pack.py --all              # every character
    python tools/export_pack.py --check            # list missing files only

Existing copies are kept: a changed file is saved next to the old one with a _prev suffix (never deleted).
"""
import filecmp
import json
import os
import shutil
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REG = os.path.join(ROOT, "exports", "registry.json")


def export(cid, entry, check_only=False):
    missing = [f for f in entry.get("files", []) if not os.path.exists(os.path.join(ROOT, f))]
    if check_only:
        return missing
    out = os.path.join(ROOT, "exports", cid)
    os.makedirs(out, exist_ok=True)
    for f in entry.get("files", []):
        src = os.path.join(ROOT, f)
        if not os.path.exists(src):
            continue
        dst = os.path.join(out, os.path.basename(f))
        if os.path.exists(dst):
            if filecmp.cmp(src, dst, shallow=False):
                continue
            base, ext = os.path.splitext(dst)
            n, prev = 1, base + "_prev" + ext
            while os.path.exists(prev):
                n += 1
                prev = base + "_prev%d" % n + ext
            os.rename(dst, prev)
        shutil.copy2(src, dst)
    json.dump({"platforms": entry.get("platforms", {}), "changes": entry.get("changes", [])},
              open(os.path.join(out, "platforms.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    return missing


def main():
    reg = json.load(open(REG, encoding="utf-8"))["characters"]
    args = sys.argv[1:]
    if not args:
        print(__doc__)
        sys.exit(1)
    check = "--check" in args
    ids = list(reg) if ("--all" in args or check) else [a for a in args if not a.startswith("--")]
    for cid in ids:
        missing = export(cid, reg[cid], check_only=check)
        print(cid, "ok" if not missing else "missing: " + ", ".join(missing))


if __name__ == "__main__":
    main()
