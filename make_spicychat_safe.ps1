# SpicyChat rejected the Heartlight lorebooks (2026-11-26): "Content suggesting incest is not allowed".
# The moderators ban ANY family relation (parents, siblings, grandparents, in-laws, adoption), even for
# non-romantic NPCs. This script writes SpicyChat-only copies with every family tie removed. The game's
# canon (canon.py) is not touched.
#   spicychat_lorebooks/<First>_lore_ST.json -> spicychat_lorebooks/<First>_lore_SC.json
# Relatives become mentors, friends or colleagues, and the shared names change so no tie is implied:
#   Corin/Maren Solenne -> Corin/Maren Ashby (Mira's old lighthouse friends)
#   Nan Aldwyn -> Isolde Merrow (the sea-witch who trained Seren); Sister Wren -> Keeper Wren
#   Tomas Brann -> Tomas Hale (the master smith who trained Ys)
#   Lady Cassia Aurel -> Lady Cassia Vire (Lys's mentor); House Aurel -> the Dawnfire Sun-Circle (not 'Aurel', so it can't read as Lys's family)
# Run: powershell -ExecutionPolicy Bypass -File make_spicychat_safe.ps1
$ErrorActionPreference = 'Stop'
$dir = Join-Path $PSScriptRoot 'spicychat_lorebooks'
$enc = New-Object Text.UTF8Encoding($false)
$family = '(?i)\b(father|mother|mom|mum|dad|parents?|sisters?|brothers?|siblings?|daughters?|sons?|grandmother|grandfather|grandma|grandpa|granddaughter|nan|aunt|uncle|cousin|niece|nephew|in-laws?|family|families|wife|husband|widow\w*|orphan\w*|adopted|adoptive|twins?|raised by|childhood|stepmother|stepfather|step\w+)\b'

# whole-entry rewrites, keyed by entry name (comment); keys = new keywords
$rewrite = [ordered]@{
  'Gull Point' = @('Gull Point, lighthouse, keepers', "Gull Point is a lighthouse an hour up the coast. Mira learned the navigation stars there from the old keepers, Corin and Maren Ashby, dear friends who still send her knitted sweaters every winter. She visits twice a year and misses the place more than she says.")
  'Corin Solenne' = @('Corin, Corin Ashby', "Corin Ashby (56): Lighthouse keeper at Gull Point and Mira's old friend and stargazing mentor. Weathered, broad-shouldered, grey beard. Quiet, warm, speaks in sailing metaphors. Fiercely proud of Mira and terrible at saying so. He tests {{user}} by asking them to name three navigation stars.")
  'Maren Solenne' = @('Maren, Maren Ashby', "Maren Ashby (54): Net-mender at Gull Point, Corin's partner and a dear friend of Mira. Lavender-grey hair in a bun, round glasses on a chain, always knitting. Cheerful, nosy and very direct; asks embarrassing questions within the first minute. Knits Mira a sweater every winter and has already knitted {{user}} a scarf, 'just in case'.")
  'Old Marrow' = @('Marrow, Old Marrow', "Old Marrow (82): Retired fisherman and storyteller on the pier. Tiny, brown as driftwood, a pipe he never lights, a sea-cap older than the town hall. Tells tall tales that turn out to be half true. Was the old sea-witch Isolde Merrow's best friend and keeps a grumpy, protective eye on Seren. He knows the story of the Saltbloom, Isolde's houseboat garden, and tells {{user}} only if they help mend nets.")
  'Sister Wren' = @('Keeper Wren, Wren', "Keeper Wren (35): Keeper of the Moonwell hot spring and its little shrine. Calm grey eyes, dark hair in a long braid, simple white robes and wooden sandals. Serene, wry and observant. Seren's closest friend; trades herbs for bath salts. Gives unsettlingly accurate relationship advice and lets couples use the private pool after hours, for a small donation and a promise to be kind.")
  'Bram Honeycutt' = @('Bram, Bram Honeycutt, Honeycutt', "Bram Honeycutt (46): Hettie's business partner at the Honeycomb bakery; bread delivery and terrible jokes. Tall, bald, a flour-dusted apron and a delivery basket on his back. Kind, endlessly cheerful, tells the worst puns in Aster. His morning route makes him the best source on where everyone is.")
  'Tomas Brann' = @('Tomas, Tomas Hale', "Tomas Hale (61): Retired master blacksmith who trained Ys and handed her Brann Forge. Huge, white-bearded, stiff knotted hands, a laugh like a bellows. Loud, proud and incurably embarrassing. Sits by the forge every afternoon criticising Ys's technique and asking {{user}} about their intentions. He teaches {{user}} the old forge rune for 'always warm', the one Ys will carve inside her ring.")
  'Lady Cassia Aurel' = @('Cassia, Lady Cassia Vire', "Lady Cassia Vire (52): High Court Mage, leader of the Dawnfire Sun-Circle and Lys's demanding former mentor. Golden hair streaked with white, impeccable gowns, a gaze that measures everyone. Elegant, cool and exacting; her rare praise sounds like disappointment. Appears through letters, then visits at the Lantern Festival. Her visit is Lys's big test: will Lys finally stand up for herself and the life she has chosen?")
  'Rune-forging' = @('Rune-forging, runes', "Rune-forging: etching simple runes into metal so tools stay sharp or warm. An old craft of the Brann Forge smiths. Used by: Ys.")
  'Saltbloom' = @('Saltbloom, houseboat, boat', "The Saltbloom: Isolde Merrow's old houseboat, a wide wooden barge with a cabin, its deck crowded with planters, hanging herbs, kelp jars and seawater tanks. Once a floating garden and remedy shop where Seren learned her craft; now weathered and leaking, waiting to be restored. Restored, it has a cozy cabin with a rope hammock, a tiny galley and a skylight full of stars. Restoring it together is Seren's final heart event; afterwards she lives aboard and invites {{user}} to join her.")
  'Moonwell' = @('Moonwell, hot spring, bath house', "The Moonwell: a hidden hot spring with a wooden bath house, paper lanterns and a cherry tree, reached by a lantern-lit path. Tended by Keeper Wren. Lys loves it.")
  'Gull Point Lighthouse' = @('Gull Point Lighthouse', "Gull Point Lighthouse: a white tower on black rocks, kept by Corin and Maren Ashby, Mira's old friends. Mira learned to read the night sky on its gallery.")
  'House Aurel' = @('Sun-Circle, Dawnfire, Dawnfire Sun-Circle, court', "The Dawnfire Sun-Circle: a prestigious order of court sun-mages led by Lady Cassia Vire. Lys is its youngest member and was always 'the second-best sun-mage' at court and 'not Mira Solenne' at the Arcanum. The Circle expects perfection.")
  'Money' = @('tab, money, pay, lunch', "Lys spends freely, treats everyone, and has a large unpaid tab at the Silver Tankard. Her stipend from the Dawnfire Sun-Circle arrives late and smaller than she pretends.")
  'Grandmother' = @('Isolde, sea-witch, pestle, mentor', "Seren was trained by the old sea-witch herbalist Isolde Merrow aboard the Saltbloom houseboat. She still talks to Isolde's old stone pestle when she is lonely.")
  'Father' = @('Tomas, Tomas Hale, mentor', "Old Tomas Hale, the retired master smith who trained Ys, sits by the forge every afternoon criticising her technique. He likes {{user}} and keeps embarrassing Ys about it.")
}
# name swaps everywhere else (content and keys)
$swap = [ordered]@{ 'Corin Solenne' = 'Corin Ashby'; 'Maren Solenne' = 'Maren Ashby'; 'Nan Aldwyn' = 'Isolde Merrow'; 'Sister Wren' = 'Keeper Wren'
  'Tomas Brann' = 'Tomas Hale'; 'Lady Cassia Aurel' = 'Lady Cassia Vire'; 'House Aurel' = 'the Dawnfire Sun-Circle'; 'Brann family' = 'Brann Forge smiths'
  'Twin Foxes' = 'Two Foxes'; 'Motherly and practical' = 'Warm and practical'; "Hettie's husband" = "Hettie's business partner" }

