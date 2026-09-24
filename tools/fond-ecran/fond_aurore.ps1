Add-Type -AssemblyName System.Drawing
Add-Type -AssemblyName System.Windows.Forms

$b = [System.Windows.Forms.Screen]::PrimaryScreen.Bounds
$W = $b.Width; $H = $b.Height

$bmp = New-Object System.Drawing.Bitmap $W, $H
$g = [System.Drawing.Graphics]::FromImage($bmp)
$g.SmoothingMode = [System.Drawing.Drawing2D.SmoothingMode]::AntiAlias
$g.Clear([System.Drawing.Color]::FromArgb(255, 4, 4, 12))

$rnd = New-Object System.Random 21
$ribbons = @(
  @{ c = @(0, 220, 255);   y0 = 0.30; amp = 70; fr = 0.006; ph = 0.0 },
  @{ c = @(150, 90, 255);  y0 = 0.42; amp = 90; fr = 0.004; ph = 2.1 },
  @{ c = @(255, 60, 160);  y0 = 0.55; amp = 75; fr = 0.005; ph = 4.2 },
  @{ c = @(0, 255, 190);   y0 = 0.66; amp = 60; fr = 0.007; ph = 1.2 },
  @{ c = @(80, 140, 255);  y0 = 0.78; amp = 80; fr = 0.005; ph = 3.0 })

foreach ($rb in $ribbons) {
  for ($pass = 9; $pass -ge 0; $pass--) {
    $t = $pass / 9
    $alpha = [int](10 + (1 - $t) * 60)
    $rad = 4 + $t * 46
    for ($x = -20; $x -lt ($W + 20); $x += 6) {
      $y = $rb.y0 * $H + $rb.amp * [Math]::Sin($x * $rb.fr + $rb.ph)
      $br = New-Object System.Drawing.SolidBrush (
        [System.Drawing.Color]::FromArgb($alpha, $rb.c[0], $rb.c[1], $rb.c[2]))
      $g.FillEllipse($br, ($x - $rad), ($y - $rad), ($rad * 2), ($rad * 2))
      $br.Dispose()
    }
  }
  # Coeur fin et vif
  for ($x = -20; $x -lt ($W + 20); $x += 4) {
    $y = $rb.y0 * $H + $rb.amp * [Math]::Sin($x * $rb.fr + $rb.ph)
    $br = New-Object System.Drawing.SolidBrush (
      [System.Drawing.Color]::FromArgb(200, $rb.c[0], $rb.c[1], $rb.c[2]))
    $g.FillEllipse($br, ($x - 2), ($y - 2), 4, 4)
    $br.Dispose()
  }
}

# Etoiles discretes
for ($i = 0; $i -lt 120; $i++) {
  $a = 30 + $rnd.Next(90)
  $s = 1 + $rnd.Next(2)
  $br = New-Object System.Drawing.SolidBrush (
    [System.Drawing.Color]::FromArgb($a, 255, 255, 255))
  $g.FillEllipse($br, $rnd.Next($W), $rnd.Next($H), $s, $s)
  $br.Dispose()
}
$g.Dispose()

$dir = "C:\Users\Hp\OneDrive\Desktop\sript roblox\arvys_pc"
$path = Join-Path $dir "wallpaper-aurora.bmp"
$bmp.Save($path, [System.Drawing.Imaging.ImageFormat]::Bmp)
$bmp.Dispose()
Write-Host "OK $path"

Set-ItemProperty -Path "HKCU:\Control Panel\Desktop" -Name "Wallpaper" -Value $path

$src = 'using System; using System.Runtime.InteropServices; public class WpSet { [DllImport("user32.dll", SetLastError=true, CharSet=CharSet.Auto)] public static extern bool SystemParametersInfo(uint a, uint b, string c, uint d); }'
Add-Type -TypeDefinition $src
$r = [WpSet]::SystemParametersInfo(0x0014, 0, $path, 3)
Write-Host "applique: $r"
