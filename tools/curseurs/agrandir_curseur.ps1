Add-Type -AssemblyName System.Drawing

$dir = "C:\Users\Hp\OneDrive\Desktop\sript roblox\arvys_pc\cursors"

$code = @"
using System;
using System.Runtime.InteropServices;
public static class Win32 {
  [DllImport("user32.dll")] public static extern bool DestroyIcon(IntPtr h);
}
"@
Add-Type -TypeDefinition $code | Out-Null

function Save-Cur($bmp, $path, $hotX, $hotY) {
  $h = $bmp.GetHicon()
  try {
    $ico = [System.Drawing.Icon]::FromHandle($h)
    try {
      $ms = New-Object System.IO.MemoryStream
      $ico.Save($ms)
      $bytes = $ms.ToArray()
      $ms.Dispose()
    } finally { $ico.Dispose() }
  } finally { [Win32]::DestroyIcon($h) | Out-Null }
  $bytes[2] = 2; $bytes[3] = 0
  $bytes[10] = ($hotX -band 0xFF); $bytes[11] = (($hotX -shr 8) -band 0xFF)
  $bytes[12] = ($hotY -band 0xFF); $bytes[13] = (($hotY -shr 8) -band 0xFF)
  [System.IO.File]::WriteAllBytes($path, $bytes)
  Write-Host "OK $path ($((Get-Item $path).Length) octets)"
}

function Get-Frame($src, $wantSize) {
  $bytes = [System.IO.File]::ReadAllBytes($src)
  $count = $bytes[4] -bor ($bytes[5] -shl 8)
  for ($k = 0; $k -lt $count; $k++) {
    $e = 6 + $k * 16
    $w = $bytes[$e]; if ($w -eq 0) { $w = 256 }
    if ($w -ne $wantSize) { continue }
    $hx = $bytes[$e+4] -bor ($bytes[$e+5] -shl 8)
    $hy = $bytes[$e+6] -bor ($bytes[$e+7] -shl 8)
    $size = [BitConverter]::ToInt32($bytes, $e+8)
    $off = [BitConverter]::ToInt32($bytes, $e+12)
    $bpp = [BitConverter]::ToUInt16($bytes, $off+14)
    if ($bpp -ne 32) { continue }
    $iw = [BitConverter]::ToInt32($bytes, $off+4)
    $ih = [int]([BitConverter]::ToInt32($bytes, $off+8) / 2)
    $bmp = New-Object System.Drawing.Bitmap $iw, $ih,
      ([System.Drawing.Imaging.PixelFormat]::Format32bppArgb)
    for ($y = 0; $y -lt $ih; $y++) {
      for ($x = 0; $x -lt $iw; $x++) {
        $p = $off + 40 + (($ih - 1 - $y) * $iw + $x) * 4
        $bmp.SetPixel($x, $y, [System.Drawing.Color]::FromArgb(
          $bytes[$p+3], $bytes[$p+2], $bytes[$p+1], $bytes[$p]))
      }
    }
    return @{ bmp = $bmp; hotX = $hx; hotY = $hy; size = $iw }
  }
  return $null
}

function Scale-Save($src, $frameSize, $newSize, $dst) {
  $f = Get-Frame $src $frameSize
  if ($null -eq $f) { Write-Host "frame $frameSize introuvable dans $src"; return }
  $nb = New-Object System.Drawing.Bitmap $newSize, $newSize
  $g = [System.Drawing.Graphics]::FromImage($nb)
  $g.InterpolationMode = [System.Drawing.Drawing2D.InterpolationMode]::HighQualityBicubic
  $g.Clear([System.Drawing.Color]::Transparent)
  $g.DrawImage($f.bmp, 0, 0, $newSize, $newSize)
  $g.Dispose(); $f.bmp.Dispose()
  $sc = $newSize / $f.size
  $hx = [int][Math]::Round($f.hotX * $sc)
  $hy = [int][Math]::Round($f.hotY * $sc)
  Save-Cur $nb $dst $hx $hy
  $nb.Dispose()
}

Scale-Save (Join-Path $dir "rainbow-arrow.cur") 48 40 (Join-Path $dir "rainbow-arrow40.cur")
Scale-Save (Join-Path $dir "rainbow-hand.cur") 48 40 (Join-Path $dir "rainbow-hand40.cur")
# IBeam : fichier mono-frame issu d'une icone -> relire en tant qu'icone
$ibBytes = [System.IO.File]::ReadAllBytes((Join-Path $dir "rainbow-ibeam.cur"))
$ibBytes[2] = 1
$tmpIco = Join-Path $dir "tmp-beam.ico"
[System.IO.File]::WriteAllBytes($tmpIco, $ibBytes)
$ico = New-Object System.Drawing.Icon $tmpIco
$b32 = $ico.ToBitmap()
$ico.Dispose()
Remove-Item $tmpIco -ErrorAction SilentlyContinue
$nb = New-Object System.Drawing.Bitmap 40, 40
$g = [System.Drawing.Graphics]::FromImage($nb)
$g.InterpolationMode = [System.Drawing.Drawing2D.InterpolationMode]::HighQualityBicubic
$g.Clear([System.Drawing.Color]::Transparent)
$g.DrawImage($b32, 0, 0, 40, 40)
$g.Dispose(); $b32.Dispose()
Save-Cur $nb (Join-Path $dir "rainbow-ibeam40.cur") 20 20
$nb.Dispose()
Write-Host "scale-termine"
