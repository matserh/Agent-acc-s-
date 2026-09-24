import math, os, random, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS, SECS = 1280, 720, 30, 4
N = FPS * SECS
D = r"C:\Users\Hp\OneDrive\Desktop\sript roblox\arvys_pc\hyperframes\scripts\verse"
FD = os.path.join(D, "frames")
os.makedirs(FD, exist_ok=True)

# ---------- bouteille : verre evide + liquide separe ----------
bsrc = Image.open(
    r"C:\Users\Hp\OneDrive\Desktop\sript roblox\arvys_pc\hyperframes\scripts\bottle_real\bouteille_ref.png"
).convert("RGBA")
BH0 = 340
bw0 = int(bsrc.width * BH0 / bsrc.height)
full = bsrc.resize((bw0, BH0), Image.LANCZOS)
BWX = bw0
CXB = bw0 // 2

alpha = full.split()[3]
inner = alpha.point(lambda v: 255 if v > 100 else 0)
inner = inner.filter(ImageFilter.MinFilter(7))

CAPBOX = (0, 33, bw0, 85)  # calibre pour BH0=340 (etait 55-140 pour 560)
cap = full.crop(CAPBOX)
CAPW, CAPH = cap.size

# ---------- verre ----------
gsrc = Image.open(os.path.join(D, "verre_ref.png")).convert("RGBA")
GH = 400
gw = int(gsrc.width * GH / gsrc.height)
glass = gsrc.resize((gw, GH), Image.LANCZOS)
GX0 = 770
GY0 = 655 - GH

ga = glass.split()[3]
gmask = ga.point(lambda v: 255 if v > 100 else 0)
gmask = gmask.filter(ImageFilter.MinFilter(9))
widths = [sum(1 for x in range(gw) if gmask.getpixel((x, y))) for y in range(GH)]
maxw = max(widths)
BOWBOT = max(y for y in range(int(GH * 0.80)) if widths[y] > 0.30 * maxw)
TOP2 = BOWBOT - int(0.55 * GH)
glass_empty = glass.copy()
gpx = glass_empty.load()
gm = gmask.load()
for y in range(GH):
    for x in range(gw):
        if gm[x, y] == 0:
            continue
        r, g, b, a = gpx[x, y]
        if r > 70 and (r - b) > 15:
            gpx[x, y] = (0, 0, 0, 0)

# ---------- geometrie rotation ----------
THETA = -120
thr = math.radians(THETA)
cos_t, sin_t = math.cos(thr), math.sin(thr)

def rot_pt(lx, ly, rw, rh):
    vx, vy = lx - bw0 / 2, ly - BH0 / 2
    return (rw / 2 + (vx * cos_t + vy * sin_t),
            rh / 2 + (-vx * sin_t + vy * cos_t))

tmp = full.rotate(THETA, expand=True)
RW, RH = tmp.size
OPENR = rot_pt(CXB, 76, RW, RH)  # goulot (sous le bouchon)

GX = GX0 + gw // 2
GY = GY0
PX, PY = (GX - 37) - OPENR[0], (GY - 50) - OPENR[1]
capR0 = cap.rotate(THETA, expand=True, resample=Image.BICUBIC)

try:
    fsml = ImageFont.truetype("arial.ttf", 28)
except Exception:
    fsml = ImageFont.load_default()

rnd = random.Random(9)
bub = [(rnd.uniform(-1, 1), rnd.uniform(0, 1), rnd.uniform(25, 60),
        rnd.randint(2, 4)) for _ in range(55)]
bbot = [(rnd.uniform(-45, 45), rnd.uniform(0, 1), rnd.uniform(10, 30),
         rnd.randint(1, 3)) for _ in range(25)]

ENTER, F0, F1 = 25, 30, 100
darkB = full.point(lambda v: int(v * 0.45))  # bouteille "vide" (verre sombre)

def ease_out(t):
    return 1 - (1 - t) ** 3

# direction surface "horizontale monde" dans le repere bouteille
SDX, SDY = -0.5, -0.866
SLOPE = SDY / SDX  # 1.732

