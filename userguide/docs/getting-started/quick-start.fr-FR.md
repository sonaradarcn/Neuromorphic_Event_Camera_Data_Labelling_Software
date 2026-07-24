# Démarrage rapide : vos premières étiquettes

!!! info "Traduction automatique"
    Cette traduction a été générée par un modèle de langage IA et peut contenir des inexactitudes.

Cette page vous guide dans l'étiquetage de votre tout premier objet, d'un démarrage à froid
jusqu'à un fichier enregistré, en une dizaine de **minutes**. Suivez chaque étape dans
l'ordre — rien n'est présumé acquis.

À la fin, vous aurez importé un enregistrement, créé une étiquette, sélectionné un objet,
attribué l'étiquette à celui-ci et exporté le résultat.

!!! note "Avant de commencer"
    Assurez-vous que l'application est [installée](installation.md) et
    [en cours d'exécution](launching.md). Vous devriez voir Event Label Studio ouvert dans
    votre navigateur à l'adresse **http://127.0.0.1:5173**.

## Étape 1 — Partir de l'écran vide

Lorsque l'application s'ouvre sans projet chargé, vous voyez une fenêtre presque vide avec
la barre de menus en haut.

<figure markdown="span">
  ![La fenêtre vide d'Event Label Studio avant le chargement d'un projet](../assets/01-landing-empty.png){ .glb }
  <figcaption>L'écran d'accueil. Tout commence à partir du menu <strong>Fichier</strong>.</figcaption>
</figure>

## Étape 2 — Importer un enregistrement

1. Cliquez sur **Fichier → Importer…** dans la barre de menus. → Un sélecteur de fichiers
   s'ouvre.
2. Choisissez l'un de vos enregistrements `.es` et confirmez. → Une boîte de dialogue
   **Nommer le projet** apparaît.
3. Saisissez un nom court pour ce projet, par exemple `my-first-project`, puis confirmez.

<figure markdown="span">
  ![La boîte de dialogue Nommer le projet demandant un nom de projet](../assets/05-name-project-dialog.png){ .glb }
  <figcaption>La boîte de dialogue <strong>Nommer le projet</strong>. Le nom est la façon dont vous retrouverez ce projet plus tard.</figcaption>
</figure>

!!! tip "Les noms créent des projets distincts"
    Importer le **même** enregistrement sous un **nom différent** crée un projet
    indépendant. Si vous saisissez un nom qui existe déjà, l'application vous l'indique :
    *« Un projet portant ce nom existe déjà — il sera ouvert au lieu d'être réimporté. »*

L'application charge maintenant l'enregistrement. Vous verrez de brefs messages de
progression tels que *« Ouverture du jeu de données »*, *« Chargement des points »* et
*« Construction des tampons GPU »*, avec le temps écoulé affiché. Cela peut prendre un
moment pour les enregistrements volumineux.

## Étape 3 — Regarder votre enregistrement en 3D

Lorsque le chargement se termine, votre enregistrement apparaît sous la forme d'un nuage de
points dans la **vue 3D**. Chaque point est un événement unique, positionné selon sa
position horizontale (x), sa position verticale (y) et le temps (t).

<figure markdown="span">
  ![Un enregistrement chargé dans la vue 3D](../assets/06-project-3d.png){ .glb }
  <figcaption>Un enregistrement affiché sous forme de nuage de points 3D. Le temps s'étend le long d'un axe, si bien que les objets en mouvement apparaissent comme des traînées.</figcaption>
</figure>

Pour vous déplacer autour du nuage :

- **Pivoter (orbiter) :** maintenez le bouton gauche de la souris enfoncé et faites glisser.
- **Zoomer :** faites tourner la molette de la souris.
- **Panoramique :** faites glisser avec le bouton central de la souris.

Faites tourner le nuage jusqu'à ce que vous puissiez repérer un objet en mouvement — il
ressemble généralement à une traînée diagonale de points.

## Étape 4 — Créer une étiquette

Les nouveaux projets démarrent **sans étiquette**, vous créez donc la première vous-même.

1. Regardez le **panneau de gauche**. Trouvez la section **Étiquettes** près du bas.
2. Cliquez sur la zone **Nouvelle étiquette…**, saisissez un nom de classe tel que
   `Vehicle`, puis appuyez sur ++enter++. → Une pastille colorée nommée « Vehicle »
   apparaît dans la liste.

<figure markdown="span">
  ![Le panneau de gauche montrant une nouvelle étiquette Vehicle](../assets/15-labels-panel.png){ .glb }
  <figcaption>Le panneau de gauche après la création d'une étiquette « Vehicle ». Sa couleur est attribuée automatiquement.</figcaption>
</figure>

L'étiquette que vous venez de créer est maintenant l'étiquette **active** — celle qui sera
appliquée lorsque vous attribuez une sélection.

## Étape 5 — Sélectionner l'objet

1. Dans la **barre d'outils**, cliquez sur l'outil **Rectangle** (Box) (ou appuyez sur
   ++b++).
2. Faites glisser un rectangle autour de l'objet que vous avez trouvé à l'étape 3. → Les
   points à l'intérieur prennent la surbrillance de sélection.

<figure markdown="span">
  ![Une sélection au rectangle tracée sur une partie du nuage 3D](../assets/12-box-selection.png){ .glb }
  <figcaption>Une sélection au rectangle. Seuls les points à l'intérieur du rectangle sont sélectionnés.</figcaption>
</figure>

!!! tip "Des points manquants ?"
    Maintenez ++shift++ et faites glisser à nouveau pour **ajouter** d'autres points à la
    sélection. Maintenez ++ctrl++ et faites glisser pour **retirer** des points. Un simple
    glissement remplace la sélection.

## Étape 6 — Attribuer l'étiquette

Avec votre objet sélectionné, attribuez-lui l'étiquette « Vehicle » :

- Appuyez sur ++enter++, **ou**
- Cliquez sur le bouton **Attribuer à la sélection** (Assign Selected) dans la section
  **Étiquettes**.

→ Les points sélectionnés prennent la couleur de l'étiquette. Vous venez d'étiqueter votre
premier objet.

## Étape 7 — Vérifier l'histogramme des étiquettes

Ouvrez le **panneau de droite** et regardez l'**Histogramme des étiquettes** (Label
Histogram). Il indique combien d'événements portent désormais chaque étiquette.

