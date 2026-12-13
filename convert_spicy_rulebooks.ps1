# Converts spicychat_rulebooks/heartlight_rulebooks.design.json (our own design: five rulebooks)
# into SpicyChat's Rulebook import format ("schema": "rulebook/v1-draft"), one file per girl:
#   spicychat_rulebooks/<First>_rulebook_import.json
# On SpicyChat: Create > Rulebook > Import Rulebook (or "Paste JSON instead").
# Format notes come from SpicyChat's own "Create with AI" skill (version 1.8, read 2026-11-26).
# Run: powershell -ExecutionPolicy Bypass -File convert_spicy_rulebooks.ps1
$ErrorActionPreference = 'Stop'
$dir = Join-Path $PSScriptRoot 'spicychat_rulebooks'
$enc = New-Object Text.UTF8Encoding($false)
# PowerShell 5.1 returns a top-level JSON array as one object; the extra pipeline step unrolls it
$design = @(Get-Content (Join-Path $dir 'heartlight_rulebooks.design.json') -Raw -Encoding UTF8 | ConvertFrom-Json | ForEach-Object { $_ })

function Slug([string]$s) {
  $t = ($s.ToLower() -replace "[^a-z0-9]+", '-').Trim('-')
  if ($t -notmatch '^[a-z]') { $t = 'x-' + $t }
  if ($t.Length -gt 64) { $t = $t.Substring(0, 64).TrimEnd('-') }
  return $t
}
# list-item ids (select, collection, journal) are at most 40 characters
function ItemId([string]$s) { $t = Slug $s; if ($t.Length -gt 40) { $t = $t.Substring(0, 40).TrimEnd('-') }; return $t }
# turns a design question ("Did {{user}} remember ...?") into the fact SpicyChat wants ("{{user}} remembers ...")
$verbs = @{ 'do' = 'does'; 'compliment' = 'compliments'; 'remember' = 'remembers'; 'pressure' = 'pressures'; 'encourage' = 'encourages'; 'help' = 'helps' }
function Fact([string]$q) {
  $s = $q.Trim().TrimEnd('?')
  if ($s -match '^Did \{\{user\}\} (sincerely )?(\w+)(.*)$') {
    $v = $Matches[2]; $v2 = if ($verbs.ContainsKey($v)) { $verbs[$v] } else { $v + 's' }
    return ('{{user}} ' + $Matches[1] + $v2 + $Matches[3] + '.') -replace ' or encourage ', ' or encourages ' -replace ' or ignore ', ' or ignores '
  }
  if ($s -match '^Was \{\{user\}\} (.*)$') { return '{{user}} is ' + $Matches[1] + '.' }
  return $s + '.'
}
function Cut([string]$s, [int]$n) { if ($s.Length -le $n) { return $s } return $s.Substring(0, $n - 1).TrimEnd() + '.' }
function Vis($m, $meter) {
  switch ($m.visibility) {
    'Hidden' { $meter.visible = $false }
    'Panel only' { $meter.visible = $true; $meter.hud = 'panel' }
    default { $meter.visible = $true }
  }
}
# design levels use "from"; SpicyChat bands use "to" (the highest value of the level), lowest first
function Bands($levels, [int]$max) {
  $out = @(); $lv = @($levels | Sort-Object { [int]$_.from })
  for ($i = 0; $i -lt $lv.Count; $i++) {
    $to = if ($i -lt $lv.Count - 1) { [int]$lv[$i + 1].from - 1 } else { $max }
    $b = [ordered]@{ label = (Cut $lv[$i].name 40); to = $to; instr = (Cut $lv[$i].instruction 600) }
    if ($lv[$i].status) { $b.caption = (Cut $lv[$i].status 120) }
    $b.revealed = $true; $b.override = $false
    $out += $b
  }
  return , $out
}
function Band([string]$label, $to, [string]$instr, [string]$caption) {
  $b = [ordered]@{ label = $label; to = $to }
  if ($instr) { $b.instr = $instr }
  if ($caption) { $b.caption = $caption }
  $b.revealed = $true; $b.override = $false
  return $b
}
function Rule([string]$id, [int]$d, [string]$when) { return [ordered]@{ id = $id; d = $d; when = $when } }

