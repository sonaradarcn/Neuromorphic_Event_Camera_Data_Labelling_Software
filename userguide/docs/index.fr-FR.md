# Event Label Studio — Guide de l'utilisateur

!!! info "Traduction automatique"
    Cette traduction a été générée par un modèle de langage IA et peut contenir des inexactitudes.

Bienvenue ! **Event Label Studio** (ELS) est un outil permettant d'**étiqueter les
enregistrements de caméras événementielles**. Il vous permet d'attribuer une étiquette à
chaque événement d'un enregistrement — par exemple « voiture », « piéton » ou « bruit » —
en présentant l'enregistrement sous la forme d'un nuage de points tridimensionnel
interactif que vous pouvez faire pivoter, sélectionner et peindre.

Ce guide s'adresse aux personnes qui n'ont **jamais utilisé le logiciel auparavant**.
Chaque tâche est décomposée en petites étapes numérotées, et la plupart des écrans sont
illustrés par une image. Aucune connaissance en programmation n'est nécessaire pour le
suivre.

<figure markdown="span">
  ![Event Label Studio affichant un enregistrement dans la vue 3D](assets/06-project-3d.png){ .glb }
  <figcaption>Event Label Studio avec un enregistrement chargé dans la vue 3D.</figcaption>
</figure>

## Le principe, en trois animations

<figure class="anim-figure" markdown="span">
  <iframe class="anim" src="../assets/anim/m9-sensor.html" title="Animation : qu'est-ce qu'une caméra neuromorphique" loading="lazy"></iframe>
  <figcaption>Une caméra ordinaire lit tout le capteur au rythme d'une horloge. Une caméra neuromorphique non : chaque pixel surveille sa propre luminosité et ne signale, seul et à la microseconde près, que le moment où cette luminosité change.</figcaption>
</figure>

<figure class="anim-figure" markdown="span">
  <iframe class="anim" src="../assets/anim/m1-concept.html" title="Animation : pourquoi l'axe temporel compte" loading="lazy"></iframe>
  <figcaption>Aplatissez un enregistrement en une image et les deux objets se confondent ; rendez aux événements leur axe temporel et ils se séparent en deux couches.</figcaption>
</figure>

<figure class="anim-figure" markdown="span">
  <iframe class="anim" src="../assets/anim/m8-workflow.html" title="Animation : une session d'annotation, du début à la fin" loading="lazy"></iframe>
  <figcaption>Une session complète : charger un enregistrement, définir les classes, filtrer, choisir la méthode d'annotation, vérifier, exporter.</figcaption>
</figure>

Les trois animations se lancent seules et bouclent. Cliquez pour mettre en pause ou reprendre.

## Que pouvez-vous faire avec ?

<div class="grid cards" markdown>

-   :material-cursor-default-click: __Sélectionner et étiqueter les événements à la main__

    Dessinez des rectangles, des cercles ou des formes au lasso autour de groupes
    d'événements et attribuez-leur une étiquette. Voir
    [Outils de sélection](labelling/selection.md).

-   :material-auto-fix: __Étiqueter un objet entier en un clic__

    La **baguette magique** (magic wand) fait croître une sélection à partir d'un seul clic
    pour couvrir un objet en mouvement entier. Voir [La baguette magique](labelling/wand.md).

-   :material-motion-play: __Suivre un objet dans le temps__

    Le **suivi par propagation** (propagation tracking) suit un objet tout au long de
    l'enregistrement, ce qui vous évite de le resélectionner à chaque image. Voir
    [Suivi par propagation](labelling/tracking.md).

-   :material-robot-happy: __Laisser un assistant IA vous aider__

    Le **mode IA** optionnel apprend à partir des étiquettes que vous avez déjà créées et
    étiquette le reste à votre place. Voir [Ce que fait le mode IA](ai/overview.md).

-   :material-export: __Exporter pour l'apprentissage automatique__

    Enregistrez vos étiquettes au format `.npz`, `.ply` ou `.csv`, prêtes à entraîner un
    modèle. Voir [Exporter les étiquettes et les données](projects/export.md).

</div>

## Nouveau ici ? Commencez par ceci

1. [Prérequis et installation](getting-started/installation.md) — ce dont vous avez besoin
   et comment l'installer.
2. [Lancer l'application](getting-started/launching.md) — comment démarrer le logiciel.
3. [Démarrage rapide : vos premières étiquettes](getting-started/quick-start.md) —
   étiquetez votre premier objet en une dizaine de minutes.
4. [L'interface en un coup d'œil](getting-started/interface.md) — une visite guidée de
   chaque partie de l'écran.

!!! tip "Comment lire ce guide"
    Les pages sont regroupées en haut de la page (**Démarrage**, **Visualiser les
    données**, **Étiquetage**, et ainsi de suite). Au sein de chaque groupe, parcourez les
    pages dans l'ordre la première fois. Plus tard, vous pourrez accéder directement à la
    fonctionnalité dont vous avez besoin à l'aide de la zone de recherche en haut.

!!! note "Une note sur la terminologie"
    Tout ce sur quoi vous cliquez est écrit en **gras**, par exemple **Fichier → Importer…**.
    Les touches sur lesquelles vous appuyez sont indiquées comme ++ctrl+z++. Le texte exact
    affiché à l'écran est écrit entre « guillemets ».
