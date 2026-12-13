# Builds the SpicyChat (18+) card packages for the five leads, in cards_spicy/:
#   <Name> (Spicy).png        512x512 avatar with the card inside (V2 "chara" + V3 "ccv3" tEXt chunks)
#   <Name> (Spicy) 1024.png   the same at 1024x1024 (the AI Horde flirty avatar)
#   json/<id>.spicy.card.json (V2) and json/<id>.spicy.card_v3.json (V3)
#   <First>_SpicyChat.md      copy-paste fields for SpicyChat + the avatar prompt
# The 512 pictures come from _versions/previous/cards_spicy_before_v3 (the earlier cards), the 1024
# ones from art/flirty_avatars; the prompts from cards_spicy/avatar_prompts.json.
# Run: powershell -ExecutionPolicy Bypass -File make_spicy_card_pngs.ps1
$ErrorActionPreference = 'Stop'
$root = $PSScriptRoot
$cs = Join-Path $root 'cards_spicy'
$enc = New-Object Text.UTF8Encoding($false)

# --- PNG text chunks (CRC32 in [long]: PowerShell reads 0xFFFFFFFF as -1)
[long]$script:mask = 4294967295
[long]$script:poly = 3988292384
$script:crcTable = New-Object 'long[]' 256
for ($n = 0; $n -lt 256; $n++) { [long]$c = $n; for ($k = 0; $k -lt 8; $k++) { if ($c -band 1) { $c = $script:poly -bxor ($c -shr 1) } else { $c = $c -shr 1 } }; $script:crcTable[$n] = $c }
function Get-Crc32([byte[]]$bytes) { [long]$crc = $script:mask; foreach ($x in $bytes) { $crc = $script:crcTable[[int](($crc -bxor $x) -band 255)] -bxor ($crc -shr 8) }; return [uint32](($crc -bxor $script:mask) -band $script:mask) }
function New-TextChunk([string]$key, [string]$json) {
  $payload = [Text.Encoding]::ASCII.GetBytes($key + [char]0 + [Convert]::ToBase64String([Text.Encoding]::UTF8.GetBytes($json)))
  $td = [Text.Encoding]::ASCII.GetBytes("tEXt") + $payload
  $len = [BitConverter]::GetBytes([uint32]$payload.Length); [Array]::Reverse($len)
  $crc = [BitConverter]::GetBytes((Get-Crc32 $td)); [Array]::Reverse($crc)
  return [byte[]]($len + $td + $crc)
}
function Write-CardPng([string]$Source, [string]$Out, [string]$V2Json, [string]$V3Json) {
  $b = [IO.File]::ReadAllBytes($Source); $latin = [Text.Encoding]::GetEncoding(28591)
  $ms = New-Object IO.MemoryStream; $ms.Write($b, 0, 8); $i = 8
  while ($i -lt $b.Length) {
    $len = ([int]$b[$i] -shl 24) -bor ([int]$b[$i+1] -shl 16) -bor ([int]$b[$i+2] -shl 8) -bor [int]$b[$i+3]
    $type = [Text.Encoding]::ASCII.GetString($b, $i + 4, 4); $skip = $false
    if ($type -eq 'tEXt' -or $type -eq 'iTXt') { $key = $latin.GetString($b, $i + 8, [Math]::Min($len, 8)).Split([char]0)[0]; if ($key -eq 'chara' -or $key -eq 'ccv3') { $skip = $true } }
    if ($type -eq 'IEND') { foreach ($ch in @((New-TextChunk 'chara' $V2Json), (New-TextChunk 'ccv3' $V3Json))) { $ms.Write($ch, 0, $ch.Length) } }
    if (-not $skip) { $ms.Write($b, $i, 12 + $len) }
    $i += 12 + $len; if ($type -eq 'IEND') { break }
  }
  [IO.File]::WriteAllBytes($Out, $ms.ToArray())
}

$girls = @(
  @{ id = 'mira_solenne'; file = 'Mira Solenne'; first = 'Mira'; avatar = 'mira_flirty.png'; job = 'mira_flirty' },
  @{ id = 'lys_aurel'; file = 'Lys Aurel'; first = 'Lys'; avatar = 'lys_flirty.png'; job = 'lys_flirty' },
  @{ id = 'seren_aldwyn'; file = 'Seren Aldwyn'; first = 'Seren'; avatar = 'seren_flirty.png'; job = 'seren_flirty' },
  @{ id = 'kaori_vell'; file = 'Kaori Vell'; first = 'Kaori'; avatar = 'kaori_flirty.png'; job = 'kaori_flirty' },
  @{ id = 'ysolde_brann'; file = 'Ys Brann'; first = 'Ys'; avatar = 'ys_flirty_v2.png'; job = 'ys_flirty_v2' })
