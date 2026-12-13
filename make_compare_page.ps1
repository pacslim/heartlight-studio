# Builds art/compare.html: every generated picture of each lead, slot by slot (portrait, Night-in,
# Spicy avatar), side by side, so the user can pick the best one. Picks are kept in the browser and
# can be copied as a list. New AI Horde alternates (art/alternates/<girl>_<slot>_altN.webp) show up
# automatically when the page is rebuilt.
# Run: powershell -ExecutionPolicy Bypass -File make_compare_page.ps1
$ErrorActionPreference = 'Stop'
$root = $PSScriptRoot
$art = Join-Path $root 'art'
$names = [ordered]@{ mira = 'Mira Solenne'; lys = 'Lys Aurel'; seren = 'Seren Aldwyn'; kaori = 'Kaori Vell'; ys = 'Ys Brann' }
# my check notes per alternate (art/alternates/notes.json), shown on the card; rejected ones live in art/alternates/rejected
$notesFile = Join-Path $art 'alternates\notes.json'
$script:notes = if (Test-Path $notesFile) { Get-Content $notesFile -Raw -Encoding UTF8 | ConvertFrom-Json } else { $null }
$slotNames = [ordered]@{ portrait = 'Portrait (everyday)'; nightin = 'Night-in'; spicy = 'Spicy avatar (SpicyChat)' }

# candidates: path relative to the project root, a short label, and whether it is the one in use now
function C($path, $label, [bool]$inUse = $false) { if (Test-Path (Join-Path $root $path)) { [pscustomobject]@{ path = $path; label = $label; inUse = $inUse } } }
function Slot($g, $s) {
  $list = @()
  switch ($s) {
    'portrait' {
      $list += C "art/${g}_portrait_hires.webp" 'Original portrait' $true
      $list += C "art/characters/${g}_portrait.webp" 'Original portrait' $true
      if ($g -eq 'kaori') { $list += C 'art/characters/kaori_portrait_long.webp' 'Long hair'; $list += C 'art/characters/kaori_portrait_bob_old.webp' 'Old: bob haircut' }
    }
    'nightin' {
      $list += C "art/nightin_avatars/$g.png" 'Night-in card picture' $true
      $list += C "art/${g}_nightin_hires.webp" 'Night-in v1'
      foreach ($v in 2..7) { $list += C "art/${g}_nightin_v${v}_hires.webp" "Night-in v$v" }
      $list += C "art/characters/${g}_nightin.webp" 'Night-in original'
    }
    'spicy' {
      $list += C "art/flirty_avatars/${g}_flirty.png" 'Spicy avatar now on SpicyChat' $true
      if ($g -eq 'ys') { $list += C 'art/flirty_avatars/ys_flirty_black_old.png' 'Old: black outfit' }
      $list += C "_versions/previous/cards_spicy/$($names[$g]) (Spicy).png" 'Old Spicy card (512)'
    }
  }
  $alts = Get-ChildItem (Join-Path $art 'alternates') -Filter "${g}_${s}_alt*.webp" -ErrorAction SilentlyContinue | Sort-Object Name
  foreach ($a in $alts) {
    $label = "New AI Horde alternate " + ($a.BaseName -replace '.*_alt', '#')
    if ($script:notes -and $script:notes.PSObject.Properties[$a.Name]) { $label += ' (note: ' + $script:notes.($a.Name) + ')' }
    $list += C "art/alternates/$($a.Name)" $label
  }
  # drop byte-identical copies
  $seen = @{}; $out = @()
  foreach ($c in $list) { $h = (Get-FileHash (Join-Path $root $c.path) -Algorithm MD5).Hash; if (-not $seen.ContainsKey($h)) { $seen[$h] = 1; $out += $c } }
  return , $out
}
function Esc([string]$s) { [Net.WebUtility]::HtmlEncode($s) }

