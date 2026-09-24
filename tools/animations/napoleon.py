import math, os, random, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

W, H, FPS = 1280, 720, 24
D = r"C:\Users\Hp\OneDrive\Desktop\sript roblox\arvys_pc\hyperframes\scripts\napoleon"
FD = os.path.join(D, "frames2")
os.makedirs(FD, exist_ok=True)
FD1 = os.path.join(D, "frames")

F_TITLE = ImageFont.truetype(os.path.join(D, "fonts", "Cinzel.ttf"), 84)
F_DATE = ImageFont.truetype(os.path.join(D, "fonts", "Cinzel.ttf"), 30)
F_SUB = ImageFont.truetype(os.path.join(D, "fonts", "Cormorant-Italic.ttf"), 36)

GOLD = (212, 175, 105)
CREAM = (246, 233, 201)
SOFT = (226, 211, 181)

def cover(im, w, h):
    s = max(w / im.width, h / im.height)
    im = im.resize((int(im.width * s + 0.5), int(im.height * s + 0.5)),
                   Image.BILINEAR)
    x = (im.width - w) // 2
    y = (im.height - h) // 2
    return im.crop((x, y, x + w, y + h))

def warm(im):
    g = im.convert("L")
    sep = Image.merge("RGB", (
        g.point(lambda v: min(255, int(v * 1.06))),
        g.point(lambda v: int(v * 0.90)),
        g.point(lambda v: int(v * 0.68))))
    return Image.blend(im, sep, 0.38)

ACTS = [
    dict(img="img_1.jpg", dur=4.0, z0=1.18, z1=1.00, px0=0.5, px1=0.5,
         date="1769 \u00b7 AJACCIO, CORSE", title="Naissance d'un aigle",
         sub="Napoleone Buonaparte r\u00eave de gloire"),
    dict(img="img_2.jpg", dur=4.0, z0=1.00, z1=1.18, px0=0.30, px1=0.70,
         date="1798 \u00b7 \u00c9GYPTE", title="Les Pyramides",
         sub="Quarante si\u00e8cles vous contemplent"),
    dict(img="img_3.jpg", dur=4.0, z0=1.00, z1=1.18, px0=0.5, px1=0.5,
         date="1804 \u00b7 NOTRE-DAME DE PARIS", title="Le Sacre",
         sub="Il se couronne Empereur"),
    dict(img="img_4.jpg", dur=4.0, z0=1.00, z1=1.18, px0=0.70, px1=0.30,
         date="1805 \u00b7 AUSTERLITZ", title="Le Soleil d'Austerlitz",
         sub="L'Europe \u00e0 ses pieds"),
    dict(img="img_5.jpg", dur=4.0, z0=1.00, z1=1.20, px0=0.5, px1=0.5,
         date="1815 \u00b7 WATERLOO", title="La chute",
         sub="1821 \u00b7 Sainte-H\u00e9l\u00e8ne, la l\u00e9gende demeure"),
]
END_DUR = 2.5

BW, BH = 1472, 828
bases = []
for a in ACTS:
    im = Image.open(os.path.join(D, a["img"])).convert("RGB")
    im = ImageEnhance.Contrast(warm(cover(im, BW, BH))).enhance(1.08)
    bases.append(im)

vm = Image.new("L", (320, 180), 0)
ImageDraw.Draw(vm).ellipse([-60, -60, 380, 240], fill=255)
vm = vm.resize((W, H), Image.BILINEAR)

