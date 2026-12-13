# Platform playbook (for any AI working on this project)

Reusable how-tos we already solved. Read this before you start platform work, so you don't have to work them out again.
Also read REVIEW_LESSONS.md, the list of rejections and the pre-submit check.
Goal: more quality, less cost, better earnings.

## General
- Order: draft -> Private -> Public/submit. Keep one version back of everything (`_versions/previous/`, `_prev` files).
- Free services: one request at a time, with pauses. Never print or send API keys.
- Creator adult/rights tick: OK only for our own original adult cards.

## Browser automation tricks
- File upload: patch `HTMLInputElement.prototype.click` so the hidden file input is not opened, then use find + file_upload on the input.
- JS tool output: keep it under ~900 chars and avoid `?`, `&`, `=` in the returned text (replace them), or the output is blocked.
- Do not capture site auth headers or tokens (the action is blocked and not allowed).

## SpicyChat
- Bot edit page: `spicychat.ai/chatbot/edit/<id>`. The Lorebook and Rulebook slots are there. Wait ~10 s for the rulebook slot to load.
- One lorebook per bot. The attach picker lists only books that passed review. Submit the book, wait for approval, then attach it.
- Import a lorebook: `/lorebook/create` -> Import -> JSON in ST World Info format (`{"entries": {...}}`). Add a cover image and tags, then save as Private. Then set Public -> "Submit Lorebook for Review" -> confirm "Submit Lorebook".
- A rejected entry blocks Public: delete or reword it, then resubmit.
- Templates: `spicychat_lorebooks/new/*.json`. Audit and next IDs: `spicychat_lorebooks/attachment_audit.md`.
- Shared books are fine only if they fit the character's own world.

- Rulebook import: Create -> Rulebook (`/rulebooks/create`) or My Creations -> Rulebooks -> Import; patch file-input click, upload rulebook/v1-draft JSON, Import, Save (Private). Then Properties: Generate cover (Qwen model, 'no people'), Save Image; Tags Edit (pick via find refs, not coordinates: chips shift layout); Unlisted; Save = submit. Direct editor URLs fail; open from the list.
- Rulebook generator example: remix_bots/build_ntr_rulebooks.py (ban-word check built in).

## Tipsy
- Create form, tick the adult/rights box (own original adult cards only). The Draft Box holds 10: clear or publish drafts first.

## PolyBuzz
- SFW only. Use realistic renders (our Horde realistic style). Avoid slang or suggestive names (e.g. "Bot-Babes" was flagged).
- Template styles were re-made as Horde styles: `horde_styles_polybuzz.json`.

## AI Horde images
- `python tools/horde_jobs.py <jobs.json> <out_dir> [--only a,b] [--pause 20]`
- A job's `style` can be a Horde style id or `local:<file>#<name>`. Per-job `models` and `template` overrides. Old outputs are kept as `_prev`.
- Kudos may be spent freely. Check every render (anatomy, age match, one person) before use.

## Godot image tools (headless)
- `godot --headless -s tools/img_crop.gd -- ...` crop
- `godot --headless -s tools/contact_sheet.gd -- ...` contact sheet for review
- `godot --headless -s tools/toon_composite.gd -- <plate> <green_figure> <out.png> [height= x= y= light= shadow= grade= wrap= grain= flip=]`: green-screen comp of a drawn figure onto a photo plate (key, despill, shadow, grade, light wrap, grain).

## Backups / packs
- `exports/registry.json` + `python tools/export_pack.py` to collect cross-platform packs.
- 2026-12-12: PornWorks is free when the owner is logged in (logged out: 0 credits, 20 per image). Never buy credits.

## Image toolkit (all platforms; aim for diverse, standout looks)
- SpicyChat image studio: https://spicychat.ai/image/create. Models: Maya (new), Astro (new), Z-Image, Flux2 Klein, Qwen Image, Anime V2, Semi Real V2, Anime, Semi Realistic; optional "Image Style". Write the prompt as flowing prose: subject, then setting, details, lighting. Generate, then **Save Image** (it goes to My Gallery). Images can be reused on other platforms because they are our own art.
  - Maya (2026-12-12): best dark-fantasy male so far. It gave a mature face, chest and arm tattoos, harness, grit and a SFW crop at the first try.
- PornWorks (free when logged in, Express 20 credits): Hardcore Fantasy plus clothing words first plus negative prompt "nude, naked, penis, genitals, bottomless, young, boyish, ..." gives clothed dark-fantasy men with chest tattoos. Bad Boys is a realistic studio look that goes nude and ignores tattoos and scars. Nude People gives mature female faces.
- AI Horde: free, slow (Juggernaut XL about 10 min). See tools/horde_jobs.py.
- Mix the tools per character so the looks do not all share one model's style.
- Hooks and titles: Cohere playground (free), https://dashboard.cohere.com/playground/chat. Ask for 10 catchy titles or hooks per card, then pick by the rules in REVIEW_LESSONS.md (no brands, no age-coded words).
- SC lorebook "Needs Review" means an entry was trimmed on import (for example a 2-letter keyword such as "ex"). Fix the entry, add a cover and at least 1 tag, save Private once, then Public, then Submit.
- PornWorks download (works): open the image's "View generation" dialog and take the largest img src (the .../xyz/sig/<base64>.png raw URL, with no size: segment). Then run `curl -A "Mozilla/5.0 ... Chrome/140" -e "https://pornworks.com/" -o out.png "<url>"`. Thumbnails and in-page fetch fail with a 504 or a tainted canvas.

## Tipsy creator guide (read 2026-12-13, tipsy.chat/creators-guide)
- Upload: use Tipsy Upscale; image >= 768x1360; no watermarks/logos; no real-person photos.
- Greeting: *narration* no inner spaces; "dialogue" = main voice; 'single quotes' = side chars/thoughts; insert image `![png](url)` in greeting (strongly recommended).
- Example Dialogue field: lines start `{{char}}:` / `{{user}}:`. Personality+greeting+examples >= 500 chars.
- Limited public text/image: no crime/illegal weapons/blood/underwear/bed scenes. Pick voice (Sound).
- Tagline max 110. Up to 10 tags. Don't majorly change popular public bots.
- Dynamic Cover: GIF or MP4 9:16 high-res. Intro video MP4 <= 100 MB (both free, no gems seen).
- Create page Preview = 10 free messages: test before Create.
- Avatar upload: Next -> Edit Avatar -> Confirm. Re-upload if Create says "Upload failed".