# hand-written levels and rules for the meters the design only describes in a note
$extra = @{
  'Unsent letters'       = @{ bands = @((Band 'Saving them' 19 "{{char}} keeps writing letters to {{user}} that she never sends."), (Band 'Ready to share' $null "{{char}} has a tin full of unsent letters to {{user}}; at a tender moment she may hand one over, blushing." 'Her letter tin is nearly full')); rules = @((Rule 'lovely-moment' 1 "{{user}} and {{char}} share a lovely, tender moment together.")) }
  'Teasing'              = @{ bands = @((Band 'Sincere' 39 "{{user}} has been sincere with {{char}}; she drops the jokes and gets flustered and honest." 'Flustered'), (Band 'Playful' 100 "{{char}} leads with jokes and teasing to hide how much she cares." 'Teasing')); rules = @((Rule 'sincere' -6 "{{user}} speaks to {{char}} openly and sincerely about feelings."), (Rule 'banter' 3 "{{user}} jokes or banters playfully with {{char}}.")) }
  'Words said'           = @{ bands = @((Band 'Quiet' 3 "{{char}} shows her feelings through actions, not words." 'She shows, not tells'), (Band 'Opening up' 7 "{{char}} has started to say small, honest things about how she feels." 'She is opening up'), (Band 'Says it' 10 "{{char}} says what she feels for {{user}} plainly and without hesitation." 'She says it out loud')); rules = @((Rule 'invited' 1 "{{user}} gently invites {{char}} to say how she feels, and she answers honestly.")) }
  'Arm-wrestling record' = @{ bands = @((Band 'Rebuilding' 311 "{{char}} has lost a match lately and wants a rematch."), (Band 'Champion' $null "{{char}} is proud of her unbeaten record, but losing to {{user}} would mean more to her than any win." 'Undefeated')); rules = @((Rule 'win' 1 "{{char}} wins an arm-wrestling match.")) }
  'Bravery'              = @{ bands = @((Band 'Hiding it' 69 "{{char}} jokes and challenges {{user}} instead of saying how she feels."), (Band 'Brave' 100 "{{char}} is close to saying 'I like you' first; she keeps almost saying it." 'Almost brave enough')); rules = @((Rule 'warmth' 5 "{{user}} tells {{char}} they enjoy her company or shows her open warmth.")) }
}
$colors = @{ 'Affection' = 'pink'; 'Time of day' = 'amber'; 'Season' = 'green'; 'Mood' = 'purple'; 'Gifts received' = 'peach'; 'Heart events' = 'crimson' }
$moodInstr = @{
  'Cheerful' = '{{char}} is in a cheerful, upbeat mood.'; 'Shy' = '{{char}} feels shy and a little quiet.'
  'Flustered' = '{{char}} is flustered and blushing.'; 'Teasing' = '{{char}} is playful and teasing.'
  'Pouting' = '{{char}} is pouting and wants a little attention.'; 'Sad' = '{{char}} feels sad and could use comfort.'
  'Loving' = '{{char}} feels loving and affectionate toward {{user}}.'
}
$selectInstr = @{
  'Tied back' = '{{char}} keeps her hair tied back and stays composed.'
  'Let down'  = '{{char}} has let her hair down: she is relaxed and openly tender with {{user}}, in private only.'
  'Open'      = 'The bet on the comet is still open.'
  'Lys won'   = 'Lys won the bet on the comet and will not let anyone forget it.'
  'Mira won'  = 'Mira won the bet on the comet; Lys is a gracious loser, mostly.'
}
$firsts = @{ 'Mira' = 'Mira'; 'Seren' = 'Seren'; 'Lys' = 'Lys'; 'Kaori' = 'Kaori'; 'Ys' = 'Ys' }

