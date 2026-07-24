# Exporter les étiquettes et les données

!!! info "Traduction automatique"
    Cette traduction a été générée par un modèle de langage IA et peut contenir des inexactitudes.

Une fois que vous avez étiqueté un enregistrement, l'**exportation** transforme votre travail
en fichiers utilisables ailleurs — par exemple pour entraîner un modèle d'apprentissage
automatique ou pour ouvrir le nuage de points dans un autre programme.

<figure markdown="span">
  ![La boîte de dialogue Exporter les étiquettes avec les cases de type de fichier et les options de sous-échantillonnage](../assets/23-export-dialog.png){ .glb }
  <figcaption>La boîte de dialogue Exporter les étiquettes.</figcaption>
</figure>

## Ouvrir la boîte de dialogue d'exportation

Dans la barre de menus, cliquez sur **Fichier → Exporter les étiquettes…**. La boîte de
dialogue Exporter les étiquettes apparaît.

!!! note "Utilisez le menu"
    Le raccourci ++ctrl+e++ n'est pas relié dans cette version. Ouvrez plutôt la boîte de
    dialogue d'exportation depuis **Fichier → Exporter les étiquettes…**.

## Choisir ce qu'il faut enregistrer

Cochez un ou plusieurs types de fichier. Vous pouvez en exporter plusieurs à la fois :

| Case | Fichier | Idéal pour |
| --- | --- | --- |
| **.npz (étiquettes)** | Une archive NumPy des événements et de leurs étiquettes. | Entraîner un modèle en Python. |
| **.ply (nuage de points)** | Un fichier de nuage de points standard. | Visualiser dans d'autres logiciels 3D. |
| **.csv (table)** | Une table simple, une ligne par événement. | Tableurs et inspection rapide. |

## Données complètes ou aperçu réduit

La bascule **« Sous-échantillonner le nuage de points / la table »** décide de la quantité de
données placée dans le fichier :

- **Désactivée** — chaque événement est exporté. C'est **sans perte** (rien n'est supprimé)
  mais les fichiers peuvent être volumineux.
- **Activée** — un **aperçu** plus petit, stratifié dans le temps, est exporté. Utilisez la
  zone **Taille de l'échantillon** (Sample size) pour définir le nombre de points. C'est
  pratique pour un coup d'œil rapide ou un échantillon léger.

!!! info "Comment les fichiers sont nommés"
    Une exportation sous-échantillonnée est marquée par **`_preview`** dans son nom de
    fichier, afin que vous puissiez distinguer un aperçu d'une exportation complète en un
    coup d'œil.

## Uniquement les événements étiquetés

Activez **« Uniquement les événements étiquetés »** pour laisser de côté chaque événement non
étiqueté. C'est idéal pour constituer un **jeu d'entraînement**, où le bruit d'arrière-plan
n'est pas souhaité.

## Avant d'enregistrer

La boîte de dialogue affiche un **résumé** de l'ensemble d'export — combien d'événements
seront écrits et le nommage qui sera utilisé (un nom `_preview` pour un
sous-échantillonnage, ou le nom complet sinon). Vérifiez-le, puis confirmez pour enregistrer
les fichiers.

!!! warning "Rien d'étiqueté pour l'instant ?"
    Si le projet n'a aucune étiquette, la boîte de dialogue **vous avertit** avant
    l'exportation. Revenez en arrière et étiquetez d'abord quelques événements, sinon
    l'exportation ne contiendra aucune étiquette utile.

## Pages connexes

- [Le Gestionnaire de projets](manager.md) — vous pouvez également **Exporter** depuis là.
- [Vidéo, capture d'écran et impression](media.md) — d'autres façons de récupérer des sorties
  de l'application.
