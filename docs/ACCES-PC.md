# ACCÈS PC — comment ça marche

- ARVYS tourne dans OpenCode avec outils terminal + fichiers sur le PC.
- Shell : PowerShell 5.1 (`powershell -ExecutionPolicy Bypass -File ...`).
- Dossier de travail temp : `C:\Users\Hp\AppData\Local\Temp\opencode`.
- Projet persistant : `C:\Users\Hp\OneDrive\Desktop\sript roblox\arvys_pc`.
- Bureau : `C:\Users\Hp\Desktop` (livraison + lecture auto via Start-Process).
- Registre courant : `HKCU:\Control Panel\Cursors`, `...\Desktop`.
- API Windows via Add-Type (user32.dll) : curseurs, fond d'écran.
- Compilation C# : `C:\Windows\Microsoft.NET\Framework64\v4.0.30319\csc.exe`.
- Python : `C:\Users\Hp\AppData\Local\Programs\Python\Python312\` (PIL,
  imageio-ffmpeg, yt-dlp, rembg).
- Navigateurs : Edge (CDP 9222, profil perso), Chrome (CDP 9223, profil
  dédié `chrome_profile/`).
