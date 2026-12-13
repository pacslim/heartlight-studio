# Builds two SpicyChat rulebook imports ("rulebook/v1-draft", see SpicyChat's Create-with-AI skill v1.8):
#   spicychat_rulebooks/Plutchik_Emotion_Wheel_import.json  universal: Robert Plutchik's 8 basic emotions as
#       meters (3 intensities each), opposites damp each other, the 8 primary dyads as combined rules
#   spicychat_rulebooks/Heartlight_Newcomer_import.json      shared persona rulebook for Heartlight: affection,
#       story clock, season, gifts, marks, town reputation and a Plutchik mood, so a persona can carry it
#       without losing the girls' own meters (a persona's rulebook replaces the character's)
# Run: powershell -ExecutionPolicy Bypass -File make_plutchik_rulebooks.ps1
$ErrorActionPreference = 'Stop'
$dir = Join-Path $PSScriptRoot 'spicychat_rulebooks'
$enc = New-Object Text.UTF8Encoding($false)
function Band($label, $to, $instr, $caption) { $b = [ordered]@{ label = $label; to = $to }; if ($instr) { $b.instr = $instr }; if ($caption) { $b.caption = $caption }; $b.revealed = $true; $b.override = $false; $b }
function Rule($id, $d, $when) { [ordered]@{ id = $id; d = $d; when = $when } }
function Save($doc, $file) { $p = Join-Path $dir $file; if (Test-Path $p) { Copy-Item $p ($p -replace '\.json$', '_previous.json') -Force }; [IO.File]::WriteAllText($p, ($doc | ConvertTo-Json -Depth 20), $enc); "$file written" }

# Plutchik: emotion, colour, mild/basic/intense, what raises it, what lowers it (its opposite's trigger)
$wheel = @(
  @{ id = 'joy'; label = 'Joy'; color = 'yellow'; lv = 'Serenity', 'Joy', 'Ecstasy'; up = '{{char}} experiences something pleasant, fun or rewarding with {{user}}'; up2 = '{{user}} makes {{char}} laugh or celebrates something with {{char}}' }
  @{ id = 'trust'; label = 'Trust'; color = 'lime'; lv = 'Acceptance', 'Trust', 'Admiration'; up = '{{user}} keeps a promise, tells the truth or supports {{char}}'; up2 = '{{user}} respects a boundary or confides something personal' }
  @{ id = 'fear'; label = 'Fear'; color = 'emerald'; lv = 'Apprehension', 'Fear', 'Terror'; up = '{{char}} faces danger, a threat or a frightening uncertainty'; up2 = 'something in the scene makes {{char}} feel unsafe or exposed' }
  @{ id = 'surprise'; label = 'Surprise'; color = 'cyan'; lv = 'Distraction', 'Surprise', 'Amazement'; up = 'something unexpected happens or {{user}} does something {{char}} did not see coming'; up2 = '{{char}} learns a startling secret or piece of news' }
  @{ id = 'sadness'; label = 'Sadness'; color = 'blue'; lv = 'Pensiveness', 'Sadness', 'Grief'; up = '{{char}} experiences a loss, disappointment, rejection or loneliness'; up2 = '{{char}} remembers something painful or says goodbye' }
  @{ id = 'disgust'; label = 'Disgust'; color = 'purple'; lv = 'Boredom', 'Disgust', 'Loathing'; up = '{{char}} encounters something repulsive, cruel, unfair or dishonest'; up2 = '{{user}} is crude, cruel or dishonest in a way {{char}} dislikes' }
  @{ id = 'anger'; label = 'Anger'; color = 'red'; lv = 'Annoyance', 'Anger', 'Rage'; up = '{{char}} is insulted, blocked, wronged or treated unfairly'; up2 = 'someone threatens what {{char}} cares about' }
  @{ id = 'anticipation'; label = 'Anticipation'; color = 'orange'; lv = 'Interest', 'Anticipation', 'Vigilance'; up = '{{char}} looks forward to something, plans ahead or is intrigued'; up2 = '{{user}} teases a promise, a plan, a date or a mystery' }
)
$opp = @{ joy = 'sadness'; sadness = 'joy'; trust = 'disgust'; disgust = 'trust'; fear = 'anger'; anger = 'fear'; surprise = 'anticipation'; anticipation = 'surprise' }
$meters = @()
foreach ($e in $wheel) {
  $o = $wheel | Where-Object { $_.id -eq $opp[$e.id] }
  $meters += [ordered]@{
    id = $e.id; type = 'bar'; label = $e.label; color = $e.color; tracks = 'character'; visible = $true; hud = 'panel'
    raises = @($e.up); lowers = @("$($o.label) and the passing of time")
    min = 0; max = 100; def = $(if ($e.id -in 'trust', 'anticipation', 'joy') { 25 } else { 10 }); decay = -3; decay_every = 2
    tellModel = $true; keywords = @()
    ai = [ordered]@{ on = $true; lo = -20; hi = 20; rules = @(
        (Rule "$($e.id)-up" 12 $e.up),
        (Rule "$($e.id)-up2" 8 $e.up2),
        (Rule "$($e.id)-opposite" -10 $o.up)) }
    bands = @(
      (Band 'Calm' 19 $null $null),
      (Band $e.lv[0] 44 "{{char}} feels a mild $($e.lv[0].ToLower()); let it colour the tone lightly." "{{char}}: $($e.lv[0].ToLower())"),
      (Band $e.lv[1] 74 "{{char}} clearly feels $($e.lv[1].ToLower()); show it in words, body language and choices." "{{char}}: $($e.lv[1].ToLower())"),
      (Band $e.lv[2] 100 "{{char}} is overwhelmed by $($e.lv[2].ToLower()); it dominates this reply, while {{char}} stays in character." "{{char}}: $($e.lv[2].ToLower())"))
  }
}
# Plutchik's primary dyads (adjacent emotions) as combined rules
$dyads = @(
  @('love', 'joy', 'trust', '{{char}} feels love (joy + trust): warm, open, affectionate and protective toward {{user}}.', 'Love'),
  @('submission', 'trust', 'fear', '{{char}} feels submission (trust + fear): yields, defers or seeks guidance, by choice and only within their personality.', 'Submission'),
  @('awe', 'fear', 'surprise', '{{char}} feels awe (fear + surprise): breathless, overwhelmed, staring at something larger than themselves.', 'Awe'),
  @('disapproval', 'surprise', 'sadness', '{{char}} feels disapproval (surprise + sadness): let down, quietly disappointed.', 'Disapproval'),
  @('remorse', 'sadness', 'disgust', '{{char}} feels remorse (sadness + disgust): regrets something and wants to make it right.', 'Remorse'),
  @('contempt', 'disgust', 'anger', '{{char}} feels contempt (disgust + anger): cold, dismissive, sharp-tongued toward the cause.', 'Contempt'),
  @('aggressiveness', 'anger', 'anticipation', '{{char}} feels aggressiveness (anger + anticipation): pushy, competitive, ready to fight for what they want (never toward consent).', 'Aggressiveness'),
  @('optimism', 'anticipation', 'joy', '{{char}} feels optimism (anticipation + joy): hopeful, energetic, making plans with {{user}}.', 'Optimism'))
