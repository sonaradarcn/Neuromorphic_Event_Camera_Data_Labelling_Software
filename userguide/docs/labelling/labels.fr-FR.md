# Gérer les étiquettes

!!! info "Traduction automatique"
    Cette traduction a été générée par un modèle de langage IA et peut contenir des inexactitudes.

Une **étiquette** est une classe que vous attribuez aux événements — par exemple
« Vehicle », « Pedestrian » ou « Noise ». Cette page couvre tout ce qui concerne les
étiquettes : les créer, choisir celle qui est active, les appliquer à une sélection, les
effacer et lire les décomptes. Tout cela se passe dans la section **Étiquettes** du panneau
de gauche.

<figure markdown="span">
  ![Le panneau de gauche avec Jeu de données, Statistiques et Étiquettes](../assets/09-left-panel.png){ .glb }
  <figcaption>Le panneau de gauche. <strong>Étiquettes</strong> est en bas ; <strong>Statistiques</strong> est au-dessus.</figcaption>
</figure>

## Créer une étiquette

Les nouveaux projets démarrent **sans étiquette**, vous créez donc les vôtres.

1. Dans la section **Étiquettes**, cliquez sur la zone **Nouvelle étiquette…**.
2. Saisissez un nom de classe, par exemple `Vehicle`.
3. Appuyez sur ++enter++ (ou cliquez sur le **+**). → Une pastille colorée portant ce nom
   apparaît dans la liste.

<figure markdown="span">
  ![Le panneau de gauche après la création d'une étiquette Vehicle](../assets/15-labels-panel.png){ .glb }
  <figcaption>Une nouvelle étiquette « Vehicle ». Sa couleur est choisie automatiquement.</figcaption>
</figure>

Répétez l'opération pour ajouter autant de classes que nécessaire.

## Choisir l'étiquette active

L'étiquette **active** est celle qui est appliquée lorsque vous attribuez une sélection. Une
seule étiquette est active à la fois.

- **Cliquez sur une pastille** dans la liste des étiquettes pour l'activer, **ou**
- Appuyez sur ++1++, ++2++ ou ++3++ pour rendre active la **première**, la **deuxième** ou
  la **troisième** étiquette.

## Attribuer une étiquette à une sélection

Une fois que vous avez [sélectionné des événements](selection.md) et choisi l'étiquette
active :

- Appuyez sur ++enter++, **ou**
- Cliquez sur **Attribuer à la sélection** dans la section **Étiquettes**.

→ Les événements sélectionnés prennent la couleur de l'étiquette active. Le bouton affiche un
décompte entre parenthèses, par exemple **Attribuer à la sélection (1 240)**, vous indiquant
combien d'événements seront étiquetés.

## Effacer les étiquettes d'une sélection

Pour retirer les étiquettes des événements que vous avez sélectionnés :

- Appuyez sur ++delete++ ou ++backspace++, **ou**
- Cliquez sur **Effacer la sélection** dans la section **Étiquettes**.

→ Ces événements redeviennent **non étiquetés**. Cela ne supprime pas la classe d'étiquette
elle-même.

## Effacer toutes les étiquettes d'un coup

Pour effacer toutes les étiquettes de l'enregistrement entier, utilisez **Effacer toutes les
étiquettes**. L'application vous demande d'abord de confirmer :

> Chaque événement redevient non étiqueté.

!!! warning "Ceci affecte l'enregistrement entier"
    **Effacer toutes les étiquettes** retire les étiquettes de *chaque* événement, pas
    seulement de votre sélection. Ne l'utilisez que lorsque vous voulez recommencer
    l'étiquetage.

## Supprimer une classe d'étiquette

Pour retirer entièrement une classe de la liste, supprimez l'étiquette. L'application vous
demande de confirmer avec le nom de l'étiquette :

> Supprimer l'étiquette « Vehicle » ? Cette action est irréversible.

## Lire les décomptes

Deux endroits vous indiquent comment se déroule votre étiquetage.

### Statistiques (panneau de gauche)

La section **Statistiques** affiche :

- **Total** — le nombre total d'événements dans la fenêtre visible.
- **Non étiquetés** — combien d'entre eux n'ont encore aucune étiquette.

### Histogramme des étiquettes (panneau de droite)

L'**Histogramme des étiquettes** dans le panneau de droite affiche une barre pour chaque
classe, comptant les événements qui lui sont attribués. Il se met à jour au fur et à mesure
que vous étiquetez.

<figure markdown="span">
  ![L'histogramme des étiquettes rempli de décomptes](../assets/15b-label-histogram.png){ .glb }
  <figcaption>L'histogramme des étiquettes. Chaque barre compte les événements portant cette étiquette.</figcaption>
</figure>

## Inspecter un point unique

Avec l'outil **Panoramique** (Pan) actif, cliquez sur un événement unique pour voir ses
détails dans une info-bulle.

<figure markdown="span">
  ![Une info-bulle pour un événement unique](../assets/16-point-tooltip.png){ .glb }
  <figcaption>L'info-bulle d'un point unique affiche l'identifiant, l'étiquette et la polarité de l'événement.</figcaption>
</figure>

L'info-bulle affiche :

- **Identifiant de l'événement** (Event id) — le numéro de l'événement.
- **Étiquette** — son étiquette actuelle, le cas échéant.
- **Polarité** — **ON (1)** ou **OFF (0)**.

Elle propose également les actions **Centrer** (Focus), **Appliquer** (Apply) et **Effacer**
(Clear) pour ce point.

## Annuler et rétablir

Rien n'est permanent tant que vous n'avez pas exporté, l'étiquetage se prête donc sans risque
à l'expérimentation.

| Action | Comment |
| --- | --- |
| **Annuler** | ++ctrl+z++, le bouton Annuler de la barre d'outils, ou **Édition → Annuler**. |
| **Rétablir** | ++ctrl+y++, le bouton Rétablir de la barre d'outils, ou **Édition → Rétablir**. |

!!! tip "Tout est annulable"
    Chaque action d'étiquetage peut être annulée, y compris les modifications effectuées par
    l'assistant IA. Si quelque chose ne va pas, appuyez sur ++ctrl+z++ jusqu'à revenir à
    l'état souhaité.

---

Étape suivante : [Plages et filtres](filters.md) ou [Suivi par propagation](tracking.md).
