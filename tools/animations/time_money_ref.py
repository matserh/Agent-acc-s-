import math, os, subprocess
from PIL import Image, ImageDraw, ImageFont

W, H, FPS, SECS = 720, 1280, 30, 6
N = FPS * SECS
A = os.path.join(r"C:\Users\Hp\OneDrive\Desktop\sript roblox\arvys_pc\hyperframes\scripts\timemoney\ref", "assets")
D = os.path.join(r"C:\Users\Hp\OneDrive\Desktop\sript roblox\arvys_pc\hyperframes\scripts\timemoney", "vrai2")
FD = os.path.join(D, "frames")
os.makedirs(FD, exist_ok=True)

GREEN = (77, 172, 0)
perso = Image.open(os.path.join(A, "perso_silhouette.png")).convert("RGBA")

# horloge dessinee (cadran blanc, style de la ref, sans main coupee)
def draw_clock():
    S = 220
    C = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(C)
    c = S // 2
    d.ellipse([10, 10, S - 10, S - 10], fill=(255, 255, 255, 255),
              outline=(20, 20, 20, 255), width=10)
    for m in range(12):
        a = math.radians(m * 30)
        x1, y1 = c + 82 * math.cos(a), c + 82 * math.sin(a)
        x2, y2 = c + 94 * math.cos(a), c + 94 * math.sin(a)
        d.line([x1, y1, x2, y2], fill=(20, 20, 20, 255), width=4)
    import math as _m  # (math deja importe en haut)
    ha = _m.radians((7 + 20 / 60) / 12 * 360 - 90)
    ma = _m.radians(20 / 60 * 360 - 90)
    d.line([c, c, c + 48 * _m.cos(ha), c + 48 * _m.sin(ha)],
           fill=(20, 20, 20, 255), width=9)
    d.line([c, c, c + 72 * _m.cos(ma), c + 72 * _m.sin(ma)],
           fill=(20, 20, 20, 255), width=7)
    d.ellipse([c - 9, c - 9, c + 9, c + 9], fill=(20, 20, 20, 255))
    return C

clk = draw_clock()

# liasse cartoon isometrique, style de la ref (pyramide de liasses a bande)
def draw_stack():
    S = Image.new("RGBA", (210, 160), (0, 0, 0, 0))
    d = ImageDraw.Draw(S)
    DK = (55, 130, 55, 255)
    LT = (190, 240, 160, 255)
    MD = (150, 215, 125, 255)
    SD = (128, 192, 108, 255)
    WH = (245, 245, 235, 255)

    def bundle(x, y, w=58, h=38, dep=13):
        d.polygon([(x, y), (x + w, y), (x + w + dep, y - dep),
                   (x + dep, y - dep)], fill=LT, outline=DK)
        d.polygon([(x + w, y), (x + w + dep, y - dep),
                   (x + w + dep, y - dep + h), (x + w, y + h)],
                  fill=SD, outline=DK)
        d.rectangle([x, y, x + w, y + h], fill=MD, outline=DK, width=2)
        d.rectangle([x + w // 2 - 8, y, x + w // 2 + 8, y + h],
                    fill=WH, outline=DK, width=2)

    for (x, y) in [(8, 105), (72, 105), (136, 105)]:
        bundle(x, y)
    for (x, y) in [(40, 62), (104, 62)]:
        bundle(x, y)
    bundle(72, 19)
    return S

stack = draw_stack()

CLK_C = (205, 460)   # centre horloge (repere ref)
MON_C = (525, 500)   # centre liasse
CLK_S = 130
MON_W = 120

def ease_out(t):
    t = max(0, min(1, t))
    return 1 - (1 - t) ** 3

def smooth(t):
    t = max(0, min(1, t))
    return t * t * (3 - 2 * t)

for f in range(N):
    t = f / FPS
    img = Image.new("RGBA", (W, H), GREEN + (255,))

    # personnage : glisse depuis le bas
    rise = ease_out(f / 30)
    img.alpha_composite(perso, (0, int((1 - rise) * 500)))

    # horloge : apparait (110 px comme la ref, flotte au-dessus de la paume)
    kc = ease_out((f - 30) / 14)
    if kc > 0:
        cw2 = int(110 * kc)
        if cw2 > 4:
            c2 = clk.resize((cw2, cw2), Image.LANCZOS)
            img.alpha_composite(
                c2, (int(CLK_C[0] - cw2 / 2), int(CLK_C[1] - c2.height / 2)))

    # liasse : apparait un peu apres
    km = ease_out((f - 45) / 14)
    if km > 0:
        m2 = stack.resize((max(4, int(120 * km)),
                           max(4, int(91 * km))), Image.LANCZOS)
        img.alpha_composite(
            m2, (int(MON_C[0] - m2.width / 2), int(MON_C[1] - m2.height / 2)))

    # ----- camera : zoom horloge puis panoramique argent -----
    # z : 1.0 -> 2.0 (t 2.0-3.5s), centre : horloge -> argent (t 3.5-5s)
    z = 1 + smooth((t - 2.0) / 1.5) * 1.0
    cx = CLK_C[0] + smooth((t - 3.5) / 1.5) * (MON_C[0] - CLK_C[0])
    cy = CLK_C[1] + smooth((t - 3.5) / 1.5) * (MON_C[1] - CLK_C[1])
    vw, vh = W / z, H / z
    x0 = min(max(cx - vw / 2, 0), W - vw)
    y0 = min(max(cy - vh / 2, 0), H - vh)
    view = img.crop((int(x0), int(y0), int(x0 + vw), int(y0 + vh)))
    view = view.resize((W, H), Image.LANCZOS)

    view.convert("RGB").save(os.path.join(FD, f"v2_{f:04d}.png"))

mp4 = os.path.join(D, "time_money_vrai.mp4")
ff = r"C:\Users\Hp\AppData\Local\Programs\Python\Python312\Lib\site-packages\imageio_ffmpeg\binaries\ffmpeg-win-x86_64-v7.1.exe"
subprocess.run([ff, "-y", "-framerate", str(FPS), "-i",
                os.path.join(FD, "v2_%04d.png"),
                "-c:v", "libx264", "-pix_fmt", "yuv420p", mp4],
               capture_output=True)
print("OK", mp4, os.path.getsize(mp4), "octets")
