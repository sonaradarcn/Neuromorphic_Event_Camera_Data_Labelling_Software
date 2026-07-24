# Se déplacer dans le temps

!!! info "Traduction automatique"
    Cette traduction a été générée par un modèle de langage IA et peut contenir des inexactitudes.

Un enregistrement de caméra événementielle n'est pas une image unique — il se déroule dans
le temps. Event Label Studio vous propose deux façons de vous déplacer dans ce temps :
l'outil **Défilement temporel** (Time scroll) dans la vue 3D, et la **barre de lecture**
dans la vue XY.

## Défilement temporel (vue 3D)

L'outil **Défilement temporel** vous permet de faire glisser un plan d'aperçu le long de
l'axe temporel du nuage 3D, afin de voir à quoi ressemble la scène à un moment choisi.

1. Dans la **barre d'outils**, cliquez sur **Défilement temporel** pour l'activer.
2. Déplacez la molette de la souris pour faire défiler **le long de l'axe T (temps)**. → Un
   **plan XY bleu** apparaît dans le nuage, montrant un aperçu de l'image à ce moment du
   temps.

<figure markdown="span">
  ![Le plan bleu de défilement temporel dans le nuage 3D](../assets/20-time-scroll.png){ .glb }
  <figcaption>Le plan de <strong>Défilement temporel</strong>. Le plan bleu marque le temps cible et prévisualise l'image à cet endroit.</figcaption>
</figure>

!!! tip
    L'indication à l'écran le résume : *« Activez, puis faites défiler le long de l'axe T —
    le temps cible s'affiche sous la forme d'un plan XY bleu avec un aperçu d'image. »*

## La barre de lecture (vue XY)

Basculez vers la vue **XY** et une **barre de lecture** apparaît en bas de la vue
principale. Elle lit l'enregistrement en avançant dans le temps comme une vidéo.

<figure markdown="span">
  ![La barre de lecture dans la vue XY](../assets/19-playback-bar.png){ .glb }
  <figcaption>La barre de lecture. C'est d'ici que vous lisez, avancez pas à pas et réglez la vitesse et la fenêtre.</figcaption>
</figure>

Les commandes sont :

| Commande | Ce qu'elle fait |
| --- | --- |
| **Lecture / Pause** | Démarre ou arrête la lecture. |
| **Aller au début** | Saute au début de l'enregistrement. |
| **Reculer d'un pas** | Recule d'une image. |
| **Avancer d'un pas** | Avance d'une image. |
| **Aller à la fin** | Saute à la fin de l'enregistrement. |
| **Vitesse** | La vitesse à laquelle la lecture s'exécute. |
| **Fenêtre** | La durée de chaque image affichée. |

### Lecture et pause au clavier

Appuyez sur ++space++ pour **Lire** ou **Mettre en pause** sans toucher à la souris.

!!! note "Espace ne fonctionne que dans le bon mode"
    Le raccourci ++space++ lit et met en pause uniquement lorsque vous êtes dans la vue
    **XY** avec l'outil **Panoramique** (Pan) actif. Si rien ne se passe, vérifiez le
    sélecteur de vue et la barre d'outils.

<figure markdown="span">
  ![La vue XY avec l'enregistrement en cours de lecture](../assets/07-project-xy.png){ .glb }
  <figcaption>Lecture dans la vue XY. Ajustez <strong>Vitesse</strong> et <strong>Fenêtre</strong> pour convenir à l'enregistrement.</figcaption>
</figure>

---

Étape suivante : [Outils de sélection](../labelling/selection.md).
