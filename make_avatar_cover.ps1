# Builds a 1216x832 book cover from a bot's profile picture: blurred dark backdrop, framed portrait, title + subtitle.
# Run: powershell -ExecutionPolicy Bypass -File make_avatar_cover.ps1 -Avatar art\avatars\X.png -Title "..." -Sub "..." -Out art\cover_X.jpg
param([Parameter(Mandatory)][string]$Avatar,[Parameter(Mandatory)][string]$Title,[string]$Sub='',[Parameter(Mandatory)][string]$Out)
Add-Type -AssemblyName System.Drawing
$W=1216; $H=832
$src=[System.Drawing.Image]::FromFile((Resolve-Path $Avatar))
$bmp=New-Object System.Drawing.Bitmap $W,$H; $g=[System.Drawing.Graphics]::FromImage($bmp)
$g.InterpolationMode='HighQualityBicubic'; $g.SmoothingMode='AntiAlias'; $g.TextRenderingHint='AntiAliasGridFit'
# blurred backdrop: draw tiny, then scale up
$s=[Math]::Max($W/$src.Width,$H/$src.Height); $tw=[int]($src.Width*$s); $th=[int]($src.Height*$s)
$small=New-Object System.Drawing.Bitmap 40,([int](40*$th/$tw)); $gs=[System.Drawing.Graphics]::FromImage($small); $gs.InterpolationMode='HighQualityBilinear'; $gs.DrawImage($src,0,0,$small.Width,$small.Height); $gs.Dispose()
$g.DrawImage($small,[int](($W-$tw)/2),[int](($H-$th)/2),$tw,$th)
$g.FillRectangle((New-Object System.Drawing.SolidBrush ([System.Drawing.Color]::FromArgb(140,0,0,0))),0,0,$W,$H)
# framed portrait
$fh=$H-150; $fw=[int]($src.Width*$fh/$src.Height); $fx=[int](($W-$fw)/2); $fy=24
$g.FillRectangle((New-Object System.Drawing.SolidBrush ([System.Drawing.Color]::FromArgb(110,0,0,0))),$fx+10,$fy+12,$fw,$fh)
$g.DrawImage($src,$fx,$fy,$fw,$fh)
$g.DrawRectangle((New-Object System.Drawing.Pen ([System.Drawing.Color]::FromArgb(170,255,215,160)),3),$fx,$fy,$fw,$fh)
# text
$sf=New-Object System.Drawing.StringFormat; $sf.Alignment='Center'
$f1=New-Object System.Drawing.Font 'Georgia',34,([System.Drawing.FontStyle]::Bold)
$f2=New-Object System.Drawing.Font 'Georgia',17,([System.Drawing.FontStyle]::Italic)
$sh=New-Object System.Drawing.SolidBrush ([System.Drawing.Color]::FromArgb(200,0,0,0))
$g.DrawString($Title,$f1,$sh,(New-Object System.Drawing.RectangleF 3,($H-118),$W,60),$sf)
$g.DrawString($Title,$f1,[System.Drawing.Brushes]::White,(New-Object System.Drawing.RectangleF 0,($H-121),$W,60),$sf)
if($Sub){ $g.DrawString($Sub,$f2,(New-Object System.Drawing.SolidBrush ([System.Drawing.Color]::FromArgb(240,255,225,190))),(New-Object System.Drawing.RectangleF 0,($H-58),$W,40),$sf) }
$enc=[System.Drawing.Imaging.ImageCodecInfo]::GetImageEncoders() | Where-Object MimeType -eq 'image/jpeg'
$ep=New-Object System.Drawing.Imaging.EncoderParameters 1; $ep.Param[0]=[System.Drawing.Imaging.EncoderParameter]::new([System.Drawing.Imaging.Encoder]::Quality,[long]92)
$bmp.Save([IO.Path]::GetFullPath((Join-Path (Get-Location) $Out)),$enc,$ep); $g.Dispose(); $bmp.Dispose(); $src.Dispose(); "saved $Out"
