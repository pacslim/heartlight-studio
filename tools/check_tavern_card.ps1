# Checks a Tavern card PNG: valid PNG chunks + CRCs, decodes the "chara" (V2) and "ccv3" (V3) cards and prints a summary.
param([Parameter(Mandatory)][string]$Png)
$ErrorActionPreference = 'Stop'
if (-not ('PngCrc' -as [type])) { Add-Type -TypeDefinition @'
public static class PngCrc { static uint[] t; public static uint Crc(byte[] b) { if (t == null) { t = new uint[256]; for (uint n = 0; n < 256; n++) { uint c = n; for (int k = 0; k < 8; k++) c = (c & 1) != 0 ? 0xEDB88320u ^ (c >> 1) : c >> 1; t[n] = c; } } uint crc = 0xFFFFFFFFu; foreach (byte x in b) crc = t[(crc ^ x) & 0xFF] ^ (crc >> 8); return crc ^ 0xFFFFFFFFu; } }
'@ }
$b = [IO.File]::ReadAllBytes((Resolve-Path $Png))
$sig = ($b[0..7] | ForEach-Object { $_.ToString('X2') }) -join ''
if ($sig -ne '89504E470D0A1A0A') { throw "not a PNG ($sig)" }
$pos = 8; $chunks = @(); $bad = 0
while ($pos -lt $b.Length) {
  $lenB = $b[$pos..($pos+3)]; [Array]::Reverse($lenB); $len = [BitConverter]::ToUInt32($lenB, 0)
  $type = [Text.Encoding]::ASCII.GetString($b, $pos+4, 4)
  $body = if ($len -gt 0) { [byte[]]$b[($pos+8)..($pos+7+$len)] } else { [byte[]]@() }
  $crcB = $b[($pos+8+$len)..($pos+11+$len)]; [Array]::Reverse($crcB); $crc = [BitConverter]::ToUInt32($crcB, 0)
  $calc = [PngCrc]::Crc([byte[]]([Text.Encoding]::ASCII.GetBytes($type) + $body)); if ($calc -ne $crc) { $bad++ }
  if ($type -eq 'tEXt') { $z = [Array]::IndexOf($body, [byte]0); $key = [Text.Encoding]::ASCII.GetString($body, 0, $z)
    $json = [Text.Encoding]::UTF8.GetString([Convert]::FromBase64String([Text.Encoding]::ASCII.GetString($body, $z+1, $body.Length-$z-1)))
    $o = $json | ConvertFrom-Json
    "  $key -> $($o.spec) $($o.spec_version) | name=$($o.data.name) | first_mes=$($o.data.first_mes.Length) chars | description=$($o.data.description.Length) chars | tags=$(@($o.data.tags).Count) | lore=$(if ($o.data.character_book) { @($o.data.character_book.entries).Count } else { 0 })" }
  $chunks += $type; $pos += 12 + $len
  if ($type -eq 'IEND') { break }
}
"$Png : chunks=$($chunks -join ',') crc_errors=$bad"
