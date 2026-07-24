# Importer un enregistrement

!!! info "Traduction automatique"
    Cette traduction a été générée par un modèle de langage IA et peut contenir des inexactitudes.

Avant de pouvoir étiqueter quoi que ce soit, vous devez faire entrer un enregistrement dans
Event Label Studio. Cela s'appelle **importer**. Vous le faites une fois par enregistrement ;
ensuite, l'enregistrement devient un **projet** que vous pouvez rouvrir à tout moment.

!!! note "Où se trouvent les enregistrements"
    Event Label Studio lit les enregistrements `.es` depuis le dossier
    `event_camera_get_started/recordings/` à l'intérieur du projet. Si votre enregistrement
    ne s'y trouve pas encore, voir
    [Prérequis et installation](../getting-started/installation.md#step-5-add-your-recordings).

## Importer un enregistrement

1. Cliquez sur **Fichier → Importer…** dans la barre de menus. → Un sélecteur de fichiers
   s'ouvre.

    <figure markdown="span">
      ![Le menu Fichier ouvert avec Importer en surbrillance](../assets/02-menu-file.png){ .glb }
      <figcaption>Le menu <strong>Fichier</strong>. Commencez chaque importation ici.</figcaption>
    </figure>

2. Choisissez l'enregistrement `.es` souhaité et confirmez. → Une boîte de dialogue
   **Nommer le projet** apparaît.
3. Saisissez un nom pour le projet, puis confirmez.

<figure markdown="span">
  ![La boîte de dialogue Nommer le projet](../assets/05-name-project-dialog.png){ .glb }
  <figcaption>La boîte de dialogue <strong>Nommer le projet</strong>. Le nom identifie ce projet dans l'application.</figcaption>
</figure>

## Comment fonctionnent les noms et les projets

Le nom que vous saisissez fait plus qu'étiqueter le projet — il décide si vous créez un
nouveau projet ou si vous en ouvrez un existant.

| Ce que vous saisissez | Ce qui se passe |
| --- | --- |
| Un **nouveau** nom | Un projet neuf et indépendant est créé. |
| Le **même** enregistrement sous un **nom différent** | Un projet **distinct** est créé, avec ses propres étiquettes. |
| Un nom qui **existe déjà** | Le projet existant est **ouvert à la place** d'être réimporté. |

!!! tip "Deux tentatives d'étiquetage, un enregistrement"
    Comme le même enregistrement sous un nom différent crée un projet distinct, vous pouvez
    conserver côte à côte deux tentatives d'étiquetage indépendantes des mêmes données.

Lorsque vous saisissez un nom déjà pris, l'application vous le dit clairement :

> Un projet portant ce nom existe déjà — il sera ouvert au lieu d'être réimporté.

## Les nouveaux projets démarrent vides

Un projet nouvellement importé n'a **aucune étiquette prédéfinie** — le schéma d'étiquettes
est vide. Vous créez votre première classe vous-même dans la section **Étiquettes** du
panneau de gauche. Voir [Gérer les étiquettes](../labelling/labels.md).

## Ce que vous voyez pendant le chargement

L'ouverture d'un enregistrement prend un moment, surtout pour les gros. L'application
affiche une série de brefs messages de progression pour que vous sachiez qu'elle travaille :

- *« Ouverture du jeu de données »*
- *« Chargement des points »*
- *« Démarrage de la tâche de cache du backend »*
- *« Construction des tampons GPU »*
- *« Cache prêt »*

Le **temps écoulé** est affiché à côté. Une fois terminé, votre enregistrement apparaît dans
la vue 3D.

!!! warning "Les gros enregistrements sont plus lents"
    Les enregistrements allant jusqu'à environ **20 millions d'événements** restent
    confortablement interactifs. Les enregistrements beaucoup plus volumineux s'ouvriront
    toujours, mais leur chargement et les déplacements y sont plus lents.

## Rouvrir un projet plus tard

Vous n'importez pas un enregistrement deux fois. Pour revenir à un projet que vous avez déjà
créé, utilisez le sous-menu **Projets récents**.

1. Cliquez sur **Fichier → Projets récents**. → Un sous-menu répertorie chaque projet que
   l'application peut trouver.

    <figure markdown="span">
      ![Le sous-menu Projets récents](../assets/03-menu-recent.png){ .glb }
      <figcaption>Le sous-menu <strong>Projets récents</strong> répertorie vos projets ouvrables.</figcaption>
    </figure>

2. Cliquez sur le projet souhaité. → Il s'ouvre immédiatement.

Si vous n'avez encore créé aucun projet, le sous-menu affiche simplement **(vide)**. Vous
pouvez nettoyer la liste avec **Effacer les projets récents**.

!!! note "Gérer les projets en profondeur"
    Pour renommer, exporter, afficher dans un dossier ou supprimer un projet, utilisez le
    **Gestionnaire de projets** (**Fichier → Gestionnaire de projets…**). Voir
    [Le Gestionnaire de projets](../projects/manager.md).

---

Étape suivante : [Vues 3D et XY](views.md).
