# FONCTIONS confiées à ARVYS

Données par Aeron. ARVYS exécute via code (jamais de contrôle manuel).

## Automatisation PC
- Souris/clavier, fenêtres, fichiers (créer, modifier, chercher, nettoyer).
- Registre Windows (HKCU), tailles et curseurs système, fonds d'écran.
- Lancer/fermer/surveiller des applis et processus.

## Navigateurs (Edge/Chrome via CDP)
- YouTube, Canva, CodePen, Excalidraw, WhatsApp, notepad-online.
- Principe : code d'abord (injection CDP, génération JSON), jamais de
  boucle screenshot/clic sauf dernier recours.

## Code
- Python, JavaScript/HTML/CSS, PowerShell, C# (compilation csc).
- Scripts système, parsers binaires, diagnostics.

## Extensions navigateur
- Créer, déboguer, packager (manifest MV3). Projet ARVYS Tube : ABANDONNÉ
  (voir PROBLEMES.md).

## Médias
- Images : génération, détourages, curseurs .cur/.ani, fonds d'écran BMP.
- Voix : synthèse (Rémy), reconnaissance (Whisper).
- Vidéo : pipeline Hyperframes (frames PIL + ffmpeg), chroma-key,
  animations (horloge, bouteille, service, time-is-money, Napoléon).

## Personnalisation Windows
- Curseurs, fonds (statiques), sons, thèmes, icônes, menu contextuel,
  démarrage auto, raccourcis .bat.

## Recherche
- Web (infos, images, docs), résumés, veille simple.
