import math, os, random, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS, SECS = 1280, 720, 30, 4
N = FPS * SECS
D = r"C:\Users\Hp\OneDrive\Desktop\sript roblox\arvys_pc\hyperframes\scripts\timemoney"
FD = os.path.join(D, "frames")
os.makedirs(FD, exist_ok=True)

perso = Image.open(os.path.join(D, "perso.png")).convert("RGBA")
PH = 560
pw = int(perso.width * PH / perso.height)
perso = perso.resize((pw, PH), Image.LANCZOS)

clk = Image.open(os.path.join(D, "horloge.png")).convert("RGBA")
CS = 210
cw = int(clk.width * CS / clk.height)
clk = clk.resize((cw, CS), Image.LANCZOS)

notes = Image.open(os.path.join(D, "billets.png")).convert("RGBA")
NW, NH = notes.size
cells = []
for i in range(3):
    for j in range(2):
        x0, y0 = int(i * NW / 3), int(j * NH / 2)
        cell = notes.crop((x0, y0, int((i + 1) * NW / 3), int((j + 1) * NH / 2)))
        bb = cell.getbbox()
        if bb:
            cell = cell.crop(bb)
            sc = 130 / max(1, cell.width)
            cell = cell.resize((int(cell.width * sc), int(cell.height * sc)),
                               Image.LANCZOS)
            cells.append(cell)

try:
    ft = ImageFont.truetype("arialbd.ttf", 72)
    fs = ImageFont.truetype("arial.ttf", 30)
except Exception:
    ft = ImageFont.load_default()
    fs = ft

rnd = random.Random(3)
drops = []
for i in range(8):
    drops.append({
        "c": rnd.choice(cells),
        "x": rnd.uniform(0, W),
        "sp": rnd.uniform(160, 340),
        "ph": rnd.uniform(0, N),
        "sw": rnd.uniform(20, 70),
        "rt": rnd.uniform(-25, 25),
        "rs": rnd.uniform(-30, 30),
    })
parts = [(rnd.uniform(0, W), rnd.uniform(0, H), rnd.uniform(0.5, 2),
          rnd.randint(1, 3)) for _ in range(80)]

def ease_out(t):
    return 1 - (1 - t) ** 3

for f in range(N):
    t = f / FPS
    img = Image.new("RGBA", (W, H), (6, 6, 16, 255))
    d = ImageDraw.Draw(img)

    # halo central discret
    for r, a in ((300, 12), (210, 18), (130, 26)):
        d.ellipse([W // 2 - r, H // 2 - r, W // 2 + r, H // 2 + r],
                  fill=(0, 120, 160, a))

    # poussieres dorees
    for (x, y, sp, r) in parts:
        yy = (y - t * sp * 12) % H
        tw = 120 + int(100 * math.sin(t * 3 + x))
        d.ellipse([x - r, yy - r, x + r, yy + r],
                  fill=(255, 200, 110, tw))

    # personnage (entree + flottement)
    k = ease_out(min(1, f / 25))
    bob = 6 * math.sin(t * 2)
    pw2, ph2 = int(pw * (0.8 + 0.2 * k)), int(PH * (0.8 + 0.2 * k))
    p2 = perso.resize((pw2, ph2), Image.LANCZOS)
    a = p2.split()[3].point(lambda v: v * int(255 * k) // 255)
    p2.putalpha(a)
    img.alpha_composite(p2, ((W - pw2) // 2, H - ph2 + 20 + int(bob)))

    # pluie de billets
    for dr in drops:
        yy = ((dr["ph"] + f * dr["sp"] / FPS * 3) % (H + 300)) - 150
        xx = dr["x"] + dr["sw"] * math.sin(t * 1.5 + dr["ph"])
        c = dr["c"].rotate(dr["rt"] + dr["rs"] * math.sin(t + dr["ph"]),
                           expand=True, resample=Image.BICUBIC)
        img.alpha_composite(c, (int(xx - c.width / 2), int(yy)))

    # horloge par-dessus (reste visible)
    spin = clk.rotate(-t * 180, expand=True, resample=Image.BICUBIC)
    pulse = 1 + 0.06 * math.sin(t * 6)
    halo_r = int(120 * pulse)
    hx, hy = W - 190, 170
    d = ImageDraw.Draw(img)
    d.ellipse([hx - halo_r, hy - halo_r, hx + halo_r, hy + halo_r],
              outline=(0, 212, 255, 120), width=3)
    d.ellipse([hx - halo_r + 18, hy - halo_r + 18,
               hx + halo_r - 18, hy + halo_r - 18],
              outline=(0, 212, 255, 60), width=2)
    img.alpha_composite(spin, (int(hx - spin.width / 2),
                               int(hy - spin.height / 2)))

    # titre lumineux
    tag = "TIME IS MONEY"
    bb = d.textbbox((0, 0), tag, font=ft)
    tx, ty = (W - (bb[2] - bb[0])) / 2, 36
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dg = ImageDraw.Draw(glow)
    dg.text((tx, ty), tag, font=ft, fill=(0, 212, 255, 255))
    glow = glow.filter(ImageFilter.GaussianBlur(12))
    img = Image.alpha_composite(img, glow)
    d = ImageDraw.Draw(img)
    d.text((tx, ty), tag, font=ft, fill=(255, 255, 255, 255))

    # compteur $
    cash = int((f / N) * 1000000)
    cs = f"${cash:,}".replace(",", " ")
    bb2 = d.textbbox((0, 0), cs, font=fs)
    d.text(((W - (bb2[2] - bb2[0])) / 2, H - 56), cs, font=fs,
           fill=(120, 255, 150, 255))

    img.convert("RGB").save(os.path.join(FD, f"tm_{f:04d}.png"))

mp4 = os.path.join(D, "time_money.mp4")
ff = r"C:\Users\Hp\AppData\Local\Programs\Python\Python312\Lib\site-packages\imageio_ffmpeg\binaries\ffmpeg-win-x86_64-v7.1.exe"
subprocess.run([ff, "-y", "-framerate", str(FPS), "-i",
                os.path.join(FD, "tm_%04d.png"),
                "-c:v", "libx264", "-pix_fmt", "yuv420p", mp4],
               capture_output=True)
print("OK", mp4, os.path.getsize(mp4), "octets")
