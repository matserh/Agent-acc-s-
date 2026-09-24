import os
from PIL import Image, ImageFilter

D = r"C:\Users\Hp\OneDrive\Desktop\sript roblox\arvys_pc\hyperframes\scripts\timemoney\ref"
OUT = os.path.join(D, "assets")
os.makedirs(OUT, exist_ok=True)

def key_green(im):
    px = im.load()
    w, h = im.size
    mask = Image.new("L", (w, h), 255)
    mp = mask.load()
    for y in range(h):
        for x in range(w):
            r, g, b = px[x, y][:3]
            if g > 90 and g > r * 1.25 and g > b * 1.15:
                mp[x, y] = 0
    mask = mask.filter(ImageFilter.GaussianBlur(1))
    im.putalpha(mask)
    return im

# personnage seul (frame sans accessoires)
p = Image.open(os.path.join(D, "vue_05.png")).convert("RGBA")
p = key_green(p)
p.save(os.path.join(OUT, "perso_silhouette.png"))

# horloge (main gauche) + argent (main droite) depuis frame complete
full = Image.open(os.path.join(D, "vue_10.png")).convert("RGBA")
clk = full.crop((140, 350, 360, 570))
clk = key_green(clk)
clk.save(os.path.join(OUT, "horloge_ref.png"))
mon = full.crop((590, 390, 720, 550))
mon = key_green(mon)
mon.save(os.path.join(OUT, "argent_ref.png"))
print("assets-ok")
