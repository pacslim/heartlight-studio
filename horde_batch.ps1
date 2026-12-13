# Sequential AI Horde image queue (PowerShell port of horde_batch.py, for when Python is broken).
# One job at a time, polling every 15 s, a pause between jobs; existing outputs are skipped.
# Usage: powershell -ExecutionPolicy Bypass -File horde_batch.ps1 -Jobs jobs.json -Out art\alternates [-KeyFile path]
# Optional img2img: "source": "path\to\image.png", "denoise": 0.45 (0 = keep, 1 = ignore source). Source should match the target aspect.
# jobs.json: [{"name": "...", "prompt": "positive ### negative", "w": 832, "h": 1216, "nsfw": false, "seed": optional}] ; optional "style": "<Horde style id>" uses that saved style (its model, size, params; prompt fills {p}, "### neg" fills {np})
# The key is read from -KeyFile (default: the game's save folder) and never printed. No key = anonymous (0000000000).
param(
  [Parameter(Mandatory)] [string]$Jobs,
  [Parameter(Mandatory)] [string]$Out,
  [string]$KeyFile = (Join-Path $env:APPDATA 'Godot\app_userdata\Heartlight\horde_key.txt'),
  [int]$PauseSeconds = 20
)
$ErrorActionPreference = 'Stop'
$api = 'https://aihorde.net/api/v2'
$key = if (Test-Path $KeyFile) { (Get-Content $KeyFile -Raw).Trim() } else { '0000000000' }
$headers = @{ apikey = $key; 'Client-Agent' = 'Heartlight:1.0:none' }
New-Item -ItemType Directory -Force $Out | Out-Null
$list = @(Get-Content $Jobs -Raw -Encoding UTF8 | ConvertFrom-Json | ForEach-Object { $_ })
$first = $true
foreach ($job in $list) {
  $dest = Join-Path $Out "$($job.name).webp"
  if (Test-Path $dest) { Write-Output "$($job.name) exists, skipped"; continue }
  if (-not $first) { Start-Sleep -Seconds $PauseSeconds }; $first = $false
  $params = [ordered]@{ sampler_name = 'k_euler_a'; cfg_scale = 6.5; steps = 40; width = [int]$job.w; height = [int]$job.h; n = 1
    karras = $true; clip_skip = 2; hires_fix = $true; post_processing = @('RealESRGAN_x4plus_anime_6B') }
  if ($job.seed) { $params.seed = [string]$job.seed }
  $nsfw = [bool]$job.nsfw
  $body = [ordered]@{ prompt = $job.prompt; params = $params; nsfw = $nsfw; censor_nsfw = (-not $nsfw); models = @('Animagine XL'); r2 = $true } | ConvertTo-Json -Depth 6
  if ($job.style) { $sp = [ordered]@{ n = 1 }; if ($job.seed) { $sp.seed = [string]$job.seed }; $body = [ordered]@{ prompt = $job.prompt; style = [string]$job.style; params = $sp; nsfw = $nsfw; censor_nsfw = (-not $nsfw); r2 = $true } | ConvertTo-Json -Depth 6 }
  if ($job.source) { $b = $body | ConvertFrom-Json; $b | Add-Member source_image ([Convert]::ToBase64String([IO.File]::ReadAllBytes((Resolve-Path $job.source)))); $b | Add-Member source_processing 'img2img'; $dn = 0.5; if ($job.denoise) { $dn = [double]$job.denoise }; $b.params | Add-Member denoising_strength $dn; $body = $b | ConvertTo-Json -Depth 6 }
  try {
    $id = (Invoke-RestMethod -Method Post -Uri "$api/generate/async" -Headers $headers -ContentType 'application/json; charset=utf-8' -Body ([Text.Encoding]::UTF8.GetBytes($body))).id
    $done = $false
    for ($i = 0; $i -lt 100 -and -not $done; $i++) {
      Start-Sleep -Seconds 15
      $c = Invoke-RestMethod -Uri "$api/generate/check/$id" -Headers $headers
      if ($c.done -or $c.faulted -or ($c.is_possible -eq $false)) { $done = $true }
    }
    $s = Invoke-RestMethod -Uri "$api/generate/status/$id" -Headers $headers
    $g = @($s.generations)[0]
    if (-not $g) { Write-Output "$($job.name) FAILED (faulted=$($s.faulted))"; continue }
    if ($g.censored) { Write-Output "$($job.name) CENSORED"; continue }
    Invoke-WebRequest -Uri $g.img -OutFile $dest -UseBasicParsing
    Write-Output "$($job.name) ok seed $($g.seed) worker $($g.worker_name) kudos $($s.kudos)"
  } catch { Write-Output "$($job.name) ERROR $($_.Exception.Message)" }
}
Write-Output 'queue finished'
