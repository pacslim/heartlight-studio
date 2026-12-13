"""Build the Heartlight dating-sim game for SillyTavern (Quick Replies + STscript).

Run:  python build_st_game.py
Writes st_game/:
  Heartlight_QuickReplies.json        Quick Reply set (import in Quick Replies settings)
  heartlight_game.lorebook.json       World Info: live game state + every heart event
  Heartlight_Game_Guide.md            setup, how to play, and every script for manual setup

STscript syntax follows the official reference (docs.sillytavern.app/usage/st-script).
Variables are local to each chat, so every 1:1 chat is its own save game.
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import canon as C
from build_bibles import lore_entry

OUT = os.path.join(HERE, "st_game")
FEATURED = [l["name"].split()[0] for l in C.LEADS if l["featured"]]  # Mira, Seren

GIFTS = ["Star chart", "Honey cake", "Rare old book", "Rare sea herb", "Seashell jewelry", "Wildflower honey",
         "Gold jewelry", "Sunflowers", "Single red rose", "Fine whetstone", "Spicy skewers", "Rare ore",
         "Chamomile tea", "Perfume", "Salad", "Something else..."]
DATES = [l["name"] for l in C.LOCATIONS if l["id"] in ("gull_cove", "sunrise_hill", "honeycomb", "bluebell_meadow", "moonwell", "silver_tankard", "whisperwood")]

FESTIVAL_CHECKS = "\n".join(
    f'/if left=hl_date right="{se} {d}" rule=eq {{: /sys *Today is {se} {d}: {name}. {desc}* :}} |'
    for se, d, name, desc in C.CALENDAR["events"])

SCRIPTS = {
    "Start": """/buttons labels=["Start","Cancel"] Start a new Heartlight game with {{char}}? This resets affection and the calendar for this chat. |
/if left={{pipe}} right=Start rule=eq {:
/setvar key=hl_aff 0 |
/setvar key=hl_day 1 |
/setvar key=hl_season Spring |
/setvar key=hl_phase Morning |
/setvar key=hl_he 0 |
/setvar key=hl_talked 0 |
/setvar key=hl_gifted 0 |
/setvar key=hl_loc Market Square |
/sys *Spring 1, Morning. You have just arrived in Heartlight.* |
/echo severity=success Heartlight started. Good luck with {{char}}!
:}""",

    "Status": """/setvar key=hl_tier Starter (friends) |
