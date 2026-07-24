# Couleurs, taille des points et panneaux

!!! info "Traduction automatique"
    Cette traduction a été générée par un modèle de langage IA et peut contenir des inexactitudes.

Cette page explique comment le nuage de points est coloré, comment modifier la taille des
points, et comment replier les panneaux latéraux pour gagner de la place. Ces réglages ne
changent que l'**apparence** de l'enregistrement — ils ne modifient jamais vos données ni
vos étiquettes.

## Colorer par polarité

Chaque événement a une **polarité** : c'est soit un événement **ON** (la luminosité a
augmenté), soit un événement **OFF** (la luminosité a diminué). Event Label Studio colore
les événements **non étiquetés** selon leur polarité afin que vous puissiez lire la
structure de la scène.

<figure markdown="span">
  ![Le nuage de points coloré par polarité](../assets/11-color-polarity.png){ .glb }
  <figcaption>Colorer par polarité : les événements <strong>ON</strong> sont orange, les événements <strong>OFF</strong> sont bleus.</figcaption>
</figure>

| Polarité | Couleur |
| --- | --- |
| **ON** (luminosité augmentée) | Orange |
| **OFF** (luminosité diminuée) | Bleu |

Une fois que vous attribuez une étiquette à des événements, ceux-ci prennent la couleur de
cette **étiquette** au lieu des couleurs de polarité.

!!! note "Il n'y a pas d'option de coloration par le temps"
    Dans cette version, les événements non étiquetés sont colorés uniquement par
    **polarité**. Il n'y a pas de bascule pour les colorer par horodatage.

### Ajuster les couleurs de polarité

Deux réglages contrôlent l'apparence de la polarité. Ouvrez **Paramètres** depuis la barre
de menus et allez dans la section **Affichage**.

- **Couleur des non étiquetés** (Unlabelled colour) — un sélecteur de couleur pour les
  événements non étiquetés.
- **Contraste de polarité** (Polarity contrast) — un curseur qui rend les événements ON plus
  clairs et les événements OFF plus sombres, ce qui vous aide à les distinguer.

## Taille des points

Si les points semblent trop petits et clairsemés, ou trop grands et agglomérés, ajustez le
curseur **Taille des points** (Point size) de la **barre d'outils**.

<figure markdown="span">
  ![La barre d'outils montrant le curseur de taille des points](../assets/08-toolbar.png){ .glb }
  <figcaption>Le curseur <strong>Taille des points</strong> se trouve à droite de la barre d'outils.</figcaption>
</figure>

- Faites glisser le curseur vers la **gauche** pour des points plus petits, vers la
  **droite** pour des points plus grands.
- La plage va d'environ **×0,2** à **×3,0**.

!!! tip "Votre choix est mémorisé"
    La taille des points que vous définissez est **mémorisée d'une session à l'autre**, vous
    n'avez donc pas à la régler à nouveau à chaque ouverture de l'application.

## Replier les panneaux latéraux

Pour donner plus de place à la vue principale, vous pouvez replier le panneau de gauche ou
de droite.

1. Trouvez le petit bouton **‹** ou **›** sur le bord intérieur d'un panneau.
2. Cliquez dessus. → Le panneau se replie et la vue principale s'agrandit.
3. Cliquez à nouveau sur le même bouton pour ramener le panneau.

<figure markdown="span">
  ![Le panneau de gauche avec son bouton de repli](../assets/09-left-panel.png){ .glb }
  <figcaption>Les boutons <strong>‹</strong> et <strong>›</strong> sur les bords des panneaux replient les panneaux.</figcaption>
</figure>

!!! note "Où se trouve chaque réglage"
    - La **Taille des points** est sur la **barre d'outils**.
    - La **Couleur des non étiquetés** et le **Contraste de polarité** sont dans
      **Paramètres → Affichage**.
    - Le **panneau de gauche** lui-même ne contient que **Jeu de données**, **Statistiques**
      et **Étiquettes** — il n'y a aucune commande de couleur à l'intérieur.

---

Étape suivante : [Se déplacer dans le temps](time.md).
