# Vues 3D et XY

!!! info "Traduction automatique"
    Cette traduction a été générée par un modèle de langage IA et peut contenir des inexactitudes.

Event Label Studio affiche votre enregistrement de deux façons : un nuage de points **3D**
que vous pouvez faire pivoter librement, et une image plate **XY** qui ressemble à une image
de caméra normale. Vous basculez entre les deux à tout moment, et vos étiquettes restent
exactement les mêmes dans les deux.

## Basculer entre 3D et XY

Le sélecteur **3D | XY** se trouve sur le côté droit de la **barre d'outils**.

<figure markdown="span">
  ![La barre d'outils dans la vue 3D](../assets/08-toolbar.png){ .glb }
  <figcaption>La barre d'outils en <strong>3D</strong>. Le sélecteur de vue est à droite, à côté du curseur de taille des points.</figcaption>
</figure>

- Cliquez sur **3D** pour voir le nuage de points complet avec le temps comme axe.
- Cliquez sur **XY** pour voir le plan d'image plat.

## La vue 3D

Dans la vue 3D, l'enregistrement est un nuage de points. Chaque point est un événement,
placé selon sa position horizontale (x), sa position verticale (y) et le **temps** (t).
Comme le temps est un axe, un objet en mouvement apparaît comme une **traînée** parcourant
le nuage — ce qui facilite la visualisation et la sélection d'objets entiers.

<figure markdown="span">
  ![Un enregistrement dans la vue 3D](../assets/06-project-3d.png){ .glb }
  <figcaption>La vue 3D. Les objets en mouvement apparaissent comme des traînées diagonales parce que le temps est l'un des axes.</figcaption>
</figure>

Pour vous déplacer autour du nuage, utilisez l'outil **Panoramique** (Pan) (celui par
défaut) et votre souris :

| Action | Comment |
| --- | --- |
| **Orbiter (pivoter)** | Maintenez le bouton gauche de la souris enfoncé et faites glisser. |
| **Panoramique (glisser)** | Faites glisser avec le bouton central de la souris. |
| **Zoomer** | Faites tourner la molette de la souris. |

!!! tip "Perdu vos repères ?"
    Faites pivoter lentement. Il est utile d'orbiter un peu, puis de zoomer, puis d'orbiter
    à nouveau, plutôt que de faire tourner le nuage rapidement.

## La vue XY

La vue **XY** aplatit le nuage sur le plan d'image, de sorte qu'il ressemble à une image de
la caméra. Le temps n'est plus un axe ici ; à la place, vous vous déplacez dans le temps
avec la **barre de lecture** en bas.

<figure markdown="span">
  ![Un enregistrement dans la vue XY avec la barre de lecture](../assets/07-project-xy.png){ .glb }
  <figcaption>La vue XY. Elle ressemble à une image de caméra, avec la barre de lecture en dessous.</figcaption>
</figure>

La vue XY est le meilleur endroit pour **lire** l'enregistrement et pour utiliser l'outil
**Cercle** (Circle) et le [suivi par propagation](../labelling/tracking.md). Voir
[Se déplacer dans le temps](time.md) pour les commandes de lecture.

## Orienter l'image XY

Si l'enregistrement apparaît pivoté ou en miroir, la barre d'outils **XY** dispose de
boutons supplémentaires pour le corriger. Ceux-ci ne changent que la façon dont l'image est
*affichée* — ils n'altèrent pas vos données ni vos étiquettes.

<figure markdown="span">
  ![La barre d'outils XY avec Cercle, Pivoter, Retourner Y et Retourner X](../assets/08b-toolbar-xy.png){ .glb }
  <figcaption>La barre d'outils XY ajoute l'outil <strong>Cercle</strong> et les commandes <strong>Pivoter</strong>, <strong>Retourner Y</strong> et <strong>Retourner X</strong>.</figcaption>
</figure>

| Commande | Ce qu'elle fait |
| --- | --- |
| **Pivoter** | Fait tourner l'image de **0°, 90°, 180°** ou **270°**. |
| **Retourner Y** | Met l'image en miroir de haut en bas. |
| **Retourner X** | Met l'image en miroir de gauche à droite. |

!!! note
    Ces commandes d'orientation ne se trouvent que sur la barre d'outils **XY**. Basculez
    d'abord vers XY si vous ne les voyez pas.

---

Étape suivante : [Couleurs, taille des points et panneaux](display.md).
