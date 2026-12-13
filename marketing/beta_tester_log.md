# SpicyChat beta-tester log (private: NOT posted anywhere)

The user posts feedback themselves, and only after giving explicit permission per item. Each finding: what, steps, expected vs actual, where to report.

## 2026-12-04: Favorites Collections (announced 11-17, feedback channel: #feedback-favorite-collections)
Tested: created 3 collections ("Claude's Picks: Trending", "My Own Bots (milscap)", "Study: acoppens"); saved 147 own bots via Select → Add to collection. Creating, naming and saving work.

### BUG 1: pagination loses and duplicates favorites (likely high)
- Steps: Favorites (242, NSFW on) → page 1…6 (48 per page) with any sort (Trending, Popular, Top Rated).
- Actual: ~237 cards across the pages but only 191–192 unique bots per sort. Some bots appear on two pages; others never appear. Combining all 3 sorts still gives only 229/242. **13 favorites can't be reached by paging.**
- Expected: every favorite exactly once.
- Probable cause: no stable tie-breaker in the sort, or the page offset is recomputed per request.

### UX 1: count ignores the NSFW toggle
- With NSFW off, the sidebar shows "Favorites 242" but the list says "16 results", with no hint that the NSFW filter hides 226.
- Suggestion: show "16 of 242 (NSFW hidden)" or a banner.

### UX 2: "Select All" only selects the current page
- In a 147-result search, Select All selects 48. You must page through and repeat, 4 times.
- Suggestion: "Select all 147 results" link (like Gmail).

### UX 3: missing sort options in Favorites
- Only Trending / Top Rated / Popular. Missing: Recently favorited, A–Z, Last chatted, Creator.

### UX 4: no creator filter
- Can't narrow favorites by creator; the search box matches text, so "milscap" worked by luck.

### UX 5: the collection count label can show 0
- During a search, the sidebar showed "Favorites 0" while the results showed 147.

### UX 6: the "Add to collection" button sometimes needs two clicks
- The first click sometimes did nothing (seen once). Not confirmed; retest.

## 2026-12-04: Narrow by Language (announced 11-19, feedback channel: #feedback-narrow-by-language-filters)
Chat language: English (so no "Available in…" toggle; expected). Account settings unchanged.

Works:
- One language (Deutsch): 5,887 results. A spot check of an English-titled result ("Zayn Vance", title "Enemies to lovers?") has a German greeting, so it really filters by the bot's original language.
- Several languages (Deutsch + Français): 16,574 ≈ the two counts added together. The URL keeps it (`?originalLanguage=de,fr`).
- Remembered: navigating away and back to the plain homepage restored de+fr and the same count.

### BUG 2: Dutch (Nederlands) is missing from the language list
- The list has only 14 languages: English, Español, Русский, Português, Français, Deutsch, Italiano, 中文, العربية, Polski, Türkçe, 한국어, 日本語, हिन्दी.
- Searching the homepage for "Nederlands" finds 9 Dutch bots (e.g. "Lotte: Het nieuwe buurmeisje (NL Dutch Nederlands)", "De eredivisie: Het is de eredivisie in het Nederlands", "Eefje").
- With that search active, the language facet shows only "English 3":
  - 3 Dutch bots are labelled **English**: Eva @myacc17, De eredivisie @kankercellen, Sjors de Boer @omeglee.
  - The other **6 have no language at all**, so no language filter can reach them.
- Totals support this: the 14 languages add up to ~1.45M of 1,472,862 bots, so ~20k bots fall under no listed language.
- Expected: Dutch (and other detected languages) listed, and Dutch bots labelled nl.

### UX 7: the language search only knows native names
- "Deut" finds Deutsch, but "German", "Spanish", "Japanese" and "Dutch" find nothing. An English-UI user won't guess "Русский" or "日本語".
- Suggestion: match English names (and the UI language) as well.

### UX 8: count labels vs results
- Label "Deutsch 5.67k" vs 5,887 results (+4%). It's announced as rounded, but 5.67k suggests a precision it doesn't have. Maybe show "~5.9k".

## 2026-12-04: Chat header like (👍)
### UX 9: the like button gives no visible state
- In a chat (e.g. "1: Paul A 2: David H"), the 👍 in the header looks the same before and after clicking and after a reload: same outline icon, same class, no tooltip, no toast.
- You can't tell whether you already liked a bot, and clicking again may silently undo it.
- Suggestion: filled icon + "Liked" tooltip/toast, and a "Liked bots" list like Tipsy has.
- Also: there's no like button on the bot's profile page, only inside a chat.

