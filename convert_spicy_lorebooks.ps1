# Converts the SpicyChat lorebooks (spicychat_lorebooks/<Name>_lorebook.json, our own simple
# name/keywords/content list) into the two standard formats other platforms export, so SpicyChat's
# "import from other platforms (.JSON)" can read them:
#   <Name>_lore_ST.json  SillyTavern World Info ("entries": {"0": {uid, key, comment, content, ...}})
#   <Name>_lore_V2.json  Character Book V2, as on Chub ("entries": [{id, keys, content, enabled, ...}])
# SpicyChat limits kept: name <= 25, description <= 100, content <= 2000 chars, <= 5000 entries.
# Run: powershell -ExecutionPolicy Bypass -File convert_spicy_lorebooks.ps1
$ErrorActionPreference = 'Stop'
$dir = Join-Path $PSScriptRoot 'spicychat_lorebooks'
$enc = New-Object Text.UTF8Encoding($false)   # no byte-order mark: web importers choke on it

function Cut([string]$s, [int]$n) { if ($s.Length -le $n) { return $s } return $s.Substring(0, $n) }
# SpicyChat needs keywords of at least 3 characters: a shorter one becomes a wildcard ("Ys" -> "Ys*",
# which still matches "Ys", "Ys's" and "Ysolde"); duplicates are dropped
function Fix-Keys($keys) {
  $out = New-Object System.Collections.ArrayList
  foreach ($k in @($keys)) { $s = ([string]$k).Trim(); if ($s.Length -gt 0 -and $s.Length -lt 3) { $s = $s + '*' }; if ($s.Length -ge 3 -and -not ($out -contains $s)) { [void]$out.Add($s) } }
  return ,@($out)
}

foreach ($girl in 'Mira', 'Lys', 'Seren', 'Kaori', 'Ys') {
  $src = Join-Path $dir "$($girl)_lorebook.json"
  if (-not (Test-Path $src)) { Write-Output "skipped $girl (no $src)"; continue }
  $book = Get-Content $src -Raw -Encoding UTF8 | ConvertFrom-Json
  $name = Cut ([string]$book.name) 25
  $desc = Cut ([string]$book.description) 100
  $entries = @($book.entries | Select-Object -First 5000)

  # SillyTavern World Info
  $st = [ordered]@{}
  $i = 0
  foreach ($e in $entries) {
    $st["$i"] = [ordered]@{
      uid = $i; key = (Fix-Keys $e.keywords); keysecondary = @()
      comment = [string]$e.name; content = (Cut ([string]$e.content) 2000)
      constant = $false; vectorized = $false; selective = $true; selectiveLogic = 0; addMemo = $true
      order = 100; position = 0; disable = $false; excludeRecursion = $false; preventRecursion = $false
      delayUntilRecursion = $false; probability = 100; useProbability = $true; depth = 4
      group = ''; groupOverride = $false; groupWeight = 100; scanDepth = $null; caseSensitive = $null
      matchWholeWords = $null; useGroupScoring = $null; automationId = ''; role = $null
      sticky = 0; cooldown = 0; delay = 0; displayIndex = $i
    }
    $i++
  }
  $stJson = [ordered]@{ name = $name; description = $desc; entries = $st } | ConvertTo-Json -Depth 10
  [IO.File]::WriteAllText((Join-Path $dir "$($girl)_lore_ST.json"), $stJson, $enc)

  # Character Book V2 (Chub)
  $v2 = @()
  $i = 0
  foreach ($e in $entries) {
    $v2 += [ordered]@{
      id = $i; keys = (Fix-Keys $e.keywords); secondary_keys = @()
      name = [string]$e.name; comment = [string]$e.name; content = (Cut ([string]$e.content) 2000)
      enabled = $true; constant = $false; selective = $false; case_sensitive = $false
      insertion_order = 100; priority = 10; position = 'before_char'; extensions = @{}
    }
    $i++
  }
  $v2Json = [ordered]@{ name = $name; description = $desc; scan_depth = 4; token_budget = 800
    recursive_scanning = $false; extensions = @{}; entries = $v2 } | ConvertTo-Json -Depth 10
  [IO.File]::WriteAllText((Join-Path $dir "$($girl)_lore_V2.json"), $v2Json, $enc)
  Write-Output ("{0}: {1} entries -> {0}_lore_ST.json, {0}_lore_V2.json (name '{2}')" -f $girl, $entries.Count, $name)
}
