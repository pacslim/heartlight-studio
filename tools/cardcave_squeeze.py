"""cardcave_squeeze.py - first-pass CORE/ZIP compressor for machine-only text.

Usage:
    python tools/cardcave_squeeze.py notes.md          # print squeezed text + saving
    python tools/cardcave_squeeze.py - < notes.md      # read stdin
    python tools/cardcave_squeeze.py notes.md -o out.md

What it does (see house_rules/cardcave/COMPRESSION_GUIDE.md, section 4):
- swaps long phrases for short common ones ("in order to" -> "to");
- drops safe stopwords: articles, copulas, filler adverbs;
- never touches negations, numbers, conditions, uncertainty words, modal verbs,
  {{macros}}, `code`, "quoted text", or lines that start with LIMIT:/GREETING:/EXAMPLE:.
It is a first pass. A person (or the model) reads the output before it is used.
Standard library only.
"""
import re
import sys

PHRASES = [
    (r"\bin order to\b", "to"),
    (r"\bso as to\b", "to"),
    (r"\bis able to\b", "can"),
    (r"\bare able to\b", "can"),
    (r"\bwhether or not\b", "if"),
    (r"\bwhether\b", "if"),
    (r"\ba lot of\b", "many"),
    (r"\blots of\b", "many"),
    (r"\bat this point in time\b", "now"),
    (r"\bat the moment\b", "now"),
    (r"\bdue to the fact that\b", "because"),
    (r"\bin the event that\b", "if"),
    (r"\bas well as\b", "and"),
    (r"\bmake sure\b", "ensure"),
    (r"\bprior to\b", "before"),
    (r"\bsubsequent to\b", "after"),
    (r"\ba number of\b", "some"),
    (r"\bin addition\b", "also"),
]

# Safe to drop in machine text: meaning survives without them.
DROP = set("""
a an the
is are was were be been being am
very really just basically actually simply quite rather somewhat
currently presently kindly please
that's it's
""".split())

# Never dropped, even if a future edit adds them to DROP.
KEEP = set("""
not no never only except none nor without unless if when until before after
maybe perhaps about around approximately may might must can cannot can't
don't doesn't won't isn't aren't wasn't weren't shouldn't wouldn't never
all every each any some few most least more less
""".split())

PROTECTED_LINE = re.compile(r"^\s*(LIMIT|GREETING|EXAMPLE|IMAGE|HOUSE RULES)\s*:", re.I)
SHIELD = re.compile(r"(\{\{[^}]*\}\}|`[^`]*`|\"[^\"]*\"|https?://\S+)")


def squeeze_plain(text):
    for pat, rep in PHRASES:
        text = re.sub(pat, lambda m, r=rep: _case(m.group(0), r), text, flags=re.I)
    out = []
    for tok in re.split(r"(\s+)", text):
        core = re.sub(r"^\W+|\W+$", "", tok).lower()
        if core and core in DROP and core not in KEEP and not any(c.isdigit() for c in core):
            lead = re.match(r"^\W*", tok).group(0)
            trail = re.search(r"\W*$", tok).group(0)
            if lead or trail:
                out.append(lead + trail)
            continue
        out.append(tok)
    s = "".join(out)
    s = re.sub(r"[ \t]{2,}", " ", s)
    s = re.sub(r" +([,.;:!?])", r"\1", s)
    # Capitalise sentence starts inside this segment that lost their article.
    s = re.sub(r"([.!?]\s+)([a-z])", lambda m: m.group(1) + m.group(2).upper(), s)
    return s


def _case(src, rep):
    return rep.capitalize() if src[:1].isupper() else rep


def squeeze_line(line):
    if PROTECTED_LINE.match(line):
        return line
    indent = re.match(r"^\s*", line).group(0)
    parts = SHIELD.split(line[len(indent):])
    done = [p if SHIELD.fullmatch(p or " ") else squeeze_plain(p) for p in parts]
    if done and done[0] and not SHIELD.fullmatch(parts[0]):
        done[0] = done[0].lstrip(" ")
        done[0] = done[0][:1].upper() + done[0][1:]
    s = re.sub(r"(\S)  +", r"\1 ", "".join(done))
    return indent + s


def squeeze(text):
    return "\n".join(squeeze_line(l) for l in text.split("\n"))


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    src = sys.stdin.read() if argv[1] == "-" else open(argv[1], encoding="utf-8").read()
    out = squeeze(src)
    if "-o" in argv:
        open(argv[argv.index("-o") + 1], "w", encoding="utf-8").write(out)
    else:
        sys.stdout.write(out + ("\n" if not out.endswith("\n") else ""))
    a, b = len(src), len(out)
    sys.stderr.write(f"chars {a} -> {b} ({(a - b) * 100 // max(a, 1)}% less), ~tokens {a // 4} -> {b // 4}\n")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
