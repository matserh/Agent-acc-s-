Add-Type -AssemblyName System.Drawing

$dir = "C:\Users\Hp\OneDrive\Desktop\sript roblox\arvys_pc\cursors"

function Hsb-Rgb($h, $s, $b) {
  $h = $h % 360
  $c = $b * $s
  $x = $c * (1 - [Math]::Abs((($h / 60) % 2) - 1))
  $m = $b - $c
  if ($h -lt 60) { $r=$c; $g=$x; $bl=0 }
  elseif ($h -lt 120) { $r=$x; $g=$c; $bl=0 }
  elseif ($h -lt 180) { $r=0; $g=$c; $bl=$x }
  elseif ($h -lt 240) { $r=0; $g=$x; $bl=$c }
  elseif ($h -lt 300) { $r=$x; $g=0; $bl=$c }
  else { $r=$c; $g=0; $bl=$x }
  return @([int](($r+$m)*255), [int](($g+$m)*255), [int](($bl+$m)*255))
}

function Recolor-Bmp-Blob($blob) {
  $iw = [BitConverter]::ToInt32($blob, 4)
  $ih = [int]([BitConverter]::ToInt32($blob, 8) / 2)
  $xor = 40
  for ($y = 0; $y -lt $ih; $y++) {
    for ($x = 0; $x -lt $iw; $x++) {
      $p = $xor + (($ih - 1 - $y) * $iw + $x) * 4
      $bl=$blob[$p]; $g=$blob[$p+1]; $r=$blob[$p+2]; $a=$blob[$p+3]
      if ($a -eq 0) { continue }
      $lum = ($r + $g + $bl) / 3
      if ($lum -lt 110) { continue }
      $hue = ($x / ($iw - 1)) * 360
      $bright = 0.45 + 0.55 * ($lum / 255)
      $rgb = Hsb-Rgb $hue 0.95 $bright
      $blob[$p]=$rgb[2]; $blob[$p+1]=$rgb[1]; $blob[$p+2]=$rgb[0]
    }
  }
}

function Recolor-Cursor($src, $dst) {
  $bytes = [System.IO.File]::ReadAllBytes($src)
  $count = $bytes[4] -bor ($bytes[5] -shl 8)
  $entries = New-Object System.Collections.ArrayList
  $datas = New-Object System.Collections.ArrayList
  for ($k = 0; $k -lt $count; $k++) {
    $e = 6 + $k * 16
    $w = $bytes[$e]; if ($w -eq 0) { $w = 256 }
    $h = $bytes[$e+1]; if ($h -eq 0) { $h = 256 }
    $size = [BitConverter]::ToInt32($bytes, $e+8)
    $off = [BitConverter]::ToInt32($bytes, $e+12)
    $blob = New-Object byte[] $size
    [Array]::Copy($bytes, $off, $blob, 0, $size)
    $isPng = ($blob[0] -eq 0x89 -and $blob[1] -eq 0x50)
    if ($isPng) {
      $ms = New-Object System.IO.MemoryStream $blob, $false
      $bmp = [System.Drawing.Bitmap]::FromStream($ms)
      $nb = New-Object System.Drawing.Bitmap $bmp
      $bmp.Dispose(); $ms.Dispose()
      $bw2 = $nb.Width; $bh2 = $nb.Height
      for ($y = 0; $y -lt $bh2; $y++) {
        for ($x = 0; $x -lt $bw2; $x++) {
          $p = $nb.GetPixel($x, $y)
          if ($p.A -eq 0) { continue }
          $lum = ($p.R + $p.G + $p.B) / 3
          if ($lum -lt 110) { continue }
          $hue = ($x / ($bw2 - 1)) * 360
          $bright = 0.45 + 0.55 * ($lum / 255)
          $rgb = Hsb-Rgb $hue 0.95 $bright
          $nb.SetPixel($x, $y, [System.Drawing.Color]::FromArgb($p.A, $rgb[0], $rgb[1], $rgb[2]))
        }
      }
      $ms2 = New-Object System.IO.MemoryStream
      $nb.Save($ms2, [System.Drawing.Imaging.ImageFormat]::Png)
      $blob = $ms2.ToArray()
      $ms2.Dispose(); $nb.Dispose()
      Write-Host "  frame $k ${w}x${h} PNG recolore"
    } else {
      $bpp = [BitConverter]::ToUInt16($blob, 14)
      if ($bpp -eq 32) {
        Recolor-Bmp-Blob $blob
        Write-Host "  frame $k ${w}x${h} BMP32 recolore"
      } else {
        Write-Host "  frame $k ${w}x${h} bpp=$bpp inchange"
      }
    }
    [void]$entries.Add(@($bytes[$e], $bytes[$e+1], $bytes[$e+2], $bytes[$e+3], $bytes[$e+4], $bytes[$e+5], $bytes[$e+6], $bytes[$e+7]))
    [void]$datas.Add($blob)
  }
  $ms = New-Object System.IO.MemoryStream
  $bw = New-Object System.IO.BinaryWriter $ms
  $bw.Write([UInt16]0); $bw.Write([UInt16]2); $bw.Write([UInt16]$count)
  $pos = 6 + 16 * $count
  for ($k = 0; $k -lt $count; $k++) {
    $en = $entries[$k]
    for ($j = 0; $j -lt 8; $j++) { $bw.Write([byte]$en[$j]) }
    $bw.Write([Int32]$datas[$k].Length)
    $bw.Write([Int32]$pos)
    $pos += $datas[$k].Length
  }
  for ($k = 0; $k -lt $count; $k++) { $bw.Write([byte[]]$datas[$k]) }
  $bw.Flush()
  [System.IO.File]::WriteAllBytes($dst, $ms.ToArray())
  $bw.Dispose(); $ms.Dispose()
  Write-Host "OK $dst ($((Get-Item $dst).Length) octets)"
}

Recolor-Cursor "C:\Windows\Cursors\aero_arrow.cur" (Join-Path $dir "rainbow-arrow.cur")
Recolor-Cursor "C:\Windows\Cursors\aero_link.cur" (Join-Path $dir "rainbow-hand.cur")
Recolor-Cursor "C:\Windows\Cursors\beam_m.cur" (Join-Path $dir "rainbow-ibeam.cur")
Write-Host "recolor-termine"
