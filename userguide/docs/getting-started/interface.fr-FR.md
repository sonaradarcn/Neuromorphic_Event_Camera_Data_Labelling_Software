# L'interface en un coup d'œil

!!! info "Traduction automatique"
    Cette traduction a été générée par un modèle de langage IA et peut contenir des inexactitudes.

Cette page est une visite guidée de la fenêtre d'Event Label Studio. Une fois un projet
chargé, l'écran est divisé en une poignée de régions. Apprenez ici où se trouve chacune
d'elles, puis suivez les liens pour les détails complets.

<figure markdown="span">
  ![La fenêtre complète d'Event Label Studio avec un enregistrement chargé](../assets/06-project-3d.png){ .glb }
  <figcaption>La fenêtre entière avec un enregistrement ouvert. Les régions ci-dessous sont disposées autour de la vue centrale.</figcaption>
</figure>

## La barre de menus

Tout en haut de la fenêtre se trouve la **barre de menus** avec **Fichier**, **Édition** et
**Paramètres**.

<figure markdown="span">
  ![Le menu Fichier ouvert](../assets/02-menu-file.png){ .glb }
  <figcaption>Le menu <strong>Fichier</strong> : Importer, Projets récents, Exporter les étiquettes et plus encore.</figcaption>
</figure>

- **Fichier** — importer un enregistrement, ouvrir un **Projet récent**, gérer les projets,
  fermer le projet, exporter les étiquettes, et produire des vidéos, des captures d'écran ou
  des impressions.
- **Édition** — **Annuler**, **Rétablir**, **Tout sélectionner**, **Effacer la sélection**
  et **Peindre la plage**.
- **Paramètres** — ouvre la fenêtre Paramètres (Affichage, Général, Projets, MCP, Raccourcis
  et À propos).

<figure markdown="span">
  ![Le menu Édition ouvert](../assets/04-menu-edit.png){ .glb }
  <figcaption>Le menu <strong>Édition</strong> contient les commandes d'édition, chacune avec un raccourci clavier.</figcaption>
</figure>

Voir [Importer un enregistrement](../viewing/importing.md) et la
[Référence des paramètres](../settings/reference.md).

## La barre d'outils

Juste en dessous de la barre de menus se trouve la **barre d'outils**. C'est là que se
trouvent les outils de sélection et les commandes de vue.

<figure markdown="span">
  ![La barre d'outils dans la vue 3D](../assets/08-toolbar.png){ .glb }
  <figcaption>La barre d'outils 3D : Panoramique, Rectangle, Lasso, Baguette, Défilement temporel, le sélecteur de vue 3D | XY et le curseur de taille des points.</figcaption>
</figure>

Elle contient les outils de sélection **Panoramique** (Pan), **Rectangle** (Box), **Lasso**
et **Baguette** (Wand), l'outil **Défilement temporel** (Time scroll), le sélecteur de vue
**3D | XY** et le curseur **Taille des points** (Point size). Dans la vue **XY**, elle
affiche également un outil **Cercle** (Circle) et les boutons **Pivoter** (Rotate),
**Retourner Y** (Flip Y) et **Retourner X** (Flip X).

Voir [Outils de sélection](../labelling/selection.md) et
[Vues 3D et XY](../viewing/views.md).

## Le panneau de gauche

Le long du côté gauche se trouve le **panneau de gauche**. Il comporte trois sections.

<figure markdown="span">
  ![Le panneau de gauche montrant Jeu de données, Statistiques et Étiquettes](../assets/09-left-panel.png){ .glb }
  <figcaption>Le panneau de gauche : <strong>Jeu de données</strong>, <strong>Statistiques</strong> et <strong>Étiquettes</strong>.</figcaption>
</figure>

- **Jeu de données** (Dataset) — des informations sur l'enregistrement que vous avez ouvert.
- **Statistiques** (Statistics) — le nombre **Total** d'événements et combien sont
  **Non étiquetés**.
- **Étiquettes** (Labels) — créer des classes, choisir l'étiquette active, et attribuer ou
  effacer les étiquettes.

Voir [Gérer les étiquettes](../labelling/labels.md).

## La vue principale

La grande zone au centre est la **vue principale** — le nuage de points interactif. C'est là
que vous faites pivoter, zoomez et sélectionnez. Elle affiche soit le nuage **3D**, soit
l'image plate **XY**, selon le sélecteur de vue de la barre d'outils.

<figure markdown="span">
  ![La vue XY avec la barre de lecture](../assets/07-project-xy.png){ .glb }
  <figcaption>Le même enregistrement dans la vue plate <strong>XY</strong>, avec la barre de lecture en dessous.</figcaption>
</figure>

Voir [Vues 3D et XY](../viewing/views.md) et
[Couleurs, taille des points et panneaux](../viewing/display.md).

## Le panneau de droite

Le long du côté droit se trouve le **panneau de droite**.

<figure markdown="span">
  ![Le panneau de droite montrant Inspecteur, Histogramme des étiquettes et Plages et filtres](../assets/10-right-panel.png){ .glb }
  <figcaption>Le panneau de droite : l'<strong>Inspecteur</strong>, l'<strong>Histogramme des étiquettes</strong> et <strong>Plages et filtres</strong>.</figcaption>
</figure>

- **Inspecteur** (Inspector) — des détails sur la sélection ou le point actuel.
- **Histogramme des étiquettes** (Label Histogram) — combien d'événements portent chaque
  étiquette.
- **Plages et filtres** (Ranges & Filters) — limiter les événements affichés par temps,
  position ou polarité.

Voir [Plages et filtres](../labelling/filters.md).

!!! tip "Faire plus de place"
    Les deux panneaux latéraux peuvent être repliés à l'aide des petits boutons **‹** et
    **›** sur les bords des panneaux, ce qui donne plus d'espace à la vue principale. Voir
    [Couleurs, taille des points et panneaux](../viewing/display.md).

## La barre de lecture

Dans la vue **XY**, une **barre de lecture** apparaît en bas de la vue principale.

<figure markdown="span">
  ![La barre de lecture dans la vue XY](../assets/19-playback-bar.png){ .glb }
  <figcaption>La barre de lecture : lecture/pause, commandes pas à pas, vitesse et fenêtre temporelle.</figcaption>
</figure>

Utilisez-la pour lire l'enregistrement en avançant dans le temps, avancer image par image,
et régler la vitesse et la fenêtre de lecture. Voir
[Se déplacer dans le temps](../viewing/time.md).

## La barre d'état

Tout en bas de la fenêtre se trouve la **barre d'état**.

<figure markdown="span">
  ![Un gros plan sur la barre d'état](../assets/21-status-bar.png){ .glb }
  <figcaption>La barre d'état affiche des informations en direct, y compris la carte graphique utilisée.</figcaption>
</figure>

Elle affiche la carte graphique réellement utilisée et d'autres messages en direct. Tout à
gauche, une pastille d'état **MCP** apparaît lorsque l'assistant IA optionnel est configuré.

---

Étape suivante : [Importer un enregistrement](../viewing/importing.md).
