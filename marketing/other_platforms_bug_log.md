# Bugs and annoyances on other platforms (not SpicyChat): private, send only when the user decides

Format: platform · what · steps to reproduce · expected vs actual · screenshots (marketing/bug_screens/).

## AfterHours (afterhour.app)

### AH-1: attaching a lorebook to a character in review doesn't save (2026-12-04)
- Steps:
  1. My Characters → a character marked "Pending Review" (Lucan Vale) → /edit/<id>.
  2. Advanced → Lorebook → "+" (add-lorebook).
  3. Click + on your own lorebook ("Greyhaven: The Night Ferry"). The picker shows "1 Lorebooks selected" with the thumbnail.
  4. Click Save in the picker.
- Actual: the picker closes, but "Attach Lorebooks" still shows 0 and no thumbnail. Same after a reload. Tried twice.
- Expected: the lorebook shows as attached (then saved with the character).
- Also: once, the page froze completely (renderer unresponsive) right after clicking Save in the picker; a reload was needed.
- Screens: ah_lorebook_picker_selected.jpg, ah_lorebook_after_save_empty.jpg
- Workaround: attach the lorebook while creating the character, or try again after review.

### AH-2: the edit page shows an empty "Untitled Entry" template in the character's own lorebook
- The create/edit and lorebook pages start with an empty "Untitled Entry" in "General". When you import a JSON lorebook, that empty entry stays alongside the imported ones; you must delete it manually or an empty entry is saved.

### AH-3: avatar img alt/src placeholder
- After uploading an avatar on /create, the `<img alt="avatar">` in the DOM still points to a placeholder asset (assets/butt.jpg) while the preview shows the right image. Cosmetic/accessibility only.

## Tipsy (tipsy.chat)
- (none logged yet) Note: editing an approved card sends it back to Pending (expected, but worth a "this will need review again" warning before Update).

### AH-4: "Import Character Card" (V2 PNG) drops fields (2026-12-05)
- Steps: /create → Import Character Card → a valid chara_card_v2 PNG (cards_tavern/Ovi_Spirit_Box.png; validated, imports fine elsewhere).
- Imported OK: name, first greeting, 1 alternate greeting, personality (description), scenario, tags (first 6).
- NOT imported: the avatar (the card's own image), the 2nd alternate greeting, example dialogue (mes_example), creator notes, the embedded lorebook (character_book).
- Also: the Create button stayed disabled with "Make sure all required fields are filled" and no field highlighted; after re-uploading the avatar it worked. The message should name the missing field.

## Storychat (storychat.app)
### SC-1: the create page freezes the browser (2026-12-05)
- /create (after "Don't show again" on the guide) → clicking Create froze the renderer (Chrome screenshot/CDP timeouts); /create/character shows only the header.

## Babechat (babechat.us)
### BB-1: typing focus jumps to the Agent chat box
- While typing into the Character Details/Start fields, keystrokes sometimes land in the "Agent (Beta)" chat textarea, and a slash command there sends them. Risk: half-typed text sent to the AI helper.
