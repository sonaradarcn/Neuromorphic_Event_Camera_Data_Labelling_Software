# Vidéo, capture d'écran et impression

!!! info "Traduction automatique"
    Cette traduction a été générée par un modèle de langage IA et peut contenir des inexactitudes.

En plus d'[exporter les données](export.md), Event Label Studio peut produire des **images
et des vidéos** de ce que vous voyez à l'écran — utile pour les rapports, les diapositives et
le partage de résultats. Les trois se trouvent dans le menu **Fichier**.

## Générer une vidéo

**Générer la vidéo…** (Render Video…) transforme la lecture de l'enregistrement en un
**fichier vidéo** que vous pouvez conserver et partager.

1. Dans la barre de menus, cliquez sur **Fichier → Générer la vidéo…**. La boîte de dialogue
   Générer la vidéo s'ouvre.
2. Choisissez vos options et confirmez. L'application génère la lecture dans un fichier
   vidéo.

<figure markdown="span">
  ![La boîte de dialogue Générer la vidéo](../assets/24-render-video-dialog.png){ .glb }
  <figcaption>La boîte de dialogue Générer la vidéo.</figcaption>
</figure>

## Prendre une capture d'écran

**Capture d'écran** (Screenshot) capture la **vue actuelle** en haute qualité — mieux qu'une
capture d'écran normale, parce qu'elle recompose la vue au lieu de copier les pixels de
l'écran.

1. Dans la barre de menus, cliquez sur **Fichier → Capture d'écran**.
2. La vue est recomposée en haute qualité et l'image est copiée dans votre
   **presse-papiers**.
3. Basculez vers un autre programme (un document, une messagerie, un éditeur d'image) et
   **collez** (++ctrl+v++).

!!! info "Elle va dans le presse-papiers, pas dans un fichier"
    La capture d'écran n'**enregistre pas** de fichier. L'image attend dans votre
    presse-papiers jusqu'à ce que vous la colliez quelque part. Si vous avez besoin d'un
    fichier, collez-la dans un éditeur d'image et enregistrez depuis là.

## Imprimer en PDF

**Imprimer…** (Print…) produit un PDF propre et de haute qualité de la vue 3D ou XY actuelle.

1. Dans la barre de menus, cliquez sur **Fichier → Imprimer…**. La boîte de dialogue
   Imprimer s'ouvre.
2. Choisissez l'**orientation** de la page — **Paysage** (Landscape) ou **Portrait**.
3. Confirmez pour produire le PDF.

<figure markdown="span">
  ![La boîte de dialogue Imprimer avec les options d'orientation](../assets/25-print-dialog.png){ .glb }
  <figcaption>La boîte de dialogue Imprimer. L'arrière-plan est transparent dans la sortie.</figcaption>
</figure>

!!! note "À propos de la sortie imprimée"
    La boîte de dialogue explique : *« Imprimer la vue 3D | XY actuelle. Choisissez
    l'orientation de la page ; l'arrière-plan sera transparent. »* Dans le PDF, les **axes et
    les étiquettes sont en SVG vectoriel net** (ils restent nets à n'importe quel zoom),
    tandis que les points sont enregistrés sous forme d'image haute résolution.

## Pages connexes

- [Exporter les étiquettes et les données](export.md) — enregistrer les étiquettes et le
  nuage de points sous forme de fichiers de données.
- [Vues 3D et XY](../viewing/views.md) — préparez la vue avant de la capturer.