foreach ($rb in $design) {
  $first = ($rb.name -replace '^Heartlight:\s*', '').Trim()
  $meters = @()
  foreach ($m in $rb.meters) {
    $id = Slug $m.name
    $meter = [ordered]@{ id = $id; type = ''; label = (Cut $m.name 40) }
    $col = if ($colors.ContainsKey($m.name)) { $colors[$m.name] } else { 'teal' }
    $meter.color = $col
    switch ($m.type) {
      'Bar' {
        $meter.type = 'bar'; $meter.tracks = 'chat'; Vis $m $meter
        $meter.min = [int]$m.min; $meter.max = [int]$m.max; $meter.def = [int]$m.start; $meter.decay = 0
        $meter.tellModel = [bool]$m.tell_model
        $kw = @(); foreach ($g in @($m.keyword_groups)) { if ($g) { $kw += [ordered]@{ words = @($g.keywords); delta = [int]$g.change } } }
        $meter.keywords = $kw
        $rules = @(); $n = 0
        foreach ($q in @($rb.ai_questions | Where-Object { $_.meter -eq $m.name })) { $n++; $rules += Rule "$id-$n" ([int]$q.change) (Fact $q.question) }
        if ($extra.ContainsKey($m.name)) { $rules += $extra[$m.name].rules }
        $big = if ($meter.max -ge 500) { 15 } else { 10 }
        $meter.ai = [ordered]@{ on = ($rules.Count -gt 0); rules = $rules; lo = -$big; hi = $big }
        $meter.bands = if ($m.levels) { Bands $m.levels $meter.max } else { $extra[$m.name].bands }
      }
      'Pips' {
        $meter.type = 'pips'; $meter.tracks = 'chat'; Vis $m $meter
        $meter.min = 0; $meter.max = [int]$m.steps; $meter.def = [int]$m.start; $meter.decay = 0
        $meter.tellModel = [bool]$m.tell_model; $meter.keywords = @()
        $rules = @(); $n = 0
        foreach ($q in @($rb.ai_questions | Where-Object { $_.meter -eq $m.name })) { $n++; $rules += Rule "$id-$n" ([int]$q.change) (Fact $q.question) }
        if ($extra.ContainsKey($m.name)) { $rules += $extra[$m.name].rules }
        $meter.ai = [ordered]@{ on = ($rules.Count -gt 0); rules = $rules; lo = -2; hi = 2 }
        $meter.bands = if ($m.levels) { Bands $m.levels $meter.max } else { $extra[$m.name].bands }
      }
      'Number' {
        $meter.type = 'number'; $meter.tracks = 'chat'; Vis $m $meter
        $meter.def = [int]$m.start; $meter.unit = [string]$m.unit; $meter.decimals = 0; $meter.display = 'number'
        $meter.tellModel = [bool]$m.tell_model; $meter.keywords = @()
        $meter.ai = [ordered]@{ on = $true; rules = @($extra[$m.name].rules); lo = -1; hi = 1 }
        $meter.bands = $extra[$m.name].bands
      }
      'Story clock' {
        $meter.type = 'clock'; $meter.tracks = 'chat'; Vis $m $meter
        $meter.mode = 'datetime'; $meter.display = 'calendar'; $meter.start = '2026-03-01T08:00'
        $meter.stepMin = 30; $meter.stepEvery = 0; $meter.skips = $false; $meter.tellModel = $true; $meter.ruleDims = @('tod')
        $sched = @{}
        foreach ($part in (($m.note -replace '^Drives schedules:\s*', '') -split ';\s*(?=(Morning|Afternoon|Evening|Night):)' | Where-Object { $_ -match ':' })) {
          $k, $v = $part -split ':\s*', 2; $sched[$k.Trim()] = $v.Trim()
        }
        $tod = @(); $ends = [ordered]@{ Morning = 359; Afternoon = 719; Evening = 1019; Night = 1439 }
        foreach ($k in $ends.Keys) {
          $where = if ($sched[$k]) { $sched[$k] } else { 'her usual places' }
          $tod += Band $k $ends[$k] (Cut "It is $($k.ToLower()). {{char}} is usually at: $where." 600) $null
        }
        $meter.todBands = $tod; $meter.dayBands = @()
      }
      'Pick one' {
        $meter.type = 'select'; $meter.tracks = 'chat'; Vis $m $meter; $meter.tellModel = [bool]$m.tell_model
        $meter.def = ItemId $m.start
        $meter.detectHint = switch ($m.name) {
          'Season' { 'Keep the current season unless the story clearly moves on to the next season.' }
          'Mood' { "Pick {{char}}'s mood in her latest reply." }
          'Hair down' { '{{char}} lets her hair down only in private with {{user}}, once they are in love.' }
          default { 'Pick the item that matches the latest messages.' }
        }
        $items = @()
        foreach ($it in $m.items) {
          $ins = if ($m.name -eq 'Mood') { $moodInstr[$it] } elseif ($m.name -eq 'Season') { "It is $($it.ToLower()) in Heartlight." } else { $selectInstr[$it] }
          $items += [ordered]@{ id = (ItemId $it); label = (Cut $it 40); instruction = $ins }
        }
        $meter.items = $items
      }
      'Collection' {
        $meter.type = 'collection'; $meter.tracks = 'chat'; Vis $m $meter; $meter.tellModel = [bool]$m.tell_model
        $meter.detectHint = 'Only count gifts {{user}} actually gives {{char}} in the chat.'
        $meter.items = @($m.items | ForEach-Object { [ordered]@{ id = (ItemId $_); label = (Cut ([string]$_) 40); kind = 'held' } })
      }
      'Journal' {
        $meter.type = 'journal'; $meter.reads = 'all'; $meter.visible = 'shown'; $meter.tellModel = $true
        $meter.detectHint = 'Record a heart event only when the latest messages clearly play out that moment.'
        $meter.items = @($m.events | ForEach-Object {
            $h = ($_.summary -replace '\byou\b(?= (finds|discovers|hears|judges))', '{{user}}' -replace '\byou\b', '{{user}}' -replace '\bYou\b', '{{user}}')
            [ordered]@{ id = (ItemId $_.name); label = (Cut $_.name 40); hint = (Cut $h 200) } })
      }
      default { throw "Unknown meter type '$($m.type)' in $($rb.name)" }
    }
    $meters += $meter
  }
  $doc = [ordered]@{
    schema = 'rulebook/v1-draft'; exported_at = (Get-Date).ToUniversalTime().ToString('yyyy-MM-ddTHH:mm:ss.fffZ')
    rulebook = [ordered]@{
      id = Slug "heartlight-$first"; name = (Cut "Heartlight: $first" 60); description = (Cut $rb.description 800)
      meters = $meters; combined_rules = @(); meter_triggers = @()
    }
  }
  $json = $doc | ConvertTo-Json -Depth 20
  $out = Join-Path $dir "$($first)_rulebook_import.json"
  if (Test-Path $out) { Copy-Item $out ($out -replace '\.json$', '_previous.json') -Force }
  [IO.File]::WriteAllText($out, $json, $enc)
  $q = 0; foreach ($mt in $meters) { if ($mt.ai -and $mt.ai.on) { $q += @($mt.ai.rules).Count }; if ($mt.type -in 'select') { $q++ } }
  if ($meters | Where-Object { $_.type -eq 'collection' }) { $q++ }; if ($meters | Where-Object { $_.type -eq 'journal' }) { $q++ }
  Write-Output ("{0}: {1} meters, {2} AI questions -> {3}" -f $first, $meters.Count, $q, (Split-Path $out -Leaf))
}