<figure markdown="span">
  ![L'histogramme des étiquettes montrant les décomptes pour l'étiquette Vehicle](../assets/15b-label-histogram.png){ .glb }
  <figcaption>L'histogramme des étiquettes. Chaque barre compte les événements attribués à cette étiquette.</figcaption>
</figure>

La section **Statistiques** du panneau de gauche se met également à jour, affichant le
nombre **Total** d'événements et combien sont encore **Non étiquetés**.

## Étape 8 — Une erreur ? Annuler

Si vous avez étiqueté les mauvais points, appuyez sur ++ctrl+z++ pour **Annuler**. Appuyez
à nouveau pour reculer davantage. Pour rétablir, appuyez sur ++ctrl+y++. Chaque action
d'étiquetage peut être annulée, alors n'hésitez pas à expérimenter.

## Étape 9 — Exporter vos étiquettes

Lorsque vous êtes satisfait, exportez vos étiquettes dans un fichier. (Votre étiquetage est
conservé automatiquement dans le projet au fur et à mesure ; l'exportation produit un
fichier utilisable ailleurs.)

1. Cliquez sur **Fichier → Exporter les étiquettes…**. → La boîte de dialogue d'exportation
   s'ouvre.
2. Cochez les formats souhaités : **.npz (étiquettes)**, **.ply (nuage de points)** ou
   **.csv (table)**.
3. Confirmez l'exportation.

!!! note "À propos du raccourci clavier"
    Le menu affiche ++ctrl+e++ à côté de **Exporter les étiquettes…**, mais ce raccourci
    n'est pas actif dans cette version. Utilisez toujours **Fichier → Exporter les
    étiquettes…** depuis le menu.

Voilà la boucle complète : **importer → étiqueter → exporter**. Félicitations !

## Où aller ensuite

<div class="grid cards" markdown>

-   :material-view-dashboard-outline: __Apprendre l'écran__

    Une visite guidée de chaque partie de la fenêtre. Voir
    [L'interface en un coup d'œil](interface.md).

-   :material-cursor-default-click: __Plus de façons de sélectionner__

    Outils rectangle, cercle et lasso, plus les modificateurs d'ajout/soustraction. Voir
    [Outils de sélection](../labelling/selection.md).

-   :material-tag-multiple: __Travailler avec plusieurs étiquettes__

    Créez des classes, basculez entre elles et gérez-les. Voir
    [Gérer les étiquettes](../labelling/labels.md).

-   :material-auto-fix: __Étiqueter un objet entier en un clic__

    La baguette magique fait croître une sélection à partir d'un seul point. Voir
    [La baguette magique](../labelling/wand.md).

</div>