$sections = New-Object Text.StringBuilder
$total = 0
foreach ($g in $names.Keys) {
  [void]$sections.Append("<section class='girl'><h2>$(Esc $names[$g])</h2>")
  foreach ($s in $slotNames.Keys) {
    $cands = Slot $g $s
    if ($cands.Count -eq 0) { continue }
    $slotId = "$g-$s"
    [void]$sections.Append("<div class='slot'><h3>$(Esc $slotNames[$s]) <span class='count'>$($cands.Count) to choose from</span></h3><div class='grid'>")
    $i = 0
    foreach ($c in $cands) {
      $i++; $total++
      $src = '../' + $c.path.Replace('\', '/') -replace ' ', '%20'
      $badge = if ($c.inUse) { "<span class='badge'>in use</span>" } else { '' }
      [void]$sections.Append(@"
<label class='card'>
  <input type='radio' name='$slotId' value='$(Esc $c.path)' data-slot='$slotId'>
  <a href='$src' target='_blank' title='Open full size'><img src='$src' loading='lazy' alt='$(Esc $names[$g]) $(Esc $slotNames[$s]) option $i'></a>
  <span class='meta'><b>#$i</b> $(Esc $c.label) $badge</span>
  <span class='file'>$(Esc $c.path)</span>
  <span class='pick'>Pick this one</span>
</label>
"@)
    }
    [void]$sections.Append('</div></div>')
  }
  [void]$sections.Append('</section>')
}

$html = @"
<!doctype html>
<html lang='en'><head><meta charset='utf-8'><meta name='viewport' content='width=device-width, initial-scale=1'>
<title>Heartlight Picture Picker</title>
<style>
:root { --bg:#f6f3ee; --card:#fff; --ink:#2a2530; --muted:#6d6577; --line:#e2dbd2; --accent:#b0457a; --pick:#fbe6f0; }
@media (prefers-color-scheme: dark) { :root:not([data-theme='light']) { --bg:#17151b; --card:#221f28; --ink:#eee9f2; --muted:#a59cb0; --line:#38323f; --accent:#e27aae; --pick:#3a2433; } }
:root[data-theme='dark'] { --bg:#17151b; --card:#221f28; --ink:#eee9f2; --muted:#a59cb0; --line:#38323f; --accent:#e27aae; --pick:#3a2433; }
* { box-sizing:border-box } body { margin:0; background:var(--bg); color:var(--ink); font:15px/1.45 system-ui, sans-serif; }
header { position:sticky; top:0; z-index:2; background:var(--bg); border-bottom:1px solid var(--line); padding:12px 16px; display:flex; flex-wrap:wrap; gap:8px 16px; align-items:center; }
header h1 { font-size:18px; margin:0 } header p { margin:0; color:var(--muted); flex:1 1 300px }
button { background:var(--accent); color:#fff; border:0; border-radius:8px; padding:8px 14px; font-weight:600; cursor:pointer }
button.ghost { background:transparent; color:var(--accent); border:1px solid var(--accent) }
main { padding:8px 16px 48px; max-width:1500px; margin:0 auto }
.girl h2 { margin:28px 0 4px; font-size:22px } .slot h3 { margin:16px 0 8px; font-size:16px } .count { color:var(--muted); font-weight:400; font-size:13px }
.grid { display:grid; grid-template-columns:repeat(auto-fill, minmax(190px, 1fr)); gap:12px }
.card { background:var(--card); border:2px solid var(--line); border-radius:12px; overflow:hidden; display:flex; flex-direction:column; cursor:pointer }
.card input { position:absolute; opacity:0 } .card img { width:100%; aspect-ratio:3/4; object-fit:cover; object-position:top; display:block; background:var(--line) }
.card .meta { padding:8px 10px 0; font-size:13px } .card .file { padding:2px 10px; font-size:11px; color:var(--muted); word-break:break-all }
.card .pick { margin:8px 10px 10px; text-align:center; border:1px solid var(--line); border-radius:6px; padding:4px; font-size:13px; color:var(--muted) }
.card:has(input:checked) { border-color:var(--accent); background:var(--pick) } .card:has(input:checked) .pick { background:var(--accent); color:#fff; border-color:var(--accent) }
.card:has(input:checked) .pick::before { content:'✓ ' } .badge { background:var(--line); border-radius:4px; padding:0 5px; font-size:11px }
#out { width:100%; min-height:90px; margin-top:8px; display:none; background:var(--card); color:var(--ink); border:1px solid var(--line); border-radius:8px; padding:8px; font:12px monospace }
</style></head><body>
<header><h1>Heartlight Picture Picker</h1><p>$total pictures of the five leads. Click a picture to see it full size; click <b>Pick this one</b> for the best in each row. Your picks stay in this browser. Then press <b>Copy my picks</b> and paste them in the chat.</p>
<button id='copy'>Copy my picks</button><button class='ghost' id='clear'>Clear picks</button><textarea id='out' readonly></textarea></header>
<main>$($sections.ToString())</main>
<script>
const KEY='heartlight-picks';
function load(){ try { return JSON.parse(localStorage.getItem(KEY)||'{}') } catch(e){ return {} } }
function save(p){ try { localStorage.setItem(KEY, JSON.stringify(p)) } catch(e){} }
const picks=load();
document.querySelectorAll('input[type=radio]').forEach(r=>{ if(picks[r.dataset.slot]===r.value) r.checked=true;
  r.addEventListener('change',()=>{ picks[r.dataset.slot]=r.value; save(picks); }); });
document.querySelectorAll('.card a').forEach(a=>a.addEventListener('click',e=>e.stopPropagation()));
document.getElementById('copy').addEventListener('click',async()=>{
  const lines=Object.keys(picks).sort().map(k=>k+': '+picks[k]); const text='My Heartlight picture picks:\n'+(lines.join('\n')||'(none yet)');
  const out=document.getElementById('out'); out.value=text; out.style.display='block';
  try { await navigator.clipboard.writeText(text); document.getElementById('copy').textContent='Copied!'; } catch(e){ out.select(); }
});
document.getElementById('clear').addEventListener('click',()=>{ for(const k in picks) delete picks[k]; save(picks); document.querySelectorAll('input[type=radio]').forEach(r=>r.checked=false); });
</script></body></html>
"@
$out = Join-Path $art 'compare.html'
if (Test-Path $out) { Copy-Item $out (Join-Path $art 'compare_previous.html') -Force }
[IO.File]::WriteAllText($out, $html, (New-Object Text.UTF8Encoding($false)))
Write-Output "art/compare.html: $total pictures"
