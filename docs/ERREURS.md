# ERREURS rencontrées (avec causes)

1. **Extension ARVYS Tube jamais active** : bouton invisible, Alt+P mort.
   Cause : jamais chargée dans Edge (pas de rechargement), pas le code.
2. **Overlay limité à l'onglet** : impossible d'avoir un player stylé
   hors YouTube (limite navigateur). Document PiP = seule vraie voie.
3. **Curseur moche** : polygone dessiné à la main, forme fausse.
4. **Fond noir curseur 40px** : frames PNG dans un .cur → Windows ignore
   l'alpha. Fix : format BMP brut + masque AND.
5. **Fond animé qui recouvre l'écran (×2)** : WorkerW mal accroché.
   Fix : fail-safe (quitter si échec) + kill-switch .bat.
6. **PIL `ImageChop`** : le module s'appelle `ImageChops`.
7. **Parse .cur** : les octets 6-7 d'une entrée = hotspot, pas le bpp
   (le bpp est dans le header BMP). PNG-dans-CUR : reconstruire offsets.
8. **PowerShell** : pas de parenthèses multi-args (`f($a, $b)` casse) ;
   scripts .ps1 lus en ANSI → accents corrompus (utiliser `[char]`).
9. **Wikimedia 429** : trop de requêtes → attendre, réduire, User-Agent.
10. **Pinterest 403** : scraping bloqué → yt-dlp pour télécharger.
11. **Time-is-money à l'aveugle** : construit sans voir la ref → raté.
12. **Billets verts mangés par chroma-key** : seuiller sur la couleur
    écran exacte, pas sur "vert".
13. **Surface liquide diagonale** : point local calibré pour une autre
    taille (560→340). Calibration par test rouge : marquer et regarder.
14. **Mauvais cadre bouche** : CAPBOX/mouth/hole codés en dur pour une
    taille, jamais recalibrés. Règle : constantes dérivées de la taille.
15. **Viewer qui ignore l'alpha** : vérifier par les pixels, pas l'aperçu.
