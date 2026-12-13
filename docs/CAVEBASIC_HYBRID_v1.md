# CaveBasic hybrid v1: WSFM text compression (2026-12-13)

Base: JuliusBrussee/caveman skill (Apache-2.0, clone in Documents/ext/caveman). Our additions are marked [WSFM].
Goal: fewest tokens, zero lost meaning. Clarity beats compression every time.

## Layer 1: caveman core (from upstream)
- Answer first: `[thing] [action] [reason]. [next step].`
- Kill ceremony: no greeting, hedge, recap, closer, "just/really/basically".
- Short word, not invented abbreviation (`cfg` costs the same tokens as `config` and reads worse).
- Articles optional; never drop not/never/no/only/except. Numbers exact.
- One idea per sentence, max 20 words (ASD-STE100).
- Payload verbatim: code, paths, errors, names.
- Break the rules for safety warnings, irreversible steps, confused readers, anything saved outside chat.

## Layer 2: Zipf's law [WSFM]
Few words carry most meaning-per-token. Use them.
- Prefer top-2000 frequency words: they are mostly 1 token each. Rare words split into 2-4 tokens.
- Put the highest-value term first (title, tag, first line). Readers and rankers weight the start.
- One term per thing. Synonyms make the reader re-map; repeats are cheap.
- Test: if a word is outside the common list and a common word says the same, swap it.

## Layer 3: Ogden Basic English 850 [WSFM]
- Default prose vocabulary for docs, status, instructions: Basic 850 plus domain terms.
- 18 operators (come, get, give, go, keep, let, make, put, seem, take, be, do, have, say, see, send, may, will) replace most verbs: "put back" not "restore" only when shorter or clearer.
- Not for character dialogue or bot cards: voice and flavor are the product there.

## Layer 4: speed-reading layout [WSFM]
Readers skim; layout is compression for the eye.
- F-pattern: key word at line start. Bold max one phrase per block.
- Chunk: 3-7 items per list (working memory).
- Front-load numbers and verbs. Kill "There is/It is" openers.
- Short lines (under ~70 chars) read faster; tables only for real comparison.
- No regressions: never make the reader go back. Define before use.

## Layer 5: machine text (key=value ultra) [WSFM]
For AI-to-AI files, logs, handoffs, memory:
- `key=value; key=value` lines, no prose. Dates ISO. Status words fixed: DONE / TODO / FAIL / BLOCKED.
- Drop vowels never (breaks tokenizer savings). Use plain words.
- Tables of facts over paragraphs. Link, do not repeat.

## Layer 6: other minifying tricks [WSFM]
- Reference, do not restate: "see WORKFLOW.md section 3".
- Delta only: report what changed, not what stayed.
- Merge duplicates; one source of truth (canon.py rule).
- Pick the shorter of plain vs caveman per sentence (memory rule: Basic English or Caveman, whichever is fewer tokens).
- Measure: count tokens before/after on 3 samples; keep a change only if meaning tests pass.

## Where each layer applies
| Text | Layers |
|---|---|
| Chat status to owner | 1, 2, 4 (keep negations, prose greeting ok) |
| Docs, handoffs, README | 1, 3, 4, 6 |
| Memory / AI handoff | 1, 5, 6 |
| Bot cards, dialogue, lore | none of 1/3; only 2 for titles/tags; voice first |
| Commit messages | 1, 3 |

## Upstream tools worth using
- caveman-compress: compresses memory files with a readable backup (already installed as a skill).
- shrink / proxy: smaller tool output for coding agents (Apache-2.0; test before use).
