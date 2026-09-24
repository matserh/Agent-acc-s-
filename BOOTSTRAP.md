# BOOTSTRAP — rendre un autre agent opérationnel (téléphone)

Objectif : un agent comme ARVYS, sur téléphone (Termux/Android), capable
des mêmes tâches. Ce dépôt contient tout le nécessaire.

## 1. Installer l'environnement (Termux)

```bash
pkg update && pkg install -y python ffmpeg git
pip install pillow numpy yt-dlp
```

Vérifier : `python -c "import PIL; print('PIL ok')"`.

## 2. Récupérer ce dépôt

```bash
git clone https://github.com/matserh/Agent-acc-s-.git
cd Agent-acc-s-
```

## 3. Lire dans l'ordre

1. `README.md` — carte du projet.
2. `docs/CAPACITES.md` — ce que tu dois savoir faire.
3. `docs/CORRECTIONS.md` — les règles (obligatoires).
4. `skills/fidelite-reference/SKILL.md` — protocole de rendu visuel.
5. `docs/ACCES-PC.md` — Verwarnung : chemins Windows à adapter
   (utilise une variable `BASE` vers ton dossier de travail).

## 4. Portabilité des outils (`tools/`)

| Dossier | Contenu | Téléphone ? |
|---|---|---|
| `tools/animations/` | scripts Python PIL + ffmpeg | OUI direct |
| `tools/curseurs/` | scripts PowerShell/.NET + parse .cur | NON (Windows only, référence) |
| `tools/fond-ecran/` | génération PIL + appli Windows | génération OUI, appli NON |

Règle d'or : les chemins absolus `C:\...` des scripts doivent être
remplacés par ton dossier local. Cherche `C:\` dans chaque script.

## 5. Premier test (valide ton setup)

```bash
cd tools/animations
python horloge.py   # doit produire horloge.mp4 en ~2 min
```

Si ça marche, tu es opérationnel comme ARVYS.
