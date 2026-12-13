# Turns cards_spicy/intimacy_profiles.json into:
#   spicychat_lorebooks/<First>_intimacy_ST.json   SillyTavern World Info entries to merge into each girl's
#                                                  SpicyChat lorebook once it is out of review (or import alone)
#   cards_spicy/Intimacy_Profiles.md               readable sheet of all five
# SpicyChat limits kept: keywords >= 3 characters, entry <= 2000 characters.
# Run: powershell -ExecutionPolicy Bypass -File convert_intimacy_entries.ps1
$ErrorActionPreference = 'Stop'
$root = $PSScriptRoot
$enc = New-Object Text.UTF8Encoding($false)
$src = Get-Content (Join-Path $root 'cards_spicy\intimacy_profiles.json') -Raw -Encoding UTF8 | ConvertFrom-Json
$md = New-Object Text.StringBuilder
[void]$md.AppendLine('# Heartlight: intimacy profiles (18+, SpicyChat)')
[void]$md.AppendLine(''); [void]$md.AppendLine('All five leads are consenting adults. Everything here is enthusiastic and mutual, written suggestively rather than graphically, and kept within SpicyChat''s Community Guidelines. Each girl has four lorebook entries: history, desires and kinks, boundaries (with a stop word), and secret dreams.')
foreach ($g in $src.girls) {
  $st = [ordered]@{}; $i = 0
  foreach ($e in $g.entries) {
    $keys = @($e.keys | ForEach-Object { $k = ([string]$_).Trim(); if ($k.Length -lt 3) { $k + '*' } else { $k } })
    if ($e.content.Length -gt 2000) { throw "$($e.name) is over 2000 characters" }
    $st["$i"] = [ordered]@{ uid = $i; key = $keys; keysecondary = @(); comment = $e.name; content = $e.content
      constant = $false; vectorized = $false; selective = $true; selectiveLogic = 0; addMemo = $true; order = 100; position = 0
      disable = $false; excludeRecursion = $false; preventRecursion = $false; delayUntilRecursion = $false; probability = 100
      useProbability = $true; depth = 4; group = ''; groupOverride = $false; groupWeight = 100; scanDepth = $null
      caseSensitive = $null; matchWholeWords = $null; useGroupScoring = $null; automationId = ''; role = $null
      sticky = 0; cooldown = 0; delay = 0; displayIndex = $i }
    $i++
  }
  $book = [ordered]@{ name = "Heartlight: $($g.first) 18+"; description = "Intimacy add-on for $($g.name): history, desires, boundaries and secret dreams. Adults only."; entries = $st }
  $out = Join-Path $root "spicychat_lorebooks\$($g.first)_intimacy_ST.json"
  if (Test-Path $out) { Copy-Item $out ($out -replace '\.json$', '_previous.json') -Force }
  [IO.File]::WriteAllText($out, ($book | ConvertTo-Json -Depth 10), $enc)
  [void]$md.AppendLine(''); [void]$md.AppendLine("## $($g.name) ($($g.age))")
  foreach ($e in $g.entries) { [void]$md.AppendLine(''); [void]$md.AppendLine("**$($e.name -replace '^[^:]+:\s*', '')** (keywords: $($e.keys -join ', '))"); [void]$md.AppendLine(''); [void]$md.AppendLine($e.content) }
  Write-Output "$($g.first): $i entries -> $(Split-Path $out -Leaf)"
}
$mdPath = Join-Path $root 'cards_spicy\Intimacy_Profiles.md'
if (Test-Path $mdPath) { Copy-Item $mdPath ($mdPath -replace '\.md$', '_previous.md') -Force }
[IO.File]::WriteAllText($mdPath, $md.ToString(), $enc)
Write-Output 'cards_spicy/Intimacy_Profiles.md written'
