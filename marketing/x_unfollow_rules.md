# X @RecognizesReal: follow rules (owner, 2026-12-13)

## End goal (owner)
- We always follow FEWER accounts than follow us.
- Everyone we follow is a contextual, blue-checked account that follows us back and fits the brand and the owner: true fans and real X followers.
- Keep following anyway: Elon Musk (@elonmusk, the official account only) and his official companies, X's own accounts, independent media (incl. Alex Jones/Infowars and Dutch independent media, not government-sponsored), our platforms (@SpicyChatAI).
- Status 2026-12-13: 7,478 following, 2,134 followers. About 5,350 unfollows needed (about 27 days at 200 a day).

## Unfollow (tools/x_unfollow_cleanup.js, checked in this order)
1. Impersonators: fake, clone, parody, "backup" or alt accounts of Elon Musk (name or handle has elon/musk, not the official account).
2. Mainstream and state-funded media.
3. Dutch government, justice/courts, police, Interpol, military.
4. Illuminati / "videre audere" / illuminati.am inviters.
5. Accounts promoting covid shots or mandates (against freedom of choice).
6. Paid-services promo ("fake girls", OnlyFans/Telegram/"link in bio" sellers) without a blue check.
7. Spam, fraud, phishing, scam, bots, ad-only, crypto/forex pushers without a blue check.
8. Empty or abandoned accounts (default avatar, no bio) without a blue check.
9. Accounts that do not follow back and are off-brand (with or without a check).
- Phase 2 (starts by itself when a run finds nothing more to the end of the list): also accounts that do not follow back (even on-brand), and mutuals without a check that are off-brand.
- Phase 3 (final): also accounts without a blue check (even mutual and on-brand).
- DMs: senders of scam/spam, Illuminati invites or paid-service offers (no check) get unfollowed, reported (max 5 reports a day) and blocked. Needs X Chat unlocked: the owner enters the Chat PIN once; workers never do.

## Never
- Follow anyone while following >= followers, except the owner's explicit list above. Never follow back accounts that fail these rules.
- Post, like, reply or DM from the cleanup task. Enter passwords or PINs. Report accounts that are not scammers or spammers.

## Pace (owner: the most that is known to be safe, with breaks)
- X publishes no unfollow limit; its only official cap is 400 follows a day.
- Tool vendors' safe advice tops out near 200 unfollows a day with random gaps; 400+ a day risks follow-churn flags; bursts inside 30 minutes trigger soft limits.
- So: max 200 a day (all tabs together), 30-75 s random gap, a 15-25 min break after every 18-25 unfollows, never more than 25 in any 30 minutes. At any limit or warning sign: stop and pause 24 hours.
- Sources (2026): Unfollr "How to Mass Unfollow on X", Circleboom "Safe mass unfollow on Twitter", TheGuideX "Best X unfollow tools". All sell tools, so the numbers are estimates.

## Log and rollback
- localStorage '__wsfm_done' on x.com = [handle, reason, time]. A daily copy goes to marketing/x_unfollow_log.md (re-follow from it if a rule was wrong).