rnds = random.Random(4)
grains = []
for _ in range(6):
    n = Image.effect_noise((W, H), 30)
    grains.append(Image.merge("RGBA", (n, n, n, n.point(lambda v: v // 7))))

dust = [(random.Random(100 + i).uniform(0, W),
         random.Random(200 + i).uniform(0, H),
         random.Random(300 + i).uniform(6, 20),
         random.Random(400 + i).uniform(1, 3)) for i in range(45)]

LEAK = Image.new("L", (400, 720), 0)
dl = ImageDraw.Draw(LEAK)
for x in range(400):
    dl.line([x, 0, x, 720], fill=int(90 * (1 - abs(x - 200) / 200)))

def spaced_w(d, txt, fnt, ls=6):
    w = 0
    for ch in txt:
        w += 14 if ch == " " else d.textlength(ch, font=fnt) + ls
    return w

def spaced(d, x, y, txt, fnt, fill, ls=6):
    for ch in txt:
        if ch == " ":
            x += 14
            continue
        d.text((x, y), ch, font=fnt, fill=fill)
        x += d.textlength(ch, font=fnt) + ls
    return x

def render_act(ai, p, gf):
    a = ACTS[ai]
    base = bases[ai]
    z = a["z0"] + (a["z1"] - a["z0"]) * p
    ww, hh = BW / z, BH / z
    cx = (a["px0"] + (a["px1"] - a["px0"]) * p) * (BW - ww) if BW > ww else 0
    cy = (BH - hh) / 2
    fr = base.crop((int(cx), int(cy), int(cx + ww), int(cy + hh)))
    fr = fr.resize((W, H), Image.BILINEAR)
    fr = Image.composite(fr, Image.new("RGB", (W, H), (0, 0, 0)), vm)

    # halo balayant (une fois par acte)
    lp = (p * 1.6 - 0.3)
    if -0.3 < lp < 1.3:
        lx = int(lp * (W + 400) - 200)
        leak = Image.new("RGB", (W, H), (255, 190, 120))
        m = Image.new("L", (W, H), 0)
        m.paste(LEAK, (lx - 200, 0))
        fr = Image.composite(
            Image.blend(fr, leak, 0.16), fr, m.point(lambda v: v // 3))

    # poussieres
    ds = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dd = ImageDraw.Draw(ds)
    for (x, y, sp, r) in dust:
        yy = (y - (gf * sp * 0.4 + ai * 137)) % H
        tw = 60 + int(50 * math.sin(gf * 0.15 + x))
        dd.ellipse([x - r, yy - r, x + r, yy + r],
                   fill=(255, 220, 160, tw))
    fr = Image.alpha_composite(fr.convert("RGBA"), ds)

    # texte : monte + fondu (doux, pas de pop)
    n = int(a["dur"] * FPS)
    tin = min(1, (p * n) / 16)
    tout = min(1, ((1 - p) * n) / 14 + 0.02)
    tk = tin * tin * (3 - 2 * tin)
    al = int(255 * max(0, min(tk, tout)))
    if al > 0:
        rise = int((1 - tk) * 26)
        tx = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        td = ImageDraw.Draw(tx)
        yb = H - 64 - 190 + rise
        dw = spaced_w(td, a["date"], F_DATE)
        x0 = (W - dw) / 2
        td.line([x0 - 90, yb + 20, x0 - 20, yb + 20],
                fill=GOLD + (al,), width=2)
        td.line([x0 + dw + 20, yb + 20, x0 + dw + 90, yb + 20],
                fill=GOLD + (al,), width=2)
        spaced(td, x0, yb, a["date"], F_DATE, GOLD + (al,))
        bb = td.textbbox((0, 0), a["title"], font=F_TITLE,
                         stroke_width=1)
        tw = bb[2] - bb[0]
        td.text(((W - tw) / 2, yb + 52), a["title"], font=F_TITLE,
                fill=CREAM + (al,), stroke_width=1,
                stroke_fill=(0, 0, 0, int(al * 0.6)))
        bb2 = td.textbbox((0, 0), a["sub"], font=F_SUB)
        sw = bb2[2] - bb2[0]
        td.text(((W - sw) / 2, yb + 158), a["sub"], font=F_SUB,
                fill=SOFT + (al,))
        fr = Image.alpha_composite(fr, tx)
    return fr.convert("RGB")

def render_end(p):
    fr = Image.new("RGB", (W, H), (10, 8, 12))
    al = int(255 * min(1, p * 3))
    if al > 0:
        tx = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        td = ImageDraw.Draw(tx)
        t1, t2 = "NAPOL\u00c9ON BONAPARTE", "1769 \u2013 1821"
        b1 = td.textbbox((0, 0), t1, font=F_TITLE, stroke_width=1)
        td.text(((W - (b1[2] - b1[0])) / 2, H / 2 - 100), t1, font=F_TITLE,
                fill=GOLD + (al,), stroke_width=1,
                stroke_fill=(0, 0, 0, int(al * 0.6)))
        dw = spaced_w(td, t2, F_DATE)
        spaced(td, (W - dw) / 2, H / 2 + 20, t2, F_DATE, SOFT + (al,))
        fr = Image.alpha_composite(fr.convert("RGBA"), tx).convert("RGB")
    return fr

XF = 12
bounds = []
g = 0
for a in ACTS:
    n = int(a["dur"] * FPS)
    bounds.append((g, g + n))
    g += n - XF
end_n = int(END_DUR * FPS)
TOTAL = g + XF + end_n

gf = 0
while gf < TOTAL:
    layers = []
    for ai, (s, e) in enumerate(bounds):
        if s <= gf < e:
            p = (gf - s) / (e - s)
            if gf >= e - XF and ai + 1 < len(bounds):
                w = (gf - (e - XF)) / XF
                p2 = (gf - bounds[ai + 1][0]) / (
                    bounds[ai + 1][1] - bounds[ai + 1][0])
                layers = [(ai, p, 1 - w), (ai + 1, max(0, p2), w)]
            else:
                layers = [(ai, p, 1.0)]
            break
    if not layers:
        pe = (gf - (g + XF)) / end_n
        fr = render_end(max(0, min(1, pe)))
    else:
        fr = None
        for (ai, p, wgt) in layers:
            r = render_act(ai, max(0, min(1, p)), gf)
            fr = r if fr is None else Image.blend(fr, r, wgt)
    d = ImageDraw.Draw(fr)
    d.rectangle([0, 0, W, 64], fill=(0, 0, 0))
    d.rectangle([0, H - 64, W, H], fill=(0, 0, 0))
    fr = Image.alpha_composite(
        fr.convert("RGBA"), grains[gf % 6]).convert("RGB")
    fr.save(os.path.join(FD, "np_%04d.png" % gf))
    gf += 1

print("frames:", TOTAL)
mp4 = os.path.join(D, "napoleon2.mp4")
ff = r"C:\Users\Hp\AppData\Local\Programs\Python\Python312\Lib\site-packages\imageio_ffmpeg\binaries\ffmpeg-win-x86_64-v7.1.exe"
subprocess.run([ff, "-y", "-framerate", str(FPS), "-i",
                os.path.join(FD, "np_%04d.png"),
                "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "22", mp4],
               capture_output=True)
print("OK", mp4, os.path.getsize(mp4), "octets")
