import math, os, random, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS, SECS = 1280, 720, 30, 4
N = FPS * SECS
D = r"C:\Users\Hp\OneDrive\Desktop\sript roblox\arvys_pc\hyperframes\scripts\bottle_real"
FD = os.path.join(D, "frames")
os.makedirs(FD, exist_ok=True)

src = Image.open(os.path.join(D, "bouteille_ref.png")).convert("RGBA")
TH = 560
sw = int(src.width * TH / src.height)
bottle = src.resize((sw, TH), Image.LANCZOS)
BW, BH = bottle.size

# --- calque VERRE : on evide le liquide, on garde structure + etiquette ---
alpha = bottle.split()[3]
inner = alpha.point(lambda v: 255 if v > 100 else 0)
inner = inner.filter(ImageFilter.MinFilter(11))
glass = bottle.copy()
px = glass.load()
mk = inner.load()
for y in range(BH):
    in_cap = y < 135
    in_band = 370 <= y <= 510
    for x in range(BW):
        if mk[x, y] == 0:
            continue
        r, g, b, a = px[x, y]
        lum = (r + g + b) / 3
        red = (r > 110 and (r - g) > 35 and (r - b) > 35)
        keep = in_cap or (in_band and red) or (r > 170 and red)
        if lum < 150 and not keep:
            px[x, y] = (0, 0, 0, 0)  # vide : le liquide animera ici
glass.save(os.path.join(D, "verre_vide.png"))

try:
    fsml = ImageFont.truetype("arial.ttf", 28)
except Exception:
    fsml = ImageFont.load_default()

rnd = random.Random(5)
bub = [(rnd.uniform(-55, 55), rnd.uniform(0, 1), rnd.uniform(30, 70),
        rnd.randint(2, 4)) for _ in range(70)]
cols = [-40, -12, 18, 44]

ENTER = 30
F0, F1 = 35, 105

def ease_out(t):
    return 1 - (1 - t) ** 3

def surf_y(x, f, base, slosh, bw):
    return base + 1.5 * math.sin(x * 0.05 + f * 0.2) + slosh * (x / bw - 0.5) * 2

for f in range(N):
    img = Image.new("RGBA", (W, H), (5, 5, 14, 255))

    k = ease_out(min(1, f / ENTER))
    sc = 0.85 + 0.15 * k
    yoff = int((1 - k) * 220)
    bw2, bh2 = int(BW * sc), int(BH * sc)
    bx = (W - bw2) // 2
    by = (H - bh2) // 2 + yoff

    if f < F0:
        lvl = 0.0
    elif f > F1:
        lvl = 1.0
    else:
        x = (f - F0) / (F1 - F0)
        lvl = x * x * (3 - 2 * x)

    slosh = 2 * (1 - min(1, max(0, (f - F0) / 20))) * math.sin(f * 0.3)
    surf_base = bh2 - lvl * bh2
    depth = max(1, bh2 - surf_base)

    # --- calque LIQUIDE (separe, progressif) ---
    liq = Image.new("RGBA", (bw2, bh2), (0, 0, 0, 0))
    if lvl > 0:
        dl = ImageDraw.Draw(liq)
        for y in range(int(surf_base), bh2):
            p = (y - surf_base) / depth
            dl.line([0, y, bw2, y],
                    fill=(int(45 + 135 * p), int(14 + 66 * p), 8, 255))
        mliq = Image.new("L", (bw2, bh2), 0)
        wave = []
        for x in range(0, bw2 + 1, 4):
            wave.append((x, surf_y(x, f, surf_base, slosh, bw2)))
        ImageDraw.Draw(mliq).polygon(
            wave + [(bw2, bh2), (0, bh2)], fill=255)
        mliq = Image.composite(
            mliq, Image.new("L", (bw2, bh2), 0),
            inner.resize((bw2, bh2), Image.LANCZOS))
        liq.putalpha(mliq)
        d = ImageDraw.Draw(liq)
        # (reflets supprimes : le liquide reste calme, seules les bulles bougent)
        # colonnes + bulles
        for cx in cols:
            for j in range(6):
                seed = (cx * 13 + j * 47) % 100 / 100
                y = bh2 - ((f * 3.2 + seed * depth) % depth)
                if y > surf_base + 10:
                    r = 2 + (j % 2)
                    d.ellipse([bw2 // 2 + cx - r, y - r,
                               bw2 // 2 + cx + r, y + r],
                              fill=(255, 210, 140, 240))
        for (dx, yy, sp, r) in bub:
            y = surf_base + ((yy * depth + f * sp * 0.5) % depth)
            if y > surf_base + 10:
                d.ellipse([bw2 // 2 + dx - r, y - r,
                           bw2 // 2 + dx + r, y + r],
                          outline=(255, 190, 120, 220), width=2)
        # surface : ligne fine + leger menisque aux bords
        for x in range(0, bw2, 2):
            wy = surf_y(x, f, surf_base, slosh, bw2)
            edge = abs(x - bw2 / 2) / (bw2 / 2)
            wy -= edge * edge * 3  # le liquide remonte legerement aux parois
            d.ellipse([x - 2, wy - 1, x + 2, wy + 1],
                      fill=(255, 240, 210, 170))

    img.alpha_composite(liq, (bx, by))

    # --- calque VERRE par-dessus (opacite augmentee a l'entree) ---
    g2 = glass.resize((bw2, bh2), Image.LANCZOS)
    op = int(60 + 195 * k)  # commence transparent, devient opaque
    a = g2.split()[3].point(lambda v: v * op // 255)
    g2.putalpha(a)
    img.alpha_composite(g2, (bx, by))

    d = ImageDraw.Draw(img)
    tag = "BOUTEILLE REELLE  -  REMPLISSAGE"
    bb = d.textbbox((0, 0), tag, font=fsml)
    d.text(((W - (bb[2] - bb[0])) / 2, 36), tag, font=fsml,
           fill=(150, 200, 255, 255))
    pct = f"{int(lvl * 100)}%"
    bb2 = d.textbbox((0, 0), pct, font=fsml)
    d.text(((W - (bb2[2] - bb2[0])) / 2, H - 60), pct, font=fsml,
           fill=(255, 200, 130, 255))

    img.convert("RGB").save(os.path.join(FD, f"rl_{f:04d}.png"))

mp4 = os.path.join(D, "bouteille_reelle.mp4")
ff = r"C:\Users\Hp\AppData\Local\Programs\Python\Python312\Lib\site-packages\imageio_ffmpeg\binaries\ffmpeg-win-x86_64-v7.1.exe"
subprocess.run([ff, "-y", "-framerate", str(FPS), "-i",
                os.path.join(FD, "rl_%04d.png"),
                "-c:v", "libx264", "-pix_fmt", "yuv420p", mp4],
               capture_output=True)
print("OK", mp4, os.path.getsize(mp4), "octets")