/if left=hl_aff right=300 rule=gte {: /setvar key=hl_tier Affection (dating) :} |
/if left=hl_aff right=700 rule=gte {: /setvar key=hl_tier Romance (partners) :} |
/popup <h3>Heartlight</h3><b>{{getvar::hl_season}} {{getvar::hl_day}}</b>, {{getvar::hl_phase}}<br>Location: {{getvar::hl_loc}}<br><br><b>{{char}}</b>: {{getvar::hl_aff}} / 1000 affection<br>Tier: {{getvar::hl_tier}}<br>Heart events seen: {{getvar::hl_he}}""",

    "Next time": """/if left=hl_phase right=Morning rule=eq else={:
/if left=hl_phase right=Afternoon rule=eq else={:
/if left=hl_phase right=Evening rule=eq else={:
/setvar key=hl_phase Morning |
/incvar hl_day |
/if left=hl_day right=28 rule=gt {: /setvar key=hl_day 1 | /:"Heartlight.Next season" :}
:} {: /setvar key=hl_phase Night :}
:} {: /setvar key=hl_phase Evening :}
:} {: /setvar key=hl_phase Afternoon :} |
/setvar key=hl_date {{getvar::hl_season}} {{getvar::hl_day}} |
/sys *Time passes. It is now {{getvar::hl_season}} {{getvar::hl_day}}, {{getvar::hl_phase}}.* |
/if left=hl_phase right=Morning rule=eq {: /:"Heartlight.Festival check" :}""",

    "Next season": """/if left=hl_season right=Spring rule=eq else={:
/if left=hl_season right=Summer rule=eq else={:
/if left=hl_season right=Autumn rule=eq else={: /setvar key=hl_season Spring :} {: /setvar key=hl_season Winter :}
:} {: /setvar key=hl_season Autumn :}
:} {: /setvar key=hl_season Summer :}""",

    "Festival check": "/setvar key=hl_date {{getvar::hl_season}} {{getvar::hl_day}} |\n" + FESTIVAL_CHECKS + "\n/pass",

    "Talk": """/if left=hl_talked right=hl_day rule=eq else={:
/addvar key=hl_aff 10 |
/setvar key=hl_talked {{getvar::hl_day}} |
/echo severity=success +10 affection (first chat today)
:} {: /echo Today's chat bonus is already used. :} |
/sys *{{user}} spends some time chatting with {{char}} ({{getvar::hl_phase}}, {{getvar::hl_loc}}).* |
/trigger""",

    "Give gift": """/if left=hl_gifted right=hl_day rule=eq {: /echo severity=warning One gift per day. Try again tomorrow. | /abort :} |
/buttons labels=""" + json.dumps(GIFTS) + """ What do you give {{char}}? |
/setvar key=hl_gift {{pipe}} |
/if left=hl_gift right="" rule=eq {: /abort :} |
/if left=hl_gift right="Something else..." rule=eq {: /input What do you give {{char}}? | /setvar key=hl_gift {{pipe}} :} |
/genraw You judge gifts in a dating sim. Character: {{char}}. {{description}} {{personality}} Gift: "{{getvar::hl_gift}}". How does {{char}} feel about this gift? Answer with exactly one word: loved, liked, neutral or disliked. |
/setvar key=hl_reaction {{pipe}} |
/setvar key=hl_pts 20 |
/if left=hl_reaction right=loved rule=in {: /setvar key=hl_pts 80 :} |
/if left=hl_reaction right=liked rule=in {: /setvar key=hl_pts 45 :} |
/if left=hl_reaction right=disliked rule=in {: /setvar key=hl_pts -40 :} |
/addvar key=hl_aff {{getvar::hl_pts}} |
/if left=hl_aff right=1000 rule=gt {: /setvar key=hl_aff 1000 :} |
/if left=hl_aff right=0 rule=lt {: /setvar key=hl_aff 0 :} |
/setvar key=hl_gifted {{getvar::hl_day}} |
/sys *{{user}} gives {{char}} a gift: {{getvar::hl_gift}}.* |
/echo Gift reaction: {{getvar::hl_reaction}} ({{getvar::hl_pts}} affection) |
/trigger""",

    "Ask on a date": """/if left=hl_aff right=300 rule=lt {: /sys *{{char}} smiles, but it's a little early for a date. (Dates unlock at 300 affection; now {{getvar::hl_aff}}.)* | /abort :} |
/buttons labels=""" + json.dumps(DATES) + """ Where do you invite {{char}}? |
/setvar key=hl_loc {{pipe}} |
/if left=hl_loc right="" rule=eq {: /abort :} |
/rand from=60 to=120 round=round |
/setvar key=hl_pts {{pipe}} |
/addvar key=hl_aff {{getvar::hl_pts}} |
/if left=hl_aff right=1000 rule=gt {: /setvar key=hl_aff 1000 :} |
/sys *Date with {{char}}: {{getvar::hl_loc}}, {{getvar::hl_season}} {{getvar::hl_day}}, {{getvar::hl_phase}}.* |
/echo severity=success Date started (+{{getvar::hl_pts}} affection) |
/trigger""",

    "Heart event": """/setvar key=hl_max 3 |
""" + "\n".join(f'/if left="{{{{char}}}}" right={n} rule=in {{: /setvar key=hl_max 5 :}} |' for n in FEATURED) + """
/if left=hl_he right=hl_max rule=gte {: /echo You have seen all of {{char}}'s heart events. Keep dating! | /abort :} |
/setvar key=hl_need 100 |
/if left=hl_he right=1 rule=eq {: /setvar key=hl_need 300 :} |
/if left=hl_max right=5 rule=eq else={:
/if left=hl_he right=2 rule=eq {: /setvar key=hl_need 700 :}
:} {:
/if left=hl_he right=2 rule=eq {: /setvar key=hl_need 500 :} |
/if left=hl_he right=3 rule=eq {: /setvar key=hl_need 700 :} |
/if left=hl_he right=4 rule=eq {: /setvar key=hl_need 900 :}
:} |
/if left=hl_aff right=hl_need rule=lt {: /echo Next heart event at {{getvar::hl_need}} affection (now {{getvar::hl_aff}}). | /abort :} |
/incvar hl_he |
/sys *Heart event {{getvar::hl_he}} with {{char}} begins.* |
/trigger""",
}

ORDER = ["Start", "Status", "Talk", "Give gift", "Ask on a date", "Heart event", "Next time", "Next season", "Festival check"]
HIDDEN = {"Next season", "Festival check"}


def qr_set():
    lst = []
    for i, label in enumerate(ORDER, 1):
        lst.append({"id": i, "showLabel": True, "label": label, "icon": "", "title": f"Heartlight: {label}",
                    "message": SCRIPTS[label], "contextList": [], "preventAutoExecute": True, "isHidden": label in HIDDEN,
                    "executeOnStartup": False, "executeOnUser": False, "executeOnAi": False, "executeOnChatChange": False,
                    "executeOnGroupMemberDraft": False, "executeOnNewChat": False, "automationId": ""})
    return {"version": 2, "name": "Heartlight", "disableSend": False, "placeBeforeInput": False, "injectInput": False,
            "color": "transparent", "onlyBorderColor": False, "qrList": lst, "idIndex": len(lst) + 1}


def game_lorebook():
    E = [(["Heartlight"], "[Heartlight game state: {{getvar::hl_season}} {{getvar::hl_day}}, {{getvar::hl_phase}}, at {{getvar::hl_loc}}. "
          "{{char}}'s affection for {{user}}: {{getvar::hl_aff}}/1000. Below 300: friendly, a little shy or teasing. 300-699: openly flirty, dates. "
          "700 and above: romantic partners. Act according to the current affection and time of day. All characters are adults; romance is consensual.]", "game state", True)]
    for l in C.LEADS:
        first = l["name"].split()[0]
        for n, pts, title, desc in l["heart_events"]:
            E.append(([f"Heart event {n} with {first}"],
                      f"[Heart event {n} for {l['name']}: \"{title}\". {desc} Play this scene now: {{{{char}}}} speaks first, in character, and lets {{{{user}}}} respond.]",
                      "heart event", False))
    book = {"entries": {str(i): dict(lore_entry(i, k, c, cm, const), depth=2 if cm == "heart event" else 4)
                        for i, (k, c, cm, const) in enumerate(E)}}
    return book, len(E)


def guide():
    s = ["# Heartlight: the SillyTavern dating-sim game", "",
         "Turn any Heartlight chat into a small dating sim: a calendar with festivals, affection, daily chats, gifts judged by the AI, dates and heart events, with the character's sprite changing emotion as she talks.", "",
         "## Setup (once)", "",
         "1. **Quick Replies:** enable the Quick Replies extension, then import `Heartlight_QuickReplies.json` as a new set and turn it on (globally or for the Heartlight chats). If your version won't import the file, create a set named `Heartlight` and add each script below as a button with the same label.",
         "2. **World Info:** import `heartlight_game.lorebook.json` and link it globally or to each Heartlight character. It tells the AI the current day and affection, and holds every heart event.",
         "3. **Expressions:** enable Character Expressions. For each girl, open her chat and use *Upload sprite pack (ZIP)* with her file from `sprites/`. Set the classification source to *Main API* (uses your LLM) or *Local*.",
         "4. Open a 1:1 chat with a Heartlight girl and click **Start**.", "",
         "## How to play", "",
         "| Button | What it does |", "|---|---|",
         "| Start | New game for this chat (Spring 1, Morning, 0 affection). |",
         "| Status | Day, time, place, affection, tier, heart events seen. |",
         "| Talk | Narrates a chat; +10 affection once per day. |",
         "| Give gift | Pick a gift; the AI judges loved/liked/neutral/disliked from her card (+80/+45/+20/-40); one per day. |",
         "| Ask on a date | Unlocks at 300 affection; pick a spot; +60 to +120. |",
         f"| Heart event | Plays her next heart event when you have enough affection ({', '.join(FEATURED)}: 5 events at 100/300/500/700/900; others: 3 at 100/300/700). |",
         "| Next time | Morning, Afternoon, Evening, Night, then the next day; festivals are announced in the morning. |", "",
         "Each chat keeps its own save (variables are per chat). In group chats the variables are shared by the group.", "",
         "## Notes", "",
         "- Gift judging and heart events use your connected LLM; a smaller local model may answer the gift question with extra words, which still works as long as it contains one of the four words.",
         "- If `{{getvar::...}}` shows up literally in the AI's context, your version doesn't run macros inside World Info; then put the game-state line in the Author's Note instead.",
         "- Scripts follow the official STscript reference; I could not run them inside SillyTavern from here, so tell me any error message and I'll fix it.", "",
         "## Scripts (for manual setup)", ""]
    for label in ORDER:
        s += [f"### {label}{' (hidden helper)' if label in HIDDEN else ''}", "", "```", SCRIPTS[label], "```", ""]
    return "\n".join(s)


def main():
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "Heartlight_QuickReplies.json"), "w", encoding="utf-8") as f:
        json.dump(qr_set(), f, ensure_ascii=False, indent=2)
    book, n = game_lorebook()
    with open(os.path.join(OUT, "heartlight_game.lorebook.json"), "w", encoding="utf-8") as f:
        json.dump(book, f, ensure_ascii=False, indent=2)
    with open(os.path.join(OUT, "Heartlight_Game_Guide.md"), "w", encoding="utf-8") as f:
        f.write(guide())
    print(f"st_game: {len(ORDER)} quick replies, game lorebook with {n} entries, guide")


if __name__ == "__main__":
    main()
