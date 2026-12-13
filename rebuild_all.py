"""Rebuild every Heartlight output, keeping one version back.

Run:  python rebuild_all.py            (snapshot, then rebuild everything)
      python rebuild_all.py --rollback (put the previous snapshot back)

Before rebuilding, the current state of every generated file is copied into
_versions/previous/. Nothing is ever deleted: files are copied over, so the
snapshot always holds the last version of each file.
"""
import os, shutil, subprocess, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
PREV = os.path.join(HERE, "_versions", "previous")

# Generated or hand-edited files worth rolling back (not the big art originals,
# which keep their own _old / _v2 copies).
TRACKED_DIRS = ["lorebooks", "bible", "cards_npc", "cards_nightin", "cards_spicy", "st_game",
                "spicychat_lorebooks", "spicychat_rulebooks", "sprites"]
TRACKED_FILES = ["canon.py", "build_bibles.py", "build_lorebooks.py", "build_spicy_cards.py", "build_st_game.py",
                 "build_spicy_rulebooks.py", "build_spicy_lorebooks.py", "convert_cards.py", "make_card.py",
                 "style_bible.md", "casting-board.html",
                 "mira_solenne.card.json", "lys_aurel.card.json", "seren_aldwyn.card.json", "kaori_vell.card.json", "ysolde_brann.card.json",
                 "Mira Solenne.png", "Lys Aurel.png", "Seren Aldwyn.png", "Kaori Vell.png", "Ys Brann.png"]
BUILDERS = ["build_lorebooks.py", "build_bibles.py", "build_spicy_cards.py", "build_st_game.py",
            "build_spicy_rulebooks.py", "build_spicy_lorebooks.py"]


def copy_all(src_root, dst_root):
    n = 0
    for d in TRACKED_DIRS:
        s = os.path.join(src_root, d)
        if os.path.isdir(s):
            shutil.copytree(s, os.path.join(dst_root, d), dirs_exist_ok=True)
            n += sum(len(f) for _, _, f in os.walk(s))
    for f in TRACKED_FILES:
        s = os.path.join(src_root, f)
        if os.path.isfile(s):
            os.makedirs(dst_root, exist_ok=True)
            shutil.copy2(s, os.path.join(dst_root, f))
            n += 1
    return n


def snapshot():
    n = copy_all(HERE, PREV)
    with open(os.path.join(PREV, "SNAPSHOT.txt"), "w", encoding="utf-8") as f:
        f.write(f"Snapshot taken {time.strftime('%Y-%m-%d %H:%M:%S')}, {n} files.\n")
    print(f"snapshot: {n} files -> _versions/previous/")


def rollback():
    if not os.path.isdir(PREV):
        sys.exit("No previous snapshot to roll back to.")
    # keep the version we're replacing too, so a rollback can itself be undone
    copy_all(HERE, os.path.join(HERE, "_versions", "before_rollback"))
    n = copy_all(PREV, HERE)
    print(f"rolled back {n} files from _versions/previous/ (the replaced versions are in _versions/before_rollback/)")


def main():
    if "--rollback" in sys.argv:
        rollback()
        return
    snapshot()
    for b in BUILDERS:
        print(f"--- {b}")
        subprocess.run([sys.executable, os.path.join(HERE, b)], check=True, cwd=HERE)
    print("rebuild done")


if __name__ == "__main__":
    main()
