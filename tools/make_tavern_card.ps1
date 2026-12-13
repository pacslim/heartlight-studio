# Makes a SillyTavern-compatible character card PNG (chara_card_v2 in a tEXt "chara" chunk + chara_card_v3 in "ccv3").
# Works in SillyTavern, Ginger, Chub, Agnai, RisuAI and the card importers on SpicyChat / AfterHours / Tipsy (JSON import).
# Usage: powershell -ExecutionPolicy Bypass -File tools\make_tavern_card.ps1 -Card clones\x.json -Out cards\x.png
# Card JSON (our clone format): name, title, greeting, personality, scenario, example, creator_notes, tags[], avatar, lorebook (ST world-info JSON, optional), alt_greetings[] (optional)
# Also writes <Out>.json (the plain V2 card) next to the PNG. Existing outputs are kept as *_previous.* (one version back).
param([Parameter(Mandatory)][string]$Card, [Parameter(Mandatory)][string]$Out, [string]$Creator = 'PacSlim', [int]$MaxSide = 1024, [switch]$WithV3)
$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName PresentationCore, WindowsBase

$c = Get-Content $Card -Raw -Encoding UTF8 | ConvertFrom-Json

# --- lorebook -> character_book ---
$book = $null
if ($c.lorebook -and (Test-Path $c.lorebook)) {
  $lb = Get-Content $c.lorebook -Raw -Encoding UTF8 | ConvertFrom-Json
  $entries = @(); $i = 0
  foreach ($p in $lb.entries.PSObject.Properties) {
    $e = $p.Value
    $entries += [ordered]@{ keys = @($e.key); secondary_keys = @($e.keysecondary); content = $e.content; enabled = (-not $e.disable)
      insertion_order = [int]$e.order; case_sensitive = $false; name = $e.comment; priority = 10; id = $i; comment = $e.comment
      selective = [bool]$e.selective; constant = [bool]$e.constant; position = 'before_char'; extensions = @{} }
    $i++
  }
  $book = [ordered]@{ name = $(if ($c.lorebook_name) { $c.lorebook_name } else { "$($c.name) lore" }); description = $lb.description
    scan_depth = 4; token_budget = 1024; recursive_scanning = $false; extensions = @{}; entries = $entries }
}

$data = [ordered]@{
  name = $c.name; description = $c.personality; personality = ''; scenario = $c.scenario
  first_mes = $c.greeting; mes_example = $(if ($c.example) { if ($c.example.TrimStart().StartsWith('<START>')) { $c.example } else { "<START>`n" + $c.example } } else { '' })
  creator_notes = (($(if ($c.title) { $c.title + "`n`n" } else { '' })) + $c.creator_notes)
  system_prompt = ''; post_history_instructions = ''; alternate_greetings = @($c.alt_greetings | Where-Object { $_ })
  tags = @($c.tags); creator = $Creator; character_version = '1.0'
  extensions = [ordered]@{ title = $c.title; source = $c.source }
}
if ($book) { $data.character_book = $book }
$v2 = [ordered]@{ spec = 'chara_card_v2'; spec_version = '2.0'; data = $data }
$v3data = [ordered]@{}; foreach ($k in $data.Keys) { $v3data[$k] = $data[$k] }
$v3data.group_only_greetings = @(); $v3data.assets = @(@{ type = 'icon'; uri = 'ccdefault:'; name = 'main'; ext = 'png' })
$v3 = [ordered]@{ spec = 'chara_card_v3'; spec_version = '3.0'; data = $v3data }
$v2json = $v2 | ConvertTo-Json -Depth 12 -Compress
$v3json = $v3 | ConvertTo-Json -Depth 12 -Compress

# --- image -> PNG bytes (WIC decodes webp/jpg/png) ---
$fs = [IO.File]::OpenRead((Resolve-Path $c.avatar))
$dec = [System.Windows.Media.Imaging.BitmapDecoder]::Create($fs, 'None', 'OnLoad'); $frame = $dec.Frames[0]; $fs.Close()
$scale = [Math]::Min(1.0, $MaxSide / [Math]::Max($frame.PixelWidth, $frame.PixelHeight))
if ($scale -lt 1.0) { $frame = New-Object System.Windows.Media.Imaging.TransformedBitmap($frame, (New-Object System.Windows.Media.ScaleTransform($scale, $scale))) }
$enc = New-Object System.Windows.Media.Imaging.PngBitmapEncoder; $enc.Frames.Add([System.Windows.Media.Imaging.BitmapFrame]::Create($frame))
$ms = New-Object IO.MemoryStream; $enc.Save($ms); $png = $ms.ToArray()

# --- CRC32 + tEXt chunks ---
if (-not ('PngCrc' -as [type])) { Add-Type -TypeDefinition @'
public static class PngCrc { static uint[] t; public static uint Crc(byte[] b) { if (t == null) { t = new uint[256]; for (uint n = 0; n < 256; n++) { uint c = n; for (int k = 0; k < 8; k++) c = (c & 1) != 0 ? 0xEDB88320u ^ (c >> 1) : c >> 1; t[n] = c; } } uint crc = 0xFFFFFFFFu; foreach (byte x in b) crc = t[(crc ^ x) & 0xFF] ^ (crc >> 8); return crc ^ 0xFFFFFFFFu; } }
'@ }
function Get-Crc([byte[]]$b) { return [PngCrc]::Crc($b) }
function New-TextChunk([string]$key, [string]$json) {
  $payload = [Text.Encoding]::ASCII.GetBytes($key) + [byte[]]@(0) + [Text.Encoding]::ASCII.GetBytes([Convert]::ToBase64String([Text.Encoding]::UTF8.GetBytes($json)))
  $type = [Text.Encoding]::ASCII.GetBytes('tEXt'); $len = [BitConverter]::GetBytes([uint32]$payload.Length); [Array]::Reverse($len)
  $crc = [BitConverter]::GetBytes((Get-Crc ($type + $payload))); [Array]::Reverse($crc)
  return [byte[]]($len + $type + $payload + $crc)
}
$iend = $png.Length - 12
$outBytes = [byte[]]($png[0..($iend - 1)] + (New-TextChunk 'chara' $v2json) + $(if ($WithV3) { New-TextChunk 'ccv3' $v3json } else { [byte[]]@() }) + $png[$iend..($png.Length - 1)])

New-Item -ItemType Directory -Force (Split-Path $Out) | Out-Null
foreach ($f in @($Out, ($Out -replace '\.png$', '.json'))) { if (Test-Path $f) { Copy-Item $f ($f -replace '(\.\w+)$', '_previous$1') -Force } }
[IO.File]::WriteAllBytes($Out, $outBytes)
[IO.File]::WriteAllText(($Out -replace '\.png$', '.json'), ($v2 | ConvertTo-Json -Depth 12), (New-Object Text.UTF8Encoding($false)))
"OK $Out  ($([Math]::Round($outBytes.Length/1KB)) KB, lore entries: $(if ($book) { $book.entries.Count } else { 0 }))"

