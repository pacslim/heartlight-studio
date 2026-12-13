# AGENTS.md: Heartlight

Read **AI_HANDOFF.md** first, then **WORKFLOW.md** (owner workflow rules: safety, Zipf/Pareto/Caveman, platforms, packs, status format): project map, rules, commands, gotchas, status and the session log. Then read **MASTER_AI_HANDOVER.md** (owner background, collaboration principles, other projects). Then read START_HERE.md, and godot/heartlight/MODDING.md for game work.

Before platform work read **PLATFORM_PLAYBOOK.md** (solved how-tos) and **REVIEW_LESSONS.md** (rejections + pre-submit check; log every new rejection there).

Short version:
- Heartlight is a cozy fantasy anime dating sim. All characters are adults; romance is consensual; flirting is fine, and intimate moments fade to black.
- `canon.py` is the single source of truth. The builders (`build_*.py`, `rebuild_all.py`) make the cards, lorebooks and bibles. The game is in `godot/heartlight/` (Godot 4.7.2, GDScript, Compatibility renderer).
- **Keep one version back** of anything you replace or rebuild, and never delete the user's files.
- Send requests to free or community services one at a time, with pauses.
- Check outputs before presenting them and say what you could not verify. Show visual results and attach the files.
- Game tests: `godot --headless --path godot/heartlight res://tests/smoke_test.tscn`. They must end with 0 failures. Tests never touch the real save.
- Never print or send the user's API keys or personal details.
- After a work session, add an entry to the Session log at the end of AI_HANDOFF.md.