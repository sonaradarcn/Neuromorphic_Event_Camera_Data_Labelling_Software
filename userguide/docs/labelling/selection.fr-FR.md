# Outils de sélection

!!! info "Traduction automatique"
    Cette traduction a été générée par un modèle de langage IA et peut contenir des inexactitudes.

L'étiquetage se fait toujours en deux étapes : d'abord vous **sélectionnez** un groupe
d'événements, puis vous leur **attribuez** une étiquette. Cette page couvre la première
étape — les outils permettant de choisir les événements que vous visez. L'attribution des
étiquettes est traitée dans [Gérer les étiquettes](labels.md).

## Les outils de la barre d'outils

Les outils de sélection se trouvent sur la **barre d'outils**. Cliquez sur un outil pour y
basculer, ou appuyez sur sa lettre de clavier.

<figure markdown="span">
  ![Les outils de sélection sur la barre d'outils](../assets/08-toolbar.png){ .glb }
  <figcaption>Les outils de sélection : <strong>Panoramique</strong>, <strong>Rectangle</strong>, <strong>Lasso</strong> et <strong>Baguette</strong>. L'outil <strong>Cercle</strong> apparaît dans la vue XY.</figcaption>
</figure>

| Outil | Touche | Où | Ce qu'il fait |
| --- | --- | --- | --- |
| **Panoramique** | — | 3D et XY | Celui par défaut. Déplace la vue ; un simple clic inspecte un point. |
| **Rectangle** | ++b++ | 3D et XY | Faites glisser un rectangle pour sélectionner les événements à l'intérieur. |
| **Cercle** | ++c++ | XY uniquement | Peignez une brosse circulaire sur les événements pour les sélectionner. |
| **Lasso** | ++l++ | 3D et XY | Dessinez une forme à main levée pour sélectionner les événements à l'intérieur. |
| **Baguette** | ++w++ | 3D uniquement | Fait croître une sélection à partir d'un seul clic. Voir [La baguette magique](wand.md). |

!!! note "Certains outils sont propres à une vue"
    L'outil **Cercle** n'apparaît que dans la vue **XY**, et la **Baguette** ne fonctionne
    que dans la vue **3D**. Si vous ne voyez pas un outil, changez d'abord de vue.

## Sélection au rectangle

1. Cliquez sur **Rectangle** (ou appuyez sur ++b++).
2. Faites glisser un rectangle sur les événements souhaités. → Les événements à l'intérieur
   sont sélectionnés et mis en surbrillance.

<figure markdown="span">
  ![Une sélection au rectangle sur le nuage 3D](../assets/12-box-selection.png){ .glb }
  <figcaption>Une sélection au rectangle. Tout ce qui se trouve à l'intérieur du rectangle est sélectionné.</figcaption>
</figure>

## Sélection au lasso

1. Cliquez sur **Lasso** (ou appuyez sur ++l++).
2. Dessinez un contour à main levée autour des événements souhaités, puis relâchez. → Les
   événements à l'intérieur de la forme sont sélectionnés.

<figure markdown="span">
  ![Une sélection au lasso sur le nuage](../assets/13-lasso-selection.png){ .glb }
  <figcaption>Une sélection au lasso suit la forme que vous dessinez — utile pour les contours délicats.</figcaption>
</figure>

## Sélection au cercle (XY uniquement)

1. Basculez vers la vue **XY**.
2. Cliquez sur **Cercle** (ou appuyez sur ++c++).
3. Réglez le curseur **Rayon** (Radius) pour choisir la taille de la brosse.
4. Faites glisser sur les événements pour les peindre dans la sélection.

## Combiner des sélections avec des modificateurs

Par défaut, chaque nouvelle sélection **remplace** la précédente. Maintenez une touche
pendant que vous sélectionnez pour les combiner à la place.

| Pendant la sélection… | Résultat |
| --- | --- |
| Clic / glissement simple | **Remplace** la sélection actuelle. |
| Maintenir ++shift++ | **Ajoute** à la sélection actuelle. |
| Maintenir ++ctrl++ | **Retire** de la sélection actuelle. |

!!! tip "Construire des objets délicats"
    Commencez par un rectangle grossier, puis maintenez ++shift++ pour ajouter les parties
    que vous avez manquées, et maintenez ++ctrl++ pour retirer ce que vous avez attrapé par
    erreur. (Sur un Mac, utilisez ++cmd++ à la place de ++ctrl++.)

## Sélectionner à travers la profondeur

Dans la vue 3D, une sélection dans l'espace-écran n'attrape normalement que les points les
plus proches de la caméra. Cochez la case **Traversant** (Through) pour que la sélection
atteigne **toute la profondeur** du nuage, attrapant également chaque point situé derrière
votre forme.

- **Traversant désactivé** — sélectionne uniquement les points visibles orientés vers
  l'avant.
- **Traversant activé** — sélectionne tout ce que la forme couvre, de l'avant à l'arrière.

## Commandes de sélection pratiques

| Commande | Comment | Ce qu'elle fait |
| --- | --- | --- |
| **Tout sélectionner** | ++ctrl+a++ ou **Édition → Tout sélectionner** | Sélectionne chaque événement visible. |
| **Désélectionner** | ++esc++ | Efface la sélection actuelle. |
| **Effacer la sélection** | Bouton **Effacer la sélection** (panneau de gauche) | Retire les étiquettes des événements sélectionnés. |

!!! warning "Désélectionner vs Effacer la sélection"
    ++esc++ ne fait que **désélectionner** — il relâche les événements mis en surbrillance et
    ne change aucune étiquette. **Effacer la sélection** **retire réellement les étiquettes**
    de ces événements. Voir [Gérer les étiquettes](labels.md).

---

Étape suivante : [La baguette magique](wand.md) ou [Gérer les étiquettes](labels.md).