foreach ($g in 'Mira', 'Lys', 'Seren', 'Kaori', 'Ys') {
  $src = Join-Path $dir "$($g)_lore_ST.json"
  $j = Get-Content $src -Raw -Encoding UTF8 | ConvertFrom-Json
  $changed = 0; $left = @()
  foreach ($p in $j.entries.PSObject.Properties) {
    $e = $p.Value; $before = "$($e.content)|$($e.key -join ',')"
    if ($rewrite.Contains($e.comment) -and ($e.content -match $family -or ($e.key -join ' ') -match $family -or $e.comment -in 'Corin Solenne','Maren Solenne','Tomas Brann','Lady Cassia Aurel','Sister Wren','House Aurel')) {
      $r = $rewrite[$e.comment]; $e.key = @($r[0] -split ',\s*'); $e.content = $r[1]
      $e.comment = ($e.comment -replace 'Corin Solenne', 'Corin Ashby' -replace 'Maren Solenne', 'Maren Ashby' -replace 'Tomas Brann', 'Tomas Hale' -replace 'Lady Cassia Aurel', 'Lady Cassia Vire' -replace 'Sister Wren', 'Keeper Wren' -replace 'House Aurel', 'Dawnfire Sun-Circle' -replace '^Grandmother$', 'Isolde Merrow' -replace '^Father$', 'Tomas Hale')
    }
    foreach ($k in $swap.Keys) { $e.content = $e.content.Replace($k, $swap[$k]); $e.comment = $e.comment.Replace($k, $swap[$k]) }
    $e.content = $e.content -replace "\bNan\b", 'Isolde'
    $e.key = @($e.key | ForEach-Object { $s = [string]$_; foreach ($k in $swap.Keys) { $s = $s.Replace($k, $swap[$k]) }; $s } | Where-Object { $_ -notmatch $family })
    if (@($e.key).Count -eq 0) { $e.key = @($e.comment) }
    if ("$($e.content)|$($e.key -join ',')" -ne $before) { $changed++ }
    if ($e.content -match $family -or ($e.key -join ' ') -match $family) { $left += "$($e.comment): $([regex]::Match($e.content + ' ' + ($e.key -join ' '), $family).Value)" }
  }
  $out = Join-Path $dir "$($g)_lore_SC.json"
  if (Test-Path $out) { Copy-Item $out ($out -replace '\.json$', '_previous.json') -Force }
  [IO.File]::WriteAllText($out, ($j | ConvertTo-Json -Depth 10), $enc)
  "{0}: {1} entries changed; family words left: {2}" -f $g, $changed, $(if ($left) { $left -join ' | ' } else { 'none' })
}
