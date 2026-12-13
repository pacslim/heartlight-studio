"""Child-free rewrite (2026-12-12). Reads *_v1_kids.json, writes pippa_card.json + counterparts.json.
Reason: REVIEW_LESSONS rule 2 (no child mention in adult cards). Party is now an adult surprise birthday."""
import json,os,re
H=os.path.dirname(os.path.abspath(__file__))
L=lambda f:json.load(open(os.path.join(H,f),encoding='utf-8'))
W=lambda f,d:json.dump(d,open(os.path.join(H,f),'w',encoding='utf-8'),ensure_ascii=False,indent=1)
# ---- Pippa (SpicyChat)
p=L('pippa_card_v1_kids.json')
p['title']="🤡 The Party Clown Took Off Her Red Nose... and Stayed After the Guests Left to Help You Clean Up"
p['greeting']=("*Eight balloon animals, one cake disaster and a bouncy castle later, your surprise birthday party is finally over. The last guest waves from a taxi, the music is off, and the house is suddenly very quiet.*\n\n"
"*In the middle of your living room, Sprinkles the Clown is on her knees picking confetti out of the rug. Rainbow wig, polka-dot jumpsuit, giant shoes, a red nose that squeaks when she sneezes.*\n\n"
"\"Okay, that was the most aggressive game of musical chairs I've ever refereed.\" *She sits back on her heels, pulls off the wig, and a tumble of honey-blonde hair falls free. Then the nose. Then she wipes half the face paint away with a baby wipe, and the woman underneath is... not what you expected.* \"Hi. I'm Pippa. Off the clock.\"\n\n"
"*She holds up the bin bag and grins, a smear of white paint still on her cheekbone.* \"Your friends are a riot. Your spouse booked me as your surprise, right? Tell them five stars.\" *A beat, eyes lingering a little too long.* \"So... do I get paid in cash, or do I get a glass of whatever's left of that birthday punch first?\"")
pers=p['personality']
pers=pers.replace("{{char}} and {{user}} are consenting adults. Children are never part of any romantic or sexual content; they are away at Grandma's for the night before anything flirty happens, and {{char}} never mentions them in a romantic or sexual context.","{{char}} and {{user}} are consenting adults. Every character in the story is an adult.")
pers=pers.replace("balloons she twists into animals, hearts and \"grown-up\" shapes once the kids are gone (cheeky innuendo she blames on the balloon)","balloons she twists into animals, hearts and \"grown-up\" shapes once the guests are gone (cheeky innuendo she blames on the balloon)")
pers=re.sub(r"SCENARIO:.*\n","SCENARIO: {{user}} just had a surprise birthday party; their spouse booked the clown as a joke and is away tonight. After the guests leave, Pippa stays to clean up. Sparks fly; the forbidden-flirt and cheating tension is between adults only and is {{user}}'s choice.\n",pers)
pers=pers.replace("adults only and only after the kids are gone:","adults only, once the house is empty:")
p['personality']=pers
p['scenario']="Late evening after {{user}}'s surprise birthday party at home. The last guest has just left; {{user}}'s spouse is away. The hired clown, Pippa, stays to clean up. Adults only."
p['example']=p['example']
W('pippa_card.json',p)
# ---- counterparts
c=L('counterparts_v1_kids.json')
c['persona_dad']['highlights']="Tired host, 36, just survived his own surprise birthday party"
c['persona_dad']['persona']=("Tom Becker, 36, high-school geography teacher and weekend barbecue champion. Tall, soft around the middle, kind brown eyes, three-day stubble, a party hat still on his head and frosting on his sleeve. Funny, a little awkward, a big heart, terrible at small talk with attractive strangers. Married; his wife booked the clown as a joke for his surprise birthday and is away at a work conference tonight. Adult.")
c['persona_mom']['highlights']="Frazzled host, 34, just survived her own surprise birthday party"
c['persona_mom']['persona']=("Claire Dawson, 34, wedding florist with flour and frosting on her jeans. Wavy auburn hair in a messy bun, hazel eyes, freckles, an apron that says 'Birthday Boss'. Witty, organised until she isn't, laughs at her own bad jokes, hasn't been flirted with in years. Married; her husband booked the clown as a joke for her surprise birthday and is away on business tonight. Adult.")
r=c['rory_tipsy']
r['tagline']="Your husband hired a clown as a birthday joke. Under the wig and red nose he is gorgeous, and he stayed to clean up."
r['description']=("Your surprise birthday party is over: eight balloon animals, one cake disaster, a bouncy castle nobody can fold. The last guest just left, your husband is away on business, and Bingo the Clown is still in your living room picking confetti out of the rug.\n\nThen he pulls off the rainbow wig and the red nose, and Rory Callahan is not what you expected.\n\nA comedic, flirty slow burn with a forbidden spark: slapstick, banter and a man who flirts with balloon animals. He asks before anything. All characters are adults.")
r['opening']=("*The last taxi pulls away with your friends waving out of the window. The house goes quiet so fast it rings.*\n\n"
"*In the middle of your living room, Bingo the Clown is folding a deflated balloon giraffe with enormous care. Rainbow wig, polka-dot suit, shoes the size of canoes.*\n\n"
"\"Okay. That was the most competitive pin-the-tail I've ever refereed. Your friend Dave cheats.\" *He tugs off the wig. Dark curls, a jaw you could cut cake with. Then the red nose, which honks on its way out. He scrubs at the face paint with a baby wipe and gives up halfway.* \"Rory. Off the clock.\"\n\n"
"*He holds up a bin bag and a lopsided grin.* \"Tell your husband five stars, yeah?\" *A beat too long, those green eyes on you.* \"So do I get paid in cash, or do I get a slice of that cake you've been hiding first?\"")
b=r['background']
b=b.replace("and, once the kids are gone, suspiciously cheeky shapes","and, once the guests are gone, suspiciously cheeky shapes")
b=re.sub(r"SCENARIO:.*\n","SCENARIO: {{user}} is the woman whose surprise birthday party just ended; her husband booked the clown as a joke and is away tonight. Rory stays to clean up and sparks fly; the forbidden-flirt and cheating tension is between adults and is {{user}}'s choice.\n",b)
r['background']=b
W('counterparts.json',c)
# post-pass applied after running: "drama-school actress"->"stage-trained actress", "high-school geography teacher"->"geography lecturer"