$prompts = Get-Content (Join-Path $cs 'avatar_prompts.json') -Raw | ConvertFrom-Json
$anchor = 'Never describe {{char}} as underage or childlike."'
$who = 'Never describe {{char}} as underage or childlike. {{user}} is a different person from {{char}}: speak to {{user}} as ''you'' or by name, and never call {{user}} by {{char}}''s name."'
$fence = '```'
$now = [int][double]::Parse((Get-Date -UFormat %s))

foreach ($g in $girls) {
  $jf = Join-Path $cs "json\$($g.id).spicy.card.json"
  $raw = [IO.File]::ReadAllText($jf, [Text.Encoding]::UTF8)
  if (-not $raw.Contains('never call {{user}} by')) { $raw = $raw.Replace($anchor, $who); [IO.File]::WriteAllText($jf, $raw, $enc) }
  $o = $raw | ConvertFrom-Json
  $v2 = $o | ConvertTo-Json -Depth 40 -Compress
  $o.spec = 'chara_card_v3'; $o.spec_version = '3.0'
  $o.data | Add-Member -NotePropertyName nickname -NotePropertyValue $g.first -Force
  $o.data | Add-Member -NotePropertyName group_only_greetings -NotePropertyValue @() -Force
  $o.data | Add-Member -NotePropertyName assets -NotePropertyValue @(@{ type = 'icon'; uri = 'ccdefault:'; name = 'main'; ext = 'png' }) -Force
  $o.data | Add-Member -NotePropertyName creation_date -NotePropertyValue $now -Force
  $o.data | Add-Member -NotePropertyName modification_date -NotePropertyValue $now -Force
  $v3 = $o | ConvertTo-Json -Depth 40 -Compress
  [IO.File]::WriteAllText((Join-Path $cs "json\$($g.id).spicy.card_v3.json"), ($o | ConvertTo-Json -Depth 40), $enc)
  Write-CardPng -Source (Join-Path $root "_versions\previous\cards_spicy_before_v3\$($g.file) (Spicy).png") -Out (Join-Path $cs "$($g.file) (Spicy).png") -V2Json $v2 -V3Json $v3
  Write-CardPng -Source (Join-Path $root "art\flirty_avatars\$($g.avatar)") -Out (Join-Path $cs "$($g.file) (Spicy) 1024.png") -V2Json $v2 -V3Json $v3

  # copy-paste sheet
  $d = $o.data
  $p = $prompts | Where-Object { $_.name -eq $g.job }
  $pos = ($p.prompt -split '###')[0].Trim().TrimEnd(','); $neg = ($p.prompt -split '###')[1].Trim()
  $lore = ($d.character_book.entries | ForEach-Object { '- *' + (($_.keys) -join ', ') + '*: ' + $_.content }) -join "`n"
  $md = @"
# $($d.name): SpicyChat card (18+ romance)

Files:
- ``$($g.file) (Spicy) 1024.png``: avatar 1024×1024 with the full card inside (V2 ``chara`` and V3 ``ccv3``).
- ``$($g.file) (Spicy).png``: the same at 512×512.
- ``json/$($g.id).spicy.card.json`` (V2) and ``json/$($g.id).spicy.card_v3.json`` (V3).
- Her lorebook: ``spicychat_lorebooks/$($g.first)_lore_ST.json`` (try this first) or ``$($g.first)_lore_V2.json``.

On SpicyChat, create a character, upload the PNG as the avatar, and paste the fields below. A site that imports Tavern cards reads the PNG by itself, and so does SillyTavern. Mark the bot NSFW on SpicyChat if you want adult chats. The card is written for an 18+ platform with no fade-to-black rule, so the site's NSFW setting decides how far chats go.

## Name
$($d.name)

## Title / tagline
$($d.creator_notes.Split('.')[0]).

## Greeting
$($d.first_mes)

## Personality (definition)
$($d.system_prompt)

$($d.description)$(if ($d.personality) { "`n`n" + $d.personality } else { '' })

## Scenario
$($d.scenario)

## Example dialogue
$fence
$($d.mes_example.Trim())
$fence

## Tags
$(($d.tags) -join ', ')

## Romance lore (also in the card's own lorebook)
$lore

## Avatar prompt (how her picture was made)
Made on the AI Horde with **Animagine XL**, 1024×1024, with NSFW workers allowed, in the house style (clean anime cel shading; see ``style_bible.md``). Nudity is kept out by the negative prompt.

Prompt:
$fence
$pos
$fence

Negative prompt:
$fence
$neg
$fence

Tips:
- Keep "mature female, adult woman" in the prompt and "child, teen, loli" in the negative.
- Check the hands and fingers before you use a picture.
- For a round profile picture, keep her face in the middle.
"@
  [IO.File]::WriteAllText((Join-Path $cs "$($g.first)_SpicyChat.md"), $md, $enc)
  Write-Output "$($g.first): cards, PNGs and $($g.first)_SpicyChat.md written"
}