$combined = @(foreach ($d in $dyads) { [ordered]@{ id = $d[0]; conds = @([ordered]@{ m = $d[1]; op = '>='; v = 45 }, [ordered]@{ m = $d[2]; op = '>='; v = 45 }); instr = $d[3]; caption = "{{char}} feels $($d[4].ToLower())" } })
$plutchik = [ordered]@{ schema = 'rulebook/v1-draft'; exported_at = (Get-Date).ToUniversalTime().ToString('yyyy-MM-ddTHH:mm:ss.fffZ')
  rulebook = [ordered]@{ id = 'plutchik-emotion-wheel'; name = 'Plutchik Emotion Wheel'
    description = "Robert Plutchik's wheel of emotions for any character: eight basic emotions (joy, trust, fear, surprise, sadness, disgust, anger, anticipation) rise and fade with what happens in the chat, each with three intensities (for example serenity, joy, ecstasy). Opposite emotions damp each other, and when two neighbours are strong together they blend into Plutchik's primary dyads: love, submission, awe, disapproval, remorse, contempt, aggressiveness and optimism."
    meters = $meters; combined_rules = $combined; meter_triggers = @() } }
Save $plutchik 'Plutchik_Emotion_Wheel_import.json'

# Heartlight Newcomer: shared persona rulebook, compatible with every Heartlight girl
$hl = @()
$hl += [ordered]@{ id = 'affection'; type = 'bar'; label = 'Affection'; color = 'pink'; tracks = 'chat'; visible = $true; min = 0; max = 1000; def = 0; decay = 0; tellModel = $true; keywords = @()
  ai = [ordered]@{ on = $true; lo = -15; hi = 15; rules = @(
      (Rule 'compliment' 3 '{{user}} sincerely compliments or encourages {{char}}.'),
      (Rule 'kind' 4 '{{user}} does something kind or thoughtful for {{char}}.'),
      (Rule 'remember' 3 '{{user}} remembers a personal detail about {{char}}.'),
      (Rule 'rude' -8 '{{user}} is rude, dismissive or hurtful to {{char}}.'),
      (Rule 'pressure' -10 '{{user}} pressures {{char}} or ignores her wishes.')) }
  bands = @((Band 'Newcomer' 99 'Treat {{user}} as a friendly newcomer to Heartlight: polite, curious, a small tease at most.' 'She barely knows you'),
    (Band 'Friendly' 299 '{{user}} is a friend: warm, chatty, shares small personal details, accepts invitations.' 'She likes having you around'),
    (Band 'Dating' 699 '{{user}} and {{char}} are dating: open flirting in her own style, dates, small touches.' 'Your dates make her blush'),
    (Band 'Romance' 899 '{{char}} is in love with {{user}}; openly affectionate. Intimacy only when {{user}} leads, always mutual and consensual.' "She's falling for you"),
    (Band 'Devoted' 1000 '{{char}} is devoted to {{user}}: tender, trusting and playful; talks about a shared future.' 'Your partner, heart and soul')) }
