Add-Type -AssemblyName System.Drawing
Add-Type -AssemblyName System.Windows.Forms

$b = [System.Windows.Forms.Screen]::PrimaryScreen.Bounds
$W = $b.Width; $H = $b.Height
Write-Host "generation ${W}x${H}"

$bmp = New-Object System.Drawing.Bitmap $W, $H
$g = [System.Drawing.Graphics]::FromImage($bmp)
$g.SmoothingMode = [System.Drawing.Drawing2D.SmoothingMode]::AntiAlias

# Fond sombre
$g.Clear([System.Drawing.Color]::FromArgb(255, 8, 8, 18))

# Bandes aurore diagonales translucides
$rnd = New-Object System.Random 7
$cols = @(
  [System.Drawing.Color]::FromArgb(255,255,0,90),
  [System.Drawing.Color]::FromArgb(255,255,140,0),
  [System.Drawing.Color]::FromArgb(255,255,230,0),
  [System.Drawing.Color]::FromArgb(255,0,220,120),
  [System.Drawing.Color]::FromArgb(255,0,190,255),
  [System.Drawing.Color]::FromArgb(255,150,90,255))
for ($i = 0; $i -lt 60; $i++) {
  $c = $cols[$i % 6]
  $alpha = 14 + $rnd.Next(22)
  $pen = New-Object System.Drawing.Pen (
    [System.Drawing.Color]::FromArgb($alpha, $c.R, $c.G, $c.B)),
    (30 + $rnd.Next(90))
  $x = $rnd.Next(-200, $W + 200)
  $g.DrawLine($pen, $x, -100, ($x - 350 + $rnd.Next(200)), ($H + 100))
  $pen.Dispose()
}

# Halo central doux
$mw = [int]($W * 0.7); $mh = [int]($H * 0.7)
$mx = [int](($W - $mw) / 2); $my = [int](($H - $mh) / 2)
$gb = New-Object System.Drawing.Drawing2D.LinearGradientBrush (
  (New-Object System.Drawing.Rectangle $mx, $my, $mw, $mh)),
  ([System.Drawing.Color]::FromArgb(26, 120, 80, 255)),
  ([System.Drawing.Color]::FromArgb(0, 0, 0, 0)),
  ([System.Drawing.Drawing2D.LinearGradientMode]::ForwardDiagonal)
$rect = New-Object System.Drawing.Rectangle 0, 0, $W, $H
$g.FillRectangle($gb, $rect)
$gb.Dispose()

# Etoiles
for ($i = 0; $i -lt 160; $i++) {
  $a = 40 + $rnd.Next(120)
  $s = 1 + $rnd.Next(2)
  $br = New-Object System.Drawing.SolidBrush (
    [System.Drawing.Color]::FromArgb($a, 255, 255, 255))
  $g.FillEllipse($br, $rnd.Next($W), $rnd.Next($H), $s, $s)
  $br.Dispose()
}
$g.Dispose()

$dir = "C:\Users\Hp\OneDrive\Desktop\sript roblox\arvys_pc"
$path = Join-Path $dir "wallpaper-rainbow.bmp"
$bmp.Save($path, [System.Drawing.Imaging.ImageFormat]::Bmp)
$bmp.Dispose()
Write-Host "OK $path ($((Get-Item $path).Length) octets)"

Set-ItemProperty -Path "HKCU:\Control Panel\Desktop" -Name "Wallpaper" -Value $path
Set-ItemProperty -Path "HKCU:\Control Panel\Desktop" -Name "WallpaperStyle" -Value "10"
Set-ItemProperty -Path "HKCU:\Control Panel\Desktop" -Name "TileWallpaper" -Value "0"

$src = 'using System; using System.Runtime.InteropServices; public class WpSet { [DllImport("user32.dll", SetLastError=true, CharSet=CharSet.Auto)] public static extern bool SystemParametersInfo(uint a, uint b, string c, uint d); }'
Add-Type -TypeDefinition $src
$r = [WpSet]::SystemParametersInfo(0x0014, 0, $path, 3)
Write-Host "applique: $r"
