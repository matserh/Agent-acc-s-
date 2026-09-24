import math, os, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS, SECS = 1280, 720, 30, 4
N = FPS * SECS
D = os.path.join(r"C:\Users\Hp\OneDrive\Desktop\sript roblox\arvys_pc\hyperframes",
                 "scripts", "clock")
FD = os.path.join(D, "frames")
os.makedirs(FD, exist_ok=True)

CX, CY, R = W // 2, H // 2, 240

try:
    font = ImageFont.truetype("arial.ttf", 64)
    small = ImageFont.truetype("arial.ttf", 28)
except Exception:
    font = ImageFont.load_default()
    small = font

def glow_layer(draw_fn):
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(glow)
    draw_fn(d)
    return glow.filter(ImageFilter.GaussianBlur(14))

for f in range(N):
    t = f / FPS
    # temps accelere : 1 tour seconde en 4 s
    sec = (t / SECS) * 360
    minute = sec / 60
    hour = minute / 12

    img = Image.new("RGB", (W, H), (5, 5, 14))
    d = ImageDraw.Draw(img, "RGBA")

    def rings(g):
        g.ellipse([CX - R, CY - R, CX + R, CY + R], outline=(0, 212, 255, 255), width=4)
        g.ellipse([CX - R - 14, CY - R - 14, CX + R + 14, CY + R + 14],
                  outline=(168, 85, 247, 160), width=2)

    img2 = glow_layer(rings)
    img = Image.alpha_composite(img.convert("RGBA"), img2)

    d = ImageDraw.Draw(img)
    # graduations
    for m in range(60):
        a = math.radians(m * 6 - 90)
        big = (m % 5 == 0)
        r1 = R - (26 if big else 14)
        x1, y1 = CX + r1 * math.cos(a), CY + r1 * math.sin(a)
        x2, y2 = CX + (R - 6) * math.cos(a), CY + (R - 6) * math.sin(a)
        d.line([x1, y1, x2, y2], fill=(255, 255, 255, 230 if big else 110),
               width=5 if big else 2)

    def hand(angle_deg, length, color, width):
        a = math.radians(angle_deg - 90)
        d.line([CX, CY, CX + length * math.cos(a), CY + length * math.sin(a)],
               fill=color, width=width)

    hand(hour, R * 0.5, (255, 255, 255, 255), 10)
    hand(minute, R * 0.75, (0, 212, 255, 255), 7)
    hand(sec, R * 0.9, (244, 63, 94, 255), 4)
    d.ellipse([CX - 10, CY - 10, CX + 10, CY + 10], fill=(255, 255, 255, 255))

    # heure digitale acceleree
    total_s = int(t / SECS * 43200) % 43200
    hh, mm, ss = total_s // 3600, (total_s % 3600) // 60, total_s % 60
    txt = f"{hh:02d}:{mm:02d}:{ss:02d}"
    bb = d.textbbox((0, 0), txt, font=font)
    d.text((CX - (bb[2] - bb[0]) / 2, CY + R + 30), txt,
           font=font, fill=(0, 212, 255, 255))
    tag = "ARVYS TIME"
    bb2 = d.textbbox((0, 0), tag, font=small)
    d.text((CX - (bb2[2] - bb2[0]) / 2, 40), tag,
           font=small, fill=(150, 150, 170, 255))

    img.convert("RGB").save(os.path.join(FD, f"clk_{f:04d}.png"))

mp4 = os.path.join(D, "horloge.mp4")
ff = r"C:\Users\Hp\AppData\Local\Programs\Python\Python312\Lib\site-packages\imageio_ffmpeg\binaries\ffmpeg-win-x86_64-v7.1.exe"
subprocess.run([ff, "-y", "-framerate", str(FPS), "-i",
                os.path.join(FD, "clk_%04d.png"),
                "-c:v", "libx264", "-pix_fmt", "yuv420p", mp4],
               capture_output=True)
print("OK", mp4, os.path.getsize(mp4), "octets")