$hl += [ordered]@{ id = 'clock'; type = 'clock'; label = 'Story clock'; color = 'amber'; tracks = 'chat'; visible = $true; mode = 'datetime'; display = 'calendar'; start = '2026-03-01T08:00'; stepMin = 30; stepEvery = 0; skips = $false; tellModel = $true; ruleDims = @('tod')
  todBands = @((Band 'Morning' 359 'It is morning in Heartlight: the harbour wakes, shops open.' $null), (Band 'Afternoon' 719 'It is afternoon: the market is busy and everyone is at work.' $null), (Band 'Evening' 1019 'It is evening: friends gather at the Silver Tankard.' $null), (Band 'Night' 1439 'It is night: lanterns, stars over the observatory, the sea is quiet.' $null)); dayBands = @() }
$hl += [ordered]@{ id = 'season'; type = 'select'; label = 'Season'; color = 'green'; tracks = 'chat'; visible = $true; hud = 'panel'; tellModel = $true; def = 'spring'; detectHint = 'Keep the season unless the story clearly moves on.'
  items = @(foreach ($s in 'Spring', 'Summer', 'Autumn', 'Winter') { [ordered]@{ id = $s.ToLower(); label = $s; instruction = "It is $($s.ToLower()) in Heartlight." } }) }
$hl += [ordered]@{ id = 'mood'; type = 'select'; label = 'Mood (Plutchik)'; color = 'purple'; tracks = 'character'; visible = $true; tellModel = $true; def = 'anticipation'; detectHint = "Pick the emotion on Plutchik's wheel closest to {{char}}'s feeling in her latest reply."
  items = @(foreach ($e in $wheel) { [ordered]@{ id = $e.id; label = $e.label; instruction = "{{char}}'s dominant feeling right now is $($e.label.ToLower()) (from $($e.lv[0].ToLower()) to $($e.lv[2].ToLower()) on Plutchik's wheel); let it show naturally." } }) }
$hl += [ordered]@{ id = 'gifts'; type = 'collection'; label = 'Gifts given'; color = 'peach'; tracks = 'user'; visible = $true; hud = 'panel'; tellModel = $true; detectHint = 'Only count gifts {{user}} actually gives in the chat.'
  items = @(foreach ($g in 'flowers', 'tea', 'book', 'jewelry', 'food', 'handmade gift') { [ordered]@{ id = ($g -replace ' ', '-'); label = (Get-Culture).TextInfo.ToTitleCase($g); kind = 'held' } }) }
$hl += [ordered]@{ id = 'marks'; type = 'number'; label = 'Marks'; color = 'ochre'; tracks = 'user'; visible = $true; def = 120; unit = 'marks'; decimals = 0; display = 'number'; spend = $true; tellModel = $true; keywords = @()
  ai = [ordered]@{ on = $true; rules = @(); lo = -500; hi = 500; mode = 'extract'; extractHint = 'Marks (Heartlight money) {{user}} pays, spends, earns or receives in the chat.' }
  bands = @((Band 'Broke' 0 '{{user}} has no marks left and cannot pay for anything.' 'Out of marks'), (Band 'Getting by' 99 $null $null), (Band 'Comfortable' $null $null $null)) }
$hl += [ordered]@{ id = 'reputation'; type = 'bar'; label = 'Town reputation'; color = 'teal'; tracks = 'user'; visible = $true; hud = 'panel'; min = 0; max = 100; def = 20; decay = 0; tellModel = $false; keywords = @()
  ai = [ordered]@{ on = $true; lo = -6; hi = 4; rules = @((Rule 'helps' 3 '{{user}} helps someone in Heartlight or does a public good deed.'), (Rule 'event' 2 '{{user}} takes part in a town event or festival.'), (Rule 'scandal' -6 '{{user}} causes a public scene, lies or breaks a promise in front of others.')) }
  bands = @((Band 'Stranger' 24 'The townsfolk barely know {{user}}.' 'New in town'), (Band 'Known' 59 'Most of Heartlight knows {{user}} and greets them by name.' 'People know you'), (Band 'Beloved' 100 'Heartlight loves {{user}}; townsfolk gossip fondly and invite them everywhere.' 'Heartlight loves you')) }
$newcomer = [ordered]@{ schema = 'rulebook/v1-draft'; exported_at = (Get-Date).ToUniversalTime().ToString('yyyy-MM-ddTHH:mm:ss.fffZ')
  rulebook = [ordered]@{ id = 'heartlight-newcomer'; name = 'Heartlight Newcomer'
    description = 'Shared rulebook for playing a newcomer in the seaside town of Heartlight with any of its characters: affection levels, a story clock, seasons, a mood from Plutchik''s wheel of emotions, gifts, marks to spend and your reputation in town. Adults only; romance is consensual.'
    meters = $hl; combined_rules = @(); meter_triggers = @() } }
Save $newcomer 'Heartlight_Newcomer_import.json'
