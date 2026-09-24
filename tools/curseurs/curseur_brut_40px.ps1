Add-Type -AssemblyName System.Drawing

$dir = "C:\Users\Hp\OneDrive\Desktop\sript roblox\arvys_pc\cursors"

function Write-RawCur($bmp, $path, $hotX, $hotY) {
  $w = $bmp.Width; $h = $bmp.Height
  $andStride = [int](($w + 15) / 16) * 2
  $xorSize = $w * $h * 4
  $andSize = $andStride * $h
  $frameSize = 40 + $xorSize + $andSize
  $ms = New-Object System.IO.MemoryStream
  $bw = New-Object System.IO.BinaryWriter $ms
  $bw.Write([UInt16]0); $bw.Write([UInt16]2); $bw.Write([UInt16]1)
  $bw.Write([byte]$w); $bw.Write([byte]$h)
  $bw.Write([byte]0); $bw.Write([byte]0)
  $bw.Write([UInt16]$hotX); $bw.Write([UInt16]$hotY)
  $bw.Write([Int32]$frameSize); $bw.Write([Int32]22)
  $bw.Write([Int32]40)
  $bw.Write([Int32]$w); $bw.Write([Int32]($h * 2))
  $bw.Write([UInt16]1); $bw.Write([UInt16]32)
  $bw.Write([Int32]0); $bw.Write([Int32]($xorSize + $andSize))
  $bw.Write([Int32]0); $bw.Write([Int32]0); $bw.Write([Int32]0); $bw.Write([Int32]0)
  for ($y = $h - 1; $y -ge 0; $y--) {
    for ($x = 0; $x -lt $w; $x++) {
      $p = $bmp.GetPixel($x, $y)
      $bw.Write([byte]$p.B); $bw.Write([byte]$p.G)
      $bw.Write([byte]$p.R); $bw.Write([byte]$p.A)
    }
  }
  for ($i = 0; $i -lt $andSize; $i++) { $bw.Write([byte]0) }
  $bw.Flush()
  [System.IO.File]::WriteAllBytes($path, $ms.ToArray())
  $bw.Dispose(); $ms.Dispose()
  Write-Host "OK $path ($((Get-Item $path).Length) octets)"
}

function Decode-Bmp-Frame($src, $wantSize) {
  $bytes = [System.IO.File]::ReadAllBytes($src)
  $count = $bytes[4] -bor ($bytes[5] -shl 8)
  for ($k = 0; $k -lt $count; $k++) {
    $e = 6 + $k * 16
    $w = $bytes[$e]; if ($w -eq 0) { $w = 256 }
    if ($w -ne $wantSize) { continue }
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
    return $bmp
  }
  return $null
}

function Scale-Bmp($src, $newSize) {
  $nb = New-Object System.Drawing.Bitmap $newSize, $newSize
  $g = [System.Drawing.Graphics]::FromImage($nb)
  $g.InterpolationMode = [System.Drawing.Drawing2D.InterpolationMode]::HighQualityBicubic
  $g.Clear([System.Drawing.Color]::Transparent)
  $g.DrawImage($src, 0, 0, $newSize, $newSize)
  $g.Dispose()
  return $nb
}

# Fleche + main : depuis les frames 48px recolorees (BMP)
$b = Decode-Bmp-Frame (Join-Path $dir "rainbow-arrow.cur") 48
$s = Scale-Bmp $b 40
$b.Dispose()
Write-RawCur $s (Join-Path $dir "rainbow-arrow40.cur") 0 0
$s.Dispose()

$b = Decode-Bmp-Frame (Join-Path $dir "rainbow-hand.cur") 48
$s = Scale-Bmp $b 40
$b.Dispose()
$hb = [System.IO.File]::ReadAllBytes((Join-Path $dir "rainbow-hand.cur"))
$hc = $hb[4] -bor ($hb[5] -shl 8)
$hhx = 0; $hhy = 0
for ($k = 0; $k -lt $hc; $k++) {
  $e = 6 + $k * 16
  $w = $hb[$e]; if ($w -eq 0) { $w = 256 }
  if ($w -eq 48) {
    $hhx = $hb[$e+4] -bor ($hb[$e+5] -shl 8)
    $hhy = $hb[$e+6] -bor ($hb[$e+7] -shl 8)
  }
}
$sc = 40 / 48
Write-RawCur $s (Join-Path $dir "rainbow-hand40.cur") ([int][Math]::Round($hhx * $sc)) ([int][Math]::Round($hhy * $sc))
$s.Dispose()

# IBeam : depuis le PNG (via astuce type icone)
$ibBytes = [System.IO.File]::ReadAllBytes((Join-Path $dir "rainbow-ibeam.cur"))
$ibBytes[2] = 1
$tmpIco = Join-Path $dir "tmp-beam.ico"
[System.IO.File]::WriteAllBytes($tmpIco, $ibBytes)
$ico = New-Object System.Drawing.Icon $tmpIco
$b32 = $ico.ToBitmap()
$ico.Dispose()
Remove-Item $tmpIco -ErrorAction SilentlyContinue
$s = Scale-Bmp $b32 40
$b32.Dispose()
Write-RawCur $s (Join-Path $dir "rainbow-ibeam40.cur") 20 20
$s.Dispose()

Write-Host "raw-termine"