for f in range(N):
    img = Image.new("RGBA", (W, H), (5, 5, 14, 255))
    k = ease_out(min(1, f / ENTER))

    if f < F0:
        lvl = 0.0
    elif f > F1:
        lvl = 1.0
    else:
        x = (f - F0) / (F1 - F0)
        lvl = x * x * (3 - 2 * x)
    s_bot = 1 - 0.75 * lvl  # la bouteille se vide en sync

    # ----- bouteille : photo intacte, le vide s'assombrit au-dessus du niveau -----
    B = (CXB, BH0 - 25)
    Np = (CXB, 79)
    Px = Np[0] + (1 - s_bot) * (B[0] - Np[0])
    Py = Np[1] + (1 - s_bot) * (B[1] - Np[1])
    local = full.copy()
    if s_bot < 0.999:
        mAbove = Image.new("L", (bw0, BH0), 0)
        polyA = []
        for x in range(0, bw0 + 1, 4):
            polyA.append((x, Py + (x - Px) * SLOPE))
        polyA += [(bw0, 0), (0, 0)]
        ImageDraw.Draw(mAbove).polygon(polyA, fill=255)
        mAbove = Image.composite(
            mAbove, Image.new("L", (bw0, BH0), 0), inner)
        local = Image.composite(darkB, local, mAbove)
        dbl = ImageDraw.Draw(local)
        for x in range(0, bw0, 3):
            wy = Py + (x - Px) * SLOPE
            dbl.ellipse([x - 2, wy - 1, x + 2, wy + 1],
                        fill=(255, 235, 200, 200))
        for (dx, yy, sp, r) in bbot:
            y = Py + 8 + ((yy * (BH0 - Py) + f * sp * 0.4)
                          % max(1, BH0 - Py - 8))
            xx = int(CXB + dx)
            if 0 <= xx < bw0:
                dbl.ellipse([xx - r, y - r, xx + r, y + r],
                            outline=(255, 200, 130, 235), width=2)
    else:
        dbl = ImageDraw.Draw(local)
    dbl.ellipse([CXB - 8, 68, CXB + 8, 80], fill=(5, 5, 8, 255))

    # ----- bouchon : anime dans l'espace monde (visible, part du goulot) -----
    # (dessine plus bas, apres mx,my)

    # ----- rotation + pose -----
    bob = 3 * math.sin(f * 0.15) if f >= F0 else 0
    brot = local.rotate(THETA, expand=True, resample=Image.BICUBIC)
    op = int(255 * k)
    if op < 255:
        aa = brot.split()[3].point(lambda v: v * op // 255)
        brot.putalpha(aa)
    img.alpha_composite(brot, (int(PX), int(PY + bob)))

    mx = PX + OPENR[0]
    my = PY + OPENR[1] + bob

    # bouchon : pose sur le goulot, puis "pop" (eclats, pas de vol loufoque)
    if f < F0:
        img.alpha_composite(capR0, (int(mx - capR0.width // 2),
                                    int(my - capR0.height // 2)))
    else:
        df = f - F0
        if df < 14:
            for i in range(14):
                ang = (i / 14) * 6.283 + 0.4
                dist = df * (5 + (i % 4))
                px_ = mx + dist * math.cos(ang)
                py_ = my + dist * math.sin(ang) - df * 1.5
                al = max(0, 255 - df * 18)
                r = 4 - df // 5
                if r > 0:
                    d = ImageDraw.Draw(img)
                    d.ellipse([px_ - r, py_ - r, px_ + r, py_ + r],
                              fill=(255, 220, 150, al))

    # ----- verre -----
    go = int(255 * k)
    gy = GY0 + int((1 - k) * 120)
    if go > 0:
        g2 = glass_empty.copy()
        a = g2.split()[3].point(lambda v: v * go // 255)
        g2.putalpha(a)
        img.alpha_composite(g2, (GX0, gy))

    sy = gy + BOWBOT - lvl * (BOWBOT - TOP2)
    d = ImageDraw.Draw(img)

    # ----- filet (clippe a la surface, part du goulot) -----
    if F0 <= f <= F1 + 8 and sy > my + 12:
        fade = 1.0 if f <= F1 else max(0, 1 - (f - F1) / 8)
        wob = 3 * math.sin(f * 0.9)
        al = int(235 * fade)
        d.polygon([(mx - 7 + wob, my), (mx + 7 + wob, my),
                   (GX + 4, sy), (GX - 4, sy)], fill=(150, 70, 20, al))
        d.line([mx + wob, my, GX, sy], fill=(255, 200, 130, al), width=3)
        for i in range(8):
            span = max(1, sy - my)
            dy = (f * 13 + i * 61) % span
            dx = mx + (GX - mx) * (dy / span) + wob
            if my + dy <= sy + 2:
                d.ellipse([dx - 3, my + dy - 3, dx + 3, my + dy + 3],
                          fill=(200, 120, 50, al))

    # ----- liquide du verre (bol uniquement) -----
    if lvl > 0:
        top = BOWBOT - lvl * (BOWBOT - TOP2)
        liq = Image.new("RGBA", (gw, GH), (0, 0, 0, 0))
        dl = ImageDraw.Draw(liq)
        for y in range(int(top), BOWBOT + 1):
            p = (y - top) / max(1, BOWBOT - top)
            dl.line([0, y, gw, y],
                    fill=(int(50 + 130 * p), int(16 + 62 * p), 8, 255))
        mliq = Image.new("L", (gw, GH), 0)
        wave = []
        for x in range(0, gw + 1, 4):
            wave.append((x, top + 1.5 * math.sin(x * 0.09 + f * 0.25)))
        ImageDraw.Draw(mliq).polygon(
            wave + [(gw, BOWBOT), (0, BOWBOT)], fill=255)
        mliq = Image.composite(
            mliq, Image.new("L", (gw, GH), 0), gmask)
        d2 = ImageDraw.Draw(liq)
        bloc = max(BOWBOT, top + 4)
        bdepth = max(1, bloc - top)
        for (dx, yy, sp, r) in bub:
            y = top + ((yy * bdepth + f * sp * 0.5) % bdepth)
            if y > top + 8:
                d2.ellipse([gw / 2 + dx * gw / 2 - r, y - r,
                            gw / 2 + dx * gw / 2 + r, y + r],
                           outline=(255, 190, 120, 220), width=2)
        for x in range(0, gw, 2):
            wy = top + 1.5 * math.sin(x * 0.09 + f * 0.25)
            edge = abs(x - gw / 2) / (gw / 2)
            d2.ellipse([x - 2, wy - 1 - edge * 2, x + 2, wy + 1],
                       fill=(255, 240, 210, 170))
        liq.putalpha(mliq)
        img.alpha_composite(liq, (GX0, gy))

    tag = "SERVICE  -  BOUTEILLE VERS VERRE"
    bb = d.textbbox((0, 0), tag, font=fsml)
    d.text(((W - (bb[2] - bb[0])) / 2, 36), tag, font=fsml,
           fill=(150, 200, 255, 255))
    pct = f"VERRE {int(lvl * 100)}%  -  BOUT {int(s_bot * 100)}%"
    bb2 = d.textbbox((0, 0), pct, font=fsml)
    d.text(((W - (bb2[2] - bb2[0])) / 2, H - 60), pct, font=fsml,
           fill=(255, 200, 130, 255))

    img.convert("RGB").save(os.path.join(FD, f"vs_{f:04d}.png"))

mp4 = os.path.join(D, "service.mp4")
ff = r"C:\Users\Hp\AppData\Local\Programs\Python\Python312\Lib\site-packages\imageio_ffmpeg\binaries\ffmpeg-win-x86_64-v7.1.exe"
subprocess.run([ff, "-y", "-framerate", str(FPS), "-i",
                os.path.join(FD, "vs_%04d.png"),
                "-c:v", "libx264", "-pix_fmt", "yuv420p", mp4],
               capture_output=True)
print("OK", mp4, os.path.getsize(mp4), "octets")
