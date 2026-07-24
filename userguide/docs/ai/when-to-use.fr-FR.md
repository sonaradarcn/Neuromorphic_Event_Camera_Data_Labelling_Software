# Quand l'utiliser (et quand ne pas l'utiliser)

!!! info "Traduction automatique"
    Cette traduction a été générée par un modèle de langage IA et peut contenir des inexactitudes.

Le [mode IA](overview.md) est puissant sur le bon enregistrement et inutile sur le mauvais.
Cette page vous aide à décider avant de dépenser du temps — ou une part du budget de votre
assistant IA — dessus.

## Le guide de décision rapide

| Votre enregistrement | Mode IA ? | Pourquoi |
| --- | --- | --- |
| **Caméra statique (fixe)** | :material-check: Bon | Les objets restent immobiles sur un arrière-plan stable, ils sont donc faciles à séparer. |
| **Événements clairsemés** | :material-check: Bon | Chaque objet est un groupe net et distinct que l'étape de géométrie peut isoler. |
| **Les objets ressemblent à vos exemples étiquetés** | :material-check: Bon | La calibration compare les nouveaux objets à vos exemples, si bien que les objets d'apparence similaire sont bien étiquetés. |
| **Caméra en mouvement** | :material-close: Médiocre | Le mouvement de la caméra remplit l'image d'événements ; l'étape de géométrie fusionne tout ensemble. |
| **Événements denses** | :material-close: Médiocre | Les objets se touchent et se chevauchent, ils ne peuvent donc pas être distingués. |
| **Bruit important** | :material-close: Médiocre | Le bruit relie les objets en une seule masse. |

## Ce qui se passe sur un enregistrement médiocre

Le premier travail de l'IA est une **étape de géométrie** qui sépare l'enregistrement en
objets candidats. Sur les enregistrements denses ou à mouvement de caméra, cette étape **ne
peut pas** distinguer les objets — elle fusionne toute la scène en une seule masse. Quand
cela se produit, l'assistant **refuse d'étiqueter** plutôt que de deviner. C'est le
comportement correct et sûr.

!!! note "Refuser est une fonctionnalité, pas un échec"
    Un outil qui étiquetterait avec assurance des données qu'il ne peut pas séparer
    remplirait votre projet de mauvaises étiquettes. L'arrêt de l'assistant protège votre jeu
    de données.

## Que faire à la place

Sur un enregistrement mal adapté, étiquetez à la main. Les **outils manuels fonctionnent
toujours, à n'importe quelle densité** :

- [Rectangle, cercle et lasso](../labelling/selection.md) — sélectionnez directement
  n'importe quel groupe d'événements.
- [Suivi par propagation](../labelling/tracking.md) — suivez un objet à travers le temps.

Ce sont le principal moyen d'étiqueter ; la baguette et l'IA sont des raccourcis pour quand
les conditions le permettent.

## Une note sur le coût

!!! warning "L'assistant IA utilise son propre budget"
    Exécuter l'assistant prend un **temps** réel et, selon l'assistant, des **jetons**
    (tokens) de son propre budget. Sur un enregistrement mal adapté, cet effort est gaspillé
    parce que l'assistant refusera. Vérifiez d'abord le guide ci-dessus, et étiquetez à la
    main les enregistrements mal adaptés.

## Pages connexes

- [Ce que fait le mode IA](overview.md)
- [Exécuter une session d'étiquetage par IA](using.md)
- [La baguette magique](../labelling/wand.md#when-the-wand-works-and-when-it-does-not) — la
  même règle clairsemé-contre-dense s'applique.
