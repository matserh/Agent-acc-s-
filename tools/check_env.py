"""Valide l'environnement ARVYS : Python, PIL, numpy, ffmpeg, yt-dlp."""
import shutil
import sys

ok = True

def check(name, fn):
    global ok
    try:
        v = fn()
        print(f"OK   {name} : {v}")
    except Exception as e:
        ok = False
        print(f"RATE {name} : {e}")

def _pil():
    import PIL
    from PIL import Image
    Image.new("RGB", (8, 8))
    return "Pillow " + PIL.__version__

def _np():
    import numpy
    return "numpy " + numpy.__version__

def _ff():
    p = shutil.which("ffmpeg")
    if not p:
        import imageio_ffmpeg
        p = imageio_ffmpeg.get_ffmpeg_exe()
    return p

def _yt():
    import yt_dlp
    return "yt-dlp " + yt_dlp.version.__version__

check("python", lambda: sys.version.split()[0])
check("PIL", _pil)
check("numpy", _np)
check("ffmpeg", _ff)
check("yt-dlp", _yt)
print("ENVIRONNEMENT-OK" if ok else "ENVIRONNEMENT-INCOMPLET")
sys.exit(0 if ok else 1)
