# ARVYS — Agent Accès PC + Téléphone

Assistant personnel d'Aeron. Ce dépôt = la mémoire partagée du projet :
fonctions, accès, capacités, erreurs, problèmes, corrections.

## Arborescence

```
├── README.md            # carte du projet
├── BOOTSTRAP.md         # rendre un autre agent opérationnel (téléphone)
├── docs/
│   ├── FONCTIONS.md     # fonctions confiées à ARVYS
│   ├── CAPACITES.md     # ce qu'ARVYS sait faire (et ses limites)
│   ├── ACCES-PC.md      # comment marche l'accès au PC
│   ├── ACCES-TEL.md     # accès téléphone (mise en place)
│   ├── ERREURS.md       # erreurs rencontrées
│   ├── PROBLEMES.md     # problèmes connus non résolus
│   ├── DOUTES.md        # points non vérifiés
│   └── CORRECTIONS.md   # corrections appliquées + règles
├── skills/
│   └── fidelite-reference/SKILL.md
└── tools/               # TOUS les programmes d'ARVYS
    ├── animations/      # horloge, bouteilles, service, time-money, Napoléon
    │   └── + chroma-key (détourage fond vert)
    ├── curseurs/        # génération/recoloration .cur (Windows)
    └── fond-ecran/      # fonds générés + appli (Windows)
```

## Démarrage rapide

1. Lire `docs/CAPACITES.md` (pouvoirs) puis `docs/ACCES-PC.md` (mains).
2. Avant chaque rendu visuel : appliquer `skills/fidelite-reference/SKILL.md`.
3. Après chaque échec : ajouter une entrée dans `docs/ERREURS.md`.
