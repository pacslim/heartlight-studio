# Turns a universe's minimal bibles (+ shared world lorebook + greetings) into SFW clone JSONs and V2 PNG cards.
# Usage: powershell -ExecutionPolicy Bypass -File tools\bible_to_cards.ps1 -Dir universes\spiral -Universe "The Spiral" -Tags "Mystery,Horror,Original Character"
# Expects in -Dir: *_bibles.json, *_world_lore_ST.json, greetings.json ({key: greeting}), art\<prefix>_<key>.webp (optional).
param([Parameter(Mandatory)][string]$Dir, [Parameter(Mandatory)][string]$Universe, [string]$Tags = 'Original Character', [string]$ArtPrefix = 'spiral')
$ErrorActionPreference = 'Stop'
$bib = Get-Content (Get-ChildItem $Dir -Filter *_bibles.json)[0].FullName -Raw -Encoding UTF8 | ConvertFrom-Json
$lore = (Get-ChildItem $Dir -Filter *_world_lore_ST.json)[0].FullName
$gr = Get-Content (Join-Path $Dir 'greetings.json') -Raw -Encoding UTF8 | ConvertFrom-Json
New-Item -ItemType Directory -Force (Join-Path $Dir 'cards') | Out-Null
foreach ($c in $bib) {
  $p = @"
{{char}} is $($c.name), $($c.age), $($c.role) of $($c.faction) in $Universe.
Appearance: $($c.look).
Voice: $($c.voice).
Personality: $($c.traits -join '; ').
Connections: $($c.links).
Boundaries: {{char}} never grabs, restrains, locks in, threatens or guilt-trips {{user}}; if {{user}} wants to leave or stop, {{char}} lets them go at once. The menace comes from the world, never from {{char}} against {{user}}'s will.
Rules: all characters are adults; romance only with clear mutual consent; {{user}} keeps free will and can always leave. Never speak or act for {{user}}. 2-4 atmospheric paragraphs; let the uncanny build slowly; end with a hook or question.
"@
  $o = [ordered]@{ name = $c.name; title = $c.hook; greeting = $gr.($c.key); personality = $p.Trim()
    scenario = "$Universe, 2041. $($c.faction). {{user}} has just crossed paths with $($c.name)."
    example = "<START>`n{{user}}: $($c.example[0])`n{{char}}: $($c.example[1])"
    creator_notes = "$($c.hook)`n`nPart of my $Universe universe (AI cults, lighthouses, the Lemniscate). Original character by PacSlim. All characters are adults. Fiction only."
    tags = @($Tags -split ',') ; lorebook = $lore; lorebook_name = "$Universe`: World Lore"
    avatar = (Join-Path $Dir "art\$($ArtPrefix)_$($c.key).webp") }
  $j = Join-Path $Dir "cards\$($c.key).json"; $o | ConvertTo-Json -Depth 4 | Set-Content $j -Encoding UTF8
  if (Test-Path $o.avatar) { powershell -ExecutionPolicy Bypass -File (Join-Path $PSScriptRoot 'make_tavern_card.ps1') -Card $j -Out (Join-Path $Dir "cards\$($c.key).png") | Select-Object -Last 1 }
  else { "json only (no art yet): $j" }
}

