import math, os, random, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS, SECS = 1280, 720, 30, 4
N = FPS * SECS
D = os.path.join(r"C:\Users\Hp\OneDrive\Desktop\sript roblox\arvys_pc\hyperframes",
                 "scripts", "bottle")
FD = os.path.join(D, "frames")
os.makedirs(FD, exist_ok=True)

CX = W // 2
BODY = (CX - 80, 250, CX + 80, 620)
LIQ = (CX - 68, 285, CX + 68, 608)

try:
    fbig = ImageFont.truetype("arialbd.ttf", 52)
    fsml = ImageFont.truetype("arial.ttf", 26)
except Exception:
    fbig = ImageFont.load_default()
    fsml = fbig

# --- Bouteille statique ---
bot = Image.new("RGBA", (W, H), (0, 0, 0, 0))
d = ImageDraw.Draw(bot)
# corps
d.rounded_rectangle(BODY, radius=40, fill=(16, 20, 34, 255),
                    outline=(0, 212, 255, 255), width=4)
# epaule + cou
d.polygon([(CX - 80, 250), (CX + 80, 250), (CX + 45, 190), (CX - 45, 190)],
          fill=(16, 20, 34, 255), outline=(0, 212, 255, 255))
d.rectangle([CX - 35, 120, CX + 35, 192], fill=(16, 20, 34, 255),
            outline=(0, 212, 255, 255), width=4)
# liquide
d.rounded_rectangle(LIQ, radius=30, fill=(150, 62, 12, 255))
# etiquette
d.rounded_rectangle([CX - 80, 380, CX + 80, 500], radius=10,
                    fill=(200, 20, 45, 255))
bb = d.textbbox((0, 0), "ARVYS", font=fbig)
d.text((CX - (bb[2] - bb[0]) / 2, 396), "ARVYS", font=fbig,
       fill=(255, 255, 255, 255))
bb2 = d.textbbox((0, 0), "ICE COLA", font=fsml)
d.text((CX - (bb2[2] - bb2[0]) / 2, 458), "ICE COLA", font=fsml,
       fill=(255, 220, 220, 255))

glow = bot.filter(ImageFilter.GaussianBlur(16))

rnd = random.Random(11)
drops = [(rnd.randint(CX - 75, CX + 75), rnd.randint(255, 615),
          rnd.randint(2, 5)) for _ in range(45)]
bubbles = [(rnd.randint(CX - 60, CX + 60), rnd.uniform(290, 600),
            rnd.uniform(20, 60), rnd.randint(2, 6)) for _ in range(40)]
fizz = []
for _ in range(70):
    fizz.append([CX + rnd.uniform(-30, 30), 120,
                 rnd.uniform(-3, 3), rnd.uniform(-9, -3),
                 rnd.randint(2, 5), rnd.randint(25, 60)])

POP = 30  # frame du pop

for f in range(N):
    t = f / FPS
    img = Image.new("RGB", (W, H), (5, 5, 14))
    base = img.convert("RGBA")

    # halo pulse
    k = 0.7 + 0.3 * math.sin(t * 3)
    ga = glow.split()[3].point(lambda v: int(v * k))
    g2 = glow.copy()
    g2.putalpha(ga)
    base = Image.alpha_composite(base, g2)
    base = Image.alpha_composite(base, bot)
    d = ImageDraw.Draw(base)

    # condensations scintillantes
    for i, (x, y, r) in enumerate(drops):
        a = 90 + int(80 * (0.5 + 0.5 * math.sin(t * 3 + i)))
        d.ellipse([x - r, y - r, x + r, y + r],
                  fill=(200, 230, 255, a))

    # bulles internes (montent en boucle)
    for (x0, y0, sp, r) in bubbles:
        y = 600 - ((600 - y0 + t * sp * 10) % 315)
        d.ellipse([x0 - r, y - r, x0 + r, y + r],
                  outline=(255, 200, 120, 220), width=2)

    # bouchon
    if f < POP:
        d.rounded_rectangle([CX - 40, 92, CX + 40, 122], radius=6,
                            fill=(220, 30, 50, 255),
                            outline=(255, 255, 255, 200), width=2)
        for lx in range(CX - 32, CX + 33, 8):
            d.line([lx, 94, lx, 120], fill=(150, 10, 25, 255), width=2)
    else:
        df = f - POP
        if df < 45:
            cy = 100 - df * 9 + df * df * 0.28
            cx = CX + df * 3.2
            al = max(0, 255 - df * 6)
            d.rounded_rectangle([cx - 40, cy - 15, cx + 40, cy + 15],
                                radius=6, fill=(220, 30, 50, al))

    # jet de fizz apres pop
    if f >= POP:
        for p in fizz:
            p[0] += p[2] + math.sin(t * 8 + p[0]) * 0.6
            p[1] += p[3]
            p[3] *= 0.985
            p[5] -= 1
            if p[5] > 0 and p[1] > 0:
                a = min(255, p[5] * 5)
                d.ellipse([p[0] - p[4], p[1] - p[4], p[0] + p[4], p[1] + p[4]],
                          fill=(255, 220, 150, a))
        if f == POP:
            for p in fizz:
                p[0] = CX + rnd.uniform(-30, 30)
                p[1] = 120
                p[5] = rnd.randint(25, 60)

    # reflet balayant toutes les 2 s
    cyc = f % 60
    if cyc < 22:
        sx = CX - 140 + cyc * 14
        d.polygon([(sx, 100), (sx + 46, 100), (sx - 20, 640), (sx - 66, 640)],
                  fill=(255, 255, 255, 40))

    # titre
    tag = "ARVYS COLA  -  ICE FIZZ"
    bb3 = d.textbbox((0, 0), tag, font=fsml)
    d.text((CX - (bb3[2] - bb3[0]) / 2, 40), tag, font=fsml,
           fill=(150, 200, 255, 255))

    base.convert("RGB").save(os.path.join(FD, f"bt_{f:04d}.png"))

mp4 = os.path.join(D, "bouteille.mp4")
ff = r"C:\Users\Hp\AppData\Local\Programs\Python\Python312\Lib\site-packages\imageio_ffmpeg\binaries\ffmpeg-win-x86_64-v7.1.exe"
subprocess.run([ff, "-y", "-framerate", str(FPS), "-i",
                os.path.join(FD, "bt_%04d.png"),
                "-c:v", "libx264", "-pix_fmt", "yuv420p", mp4],
               capture_output=True)
print("OK", mp4, os.path.getsize(mp4), "octets")
