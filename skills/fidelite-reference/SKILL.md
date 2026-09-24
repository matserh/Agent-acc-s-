# Skill : fidélité-référence

> Quand on reproduit une animation/visuel existant : finir PROCHE de la
> référence, pas "même esprit". Créé après l'échec Time-is-Money (09/2026).

## Règle 0 — Voir avant de faire

- Ne JAMAIS construire d'après un titre ou une description. Obtenir le
  média source réel (yt-dlp, download direct, capture) et le REGARDER
  (extraire des frames à plusieurs moments : début, milieu, fin).
- Si la source est inaccessible : le DIRE et demander le fichier au lieu
  d'inventer. Travailler à l'aveugle est interdit.

## Règle 1 — Chorégraphie d'abord

Avant tout code, noter sur la référence : format (portrait/paysage),
durée, ordre d'apparition des éléments, mouvements de caméra (zoom,
panoramique), entrées/sorties. Coder LA CHORÉGRAPHIE, pas des éléments
isolés.

## Règle 2 — Mesurer, pas estimer

- Échantillonner les couleurs exactes (pipette pixel, pas "vert gazon").
- Mesurer tailles et positions en pixels sur les frames de référence.
- Comparer numériquement (comptage de pixels par zone) plutôt qu'à l'œil
  sur des miniatures.

## Règle 3 — Style : photo avec photo, vectoriel avec vectoriel

- Ne pas mélanger assets photo et dessin dans la même scène.
- Ne pas repeindre par-dessus une photo (aplat = effet "chocolat").
  Préférer assombrir/révéler la photo d'origine.
- Détourage : vérifier l'alpha par les pixels, pas par l'aperçu (les
  viewers affichent parfois le RGB des zones transparentes).

## Règle 4 — Mouvement sobre (profil utilisateur)

- PAS de pop-in avec dépassement (ease-back) : ça sonne "généré par IA".
- Entrées : fondu, glissade ease-out. Boucles : flottement subtil.
- Lire `README.md` (profil utilisateur) AVANT chaque rendu : il contient
  les goûts validés et les pièges déjà payés.

## Règle 5 — Vérification avant livraison (obligatoire)

1. Extraire 3+ frames du rendu (début/milieu/fin).
2. Les regarder VRAIMENT (outil lecture image), pas supposer.
3. Comparer côte à côte avec la référence : composition, tailles,
   positions, couleurs, mouvement.
4. Seulement ensuite : copier sur le Bureau + lancer la lecture.

## Règle 6 — Nettoyage

- Supprimer frames temporaires et versions ratées après livraison.
- Garder : source de référence, assets finaux, script final, MP4 final.
