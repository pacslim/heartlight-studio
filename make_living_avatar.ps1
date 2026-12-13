# Turns a still avatar into a looping "living" GIF: neon breathing, a scanline sweep and one glitch flicker.
# Run: powershell -ExecutionPolicy Bypass -File make_living_avatar.ps1 -In art\x.jpg -Out art\x_live.gif [-Width 512] [-Frames 12] [-DelayCs 9]
param([Parameter(Mandatory)][string]$In,[Parameter(Mandatory)][string]$Out,[int]$Width=512,[int]$Frames=12,[int]$DelayCs=9)
Add-Type -AssemblyName System.Drawing
$src=[System.Drawing.Image]::FromFile((Resolve-Path $In))
$W=$Width; $H=[int]($src.Height*$W/$src.Width)
$base=New-Object System.Drawing.Bitmap $W,$H
$g=[System.Drawing.Graphics]::FromImage($base); $g.InterpolationMode='HighQualityBicubic'; $g.DrawImage($src,0,0,$W,$H); $g.Dispose(); $src.Dispose()
$list=New-Object System.Collections.Generic.List[System.Drawing.Bitmap]
for($i=0;$i -lt $Frames;$i++){
  $f=New-Object System.Drawing.Bitmap $W,$H
  $g=[System.Drawing.Graphics]::FromImage($f); $g.DrawImage($base,0,0,$W,$H)
  $phase=[Math]::Sin(2*[Math]::PI*$i/$Frames)
  # neon breathing: alternate magenta/cyan tint
  $a=[int](18+14*$phase); if($a -lt 0){$a=0}
  $tint= if($phase -ge 0){[System.Drawing.Color]::FromArgb($a,255,40,200)}else{[System.Drawing.Color]::FromArgb([int](18-14*$phase),40,230,255)}
  $g.FillRectangle((New-Object System.Drawing.SolidBrush $tint),0,0,$W,$H)
  # scanline sweep
  $y=[int](($H+80)*$i/$Frames)-40
  $lg=New-Object System.Drawing.Drawing2D.LinearGradientBrush((New-Object System.Drawing.Rectangle 0,($y-20),$W,40),[System.Drawing.Color]::FromArgb(0,120,255,255),[System.Drawing.Color]::FromArgb(70,160,255,255),[System.Drawing.Drawing2D.LinearGradientMode]::Vertical)
  $g.FillRectangle($lg,0,$y-20,$W,20); $lg.Dispose()
  # faint static scanlines
  $pen=New-Object System.Drawing.Pen ([System.Drawing.Color]::FromArgb(14,0,0,0)),1
  for($sy=($i%3);$sy -lt $H;$sy+=3){ $g.DrawLine($pen,0,$sy,$W,$sy) }
  # one glitch frame: shifted slices
  if($i -eq [int]($Frames*0.7)){
    foreach($band in @(@(0.30,0.04,9),@(0.55,0.03,-7),@(0.78,0.025,6))){
      $by=[int]($H*$band[0]); $bh=[int]($H*$band[1])
      $slice=$base.Clone((New-Object System.Drawing.Rectangle 0,$by,$W,$bh),$base.PixelFormat)
      $g.DrawImage($slice,[int]$band[2],$by); $slice.Dispose()
      $g.FillRectangle((New-Object System.Drawing.SolidBrush ([System.Drawing.Color]::FromArgb(40,255,0,180))),0,$by,$W,2)
    }
  }
  $g.Dispose(); $list.Add($f)
}
# GIF with per-frame delay + infinite loop via GDI+ property items
$enc=[System.Drawing.Imaging.ImageCodecInfo]::GetImageEncoders() | Where-Object MimeType -eq 'image/gif'
$first=$list[0]
$pi=[System.Runtime.Serialization.FormatterServices]::GetUninitializedObject([System.Drawing.Imaging.PropertyItem])
$delays=New-Object byte[] (4*$Frames); for($i=0;$i -lt $Frames;$i++){ [BitConverter]::GetBytes([int]$DelayCs).CopyTo($delays,4*$i) }
$pi.Id=0x5100; $pi.Type=4; $pi.Len=$delays.Length; $pi.Value=$delays; $first.SetPropertyItem($pi)
$pl=[System.Runtime.Serialization.FormatterServices]::GetUninitializedObject([System.Drawing.Imaging.PropertyItem])
$pl.Id=0x5101; $pl.Type=3; $pl.Len=2; $pl.Value=[byte[]](0,0); $first.SetPropertyItem($pl)
$ep=New-Object System.Drawing.Imaging.EncoderParameters 1
$ep.Param[0]=[System.Drawing.Imaging.EncoderParameter]::new([System.Drawing.Imaging.Encoder]::SaveFlag,[long][System.Drawing.Imaging.EncoderValue]::MultiFrame)
$outPath=[IO.Path]::GetFullPath((Join-Path (Get-Location) $Out))
$first.Save($outPath,$enc,$ep)
$ep.Param[0]=[System.Drawing.Imaging.EncoderParameter]::new([System.Drawing.Imaging.Encoder]::SaveFlag,[long][System.Drawing.Imaging.EncoderValue]::FrameDimensionTime)
for($i=1;$i -lt $Frames;$i++){ $first.SaveAdd($list[$i],$ep) }
$ep.Param[0]=[System.Drawing.Imaging.EncoderParameter]::new([System.Drawing.Imaging.Encoder]::SaveFlag,[long][System.Drawing.Imaging.EncoderValue]::Flush)
$first.SaveAdd($ep)
foreach($f in $list){$f.Dispose()}; $base.Dispose()
"saved $Out ($([math]::Round((Get-Item $outPath).Length/1MB,2)) MB, $Frames frames, ${W}x$H)"