## Still to test (from the announcements)
- [ ] Persona Lorebooks (11-18): attach a lorebook to a persona (create/edit + from the lorebook page); check the 1:1 and Group chat effect; the badge on persona cards; replace/remove. Channel: #feedback-persona-lorebook.
- [x] Narrow by Language filter (11-19): done 2026-12-04, see above (BUG 2, UX 7, UX 8). Not yet tested: the "Available in Dutch" toggle (needs the chat language switched to Nederlands; account setting, the user's call).
- [ ] Group Chat images (12-02): Qwen/Maya/Astro; 1–2 people; Glimpse keeps people.
- [ ] Glimpse (11-25), seen working. Note: red ON AIR prompt gave red glowing eyes at the end (v1). Worth reporting as a quality issue: lighting colour bleeding into the eyes.

## 2026-12-08: Lorebooks, rulebooks, chatbot editor
### BUG 3: lorebook "Unlisted" button is always disabled
- Edit Lorebook > Visibility shows Public / Private / Unlisted, but Unlisted is greyed out with no tooltip. Docs only describe Private and Public.
- Suggestion: either enable Unlisted (reviewed, not listed, entries hidden, like rulebooks) or remove the button and explain why.

### UX 10: Public lorebooks expose every entry
- Rulebooks hide their instructions when Public, but a Public lorebook shows all entries. There's no "hide entries" option. Creators who want discoverability must give away their lore.
- Suggestion: a "show entries" toggle, as rulebooks already do.

### BUG 4: auto-created lorebooks from card import get stuck in "Needs Review"
- Importing a V2 card with an embedded book creates a lorebook named after the character, with the description = the character personality (cut off), no cover, and entries flagged "Content was trimmed during import".
- A keyword "∞" (1 character) breaks the entry ("At least 3 characters required") but the import accepted it. These books can't be attached until fixed by hand, one entry at a time.
- Suggestion: validate keywords and limits at import, name the book "<Card> lore", and offer the card avatar as cover.

### UX 11: rulebook moderation flags words used to LOWER a meter
- "Mara Eikelboom - Trust" and "Rowan Sable - Signal Trust" were sent back for "Non-consensual activities" because "coercion / threat / force" appeared as things that DECREASE Trust. That's the opposite of endorsing them.
- Suggestion: context-aware check, or show creators the exact word that triggered the flag.

### UX 12: Private rulebook in review still blocks a public bot
- "Rulebook must be Unlisted or Public" even when that rulebook is already submitted. The error doesn't say which visibility the rulebook has or link to it.

### UX 13: no cover upload for rulebooks
- Rulebook cover only has "Generate" (no Upload button), unlike lorebooks and chatbots. Creators can't reuse their own art.

### UX 14: chat input ignores programmatic text / persona picker repeats
- "Don't show this again" on the persona picker doesn't stick; it reappears on every new private bot chat.
- Text set into the chat box without a key press is cleared on send (accessibility/autofill tools affected).

### UX 15: Public flips "Personality Visibility" back ON
- Switching a bot from Private/Draft to Public silently turns Personality Visibility on. Easy to leak definitions by accident.

### BUG 5: persona choice falls back to the default on first pick
- Steps: new private bot chat → "Who is going to chat with X?" → pick a non-default persona → "Chat with X".
- Actual: the chat starts "Playing as" the default persona (Milscap). Switching again via "Change Persona" works the second time. The user sees this often too (2026-12-08).
- Risk: a default persona with its own rulebook silently overrides the bot's rulebook, so creators test the wrong setup.

### UX 16: rulebook "Save for testing" fails silently above 8 meters
- Importing a 9th/10th meter works, but Save for testing does nothing: no error, no toast; the header stays "unpublished changes". Limit only found by trial.
- Suggestion: show "Max 8 meters" in the validator and on Save.

### UX 17: fixed (always-on) meters are blocked from review
- A meter used only to carry a constant instruction is flagged "can't move"; decay back to its own start value does not count. Workaround: dummy keywords. Suggest an official "always-on instructions" block.

### Open questions (no answer in docs)
- Do lorebooks need review when Private but attached to a public bot? (Docs say entries stay hidden; review status unclear.)
- Why is Unlisted disabled for lorebooks, and is it coming?

- UX 18 (2026-12-12): rulebook meter "decay" adds its value every turn (counts up), and the editor shows it as "decay +2". The word "decay" suggests going down. Life-sim needs must count up (high = urgent).
- UX 19 (2026-12-12): persona Robin Hale now has its own rulebook (Trust/Warmth/Spicyness/Story Clock), which overrode the bot's rulebook in a new chat. Workaround: chat menu, Attach Rulebook (per chat).
- UX 20 (2026-12-12): chatbot create "Save Draft" shows no message; the only sign is the address changing to /chatbot/create/<id>. After that the button says "Update Draft".
- UX 21 (2026-12-12): chatbot tag box: Enter adds the top match, so "Partner" became "Married Partner" in the list (must click the plain one). A tag that does not exist ("Fluff", "Slice of Life") makes Enter do nothing and the next tags pile up as text.
- UX 22 (2026-12-12): lorebook tags are a different list from chatbot tags (no Female; has Character, Location, Island, Profession). Imported lorebook entries still get the first keyword as name (fix by hand).
