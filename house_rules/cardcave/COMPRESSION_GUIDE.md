# Heartlight compression guide (v2, 2026-12-12)

Four ways of writing shorter text. Pick whichever is fewest tokens for that part, but never drop a rule. Previous version: `_versions/previous/COMPRESSION_GUIDE_v1.md`.

## 1. Zipf words (all parts)
Common words are usually one token each, and rare or long words split into several. So:
- use the most frequent short word: "big", not "substantial"; "sad", not "melancholic";
- keep names spelled the same every time (each spelling costs its own tokens);
- leave out rare adjectives unless they carry the character's look or voice.

## 2. Ogden Basic English (prose that people read)
Descriptions, lorebook text, help text. Basic English verbs (give, get, make, put, take, go, come, keep, let, see, say). Full sentences. No sentence is left cut off.

## 3. CardCave = W++ fields plus Caveman (machine parts)
Character fields, rulebook data, memory. W++ structure without its brackets and quotes:
```
{{char}}: Name, age, role, place.
LOOK: a; b; c.
VOICE: a; b.
TRAIT: a; b; c.
REL: who: how.
LIMIT: {{char}} never X. {{user}} says stop: {{char}} stops at once.
STYLE: length; mood; ending.
```
What it takes from Caveman:
- Drop articles, filler words ("really", "very", "just") and hedges; fragments are fine.
- One fact per item, separated by `;`. Use `->` for cause and effect and `:` for condition and result.
- Keep every negation (not, never, only, except) and every number.
- No invented abbreviations. Models misread them, so a short abbreviation can cost tokens instead of saving them.

W++ brackets, quotes and `+` signs (`[Character("X") Mind("a" + "b")]`) each cost a token and add nothing.

## 4. CORE/ZIP mode (machine-to-machine text)
For agent context, runtime rules, Botforge specs, memory notes and other text only a model reads. Pipeline:

input -> strip fluff -> remove safe stopwords -> keep high-value words -> Basic English -> Caveman -> Pareto core (the 20% of words that carry 80% of meaning) -> dense output.

Rules:
- Meaning before grammar; core signal before prose.
- Short common words before fancy words; keywords before filler.
- Keep every negation, number, name, condition (if, when, unless), uncertainty word (maybe, about) and technical constraint.
- Stop compressing the moment meaning could be read two ways.

Example. Before: "The runtime should periodically evaluate the current emotional state and determine whether an update to the character's behavioral expression is necessary." After: `runtime check emotion state -> detect change -> update behavior expression if needed`.

Tool: `python tools/cardcave_squeeze.py <file or ->` removes safe stopwords and reports the character saving. It never removes negations, numbers, conditions or uncertainty words. Read its output before using it: it is a first pass, not the final text.

Never use CORE/ZIP for the protected parts below, or for text people read (descriptions, store pages, help text).

## Protected (never compress)
Greetings, example dialogue, image prompts, the House Rules text and LIMIT lines. These are full prose: they teach the model {{char}}'s voice, and their safety wording must stay exact.

## Check before using
1. Every negation and number from the original is still there.
2. No sentence is cut off; every field ends with a full stop.
3. Measure: tokens about equal to characters ÷ 4 (tiktoken isn't installed here). Keep the shorter version only if a chat test still passes.
