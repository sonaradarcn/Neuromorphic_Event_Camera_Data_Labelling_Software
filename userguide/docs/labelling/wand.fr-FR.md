# La baguette magique

!!! info "Traduction automatique"
    Cette traduction a été générée par un modèle de langage IA et peut contenir des inexactitudes.

La **baguette magique** (magic wand) est un raccourci optionnel. D'un seul clic, elle
sélectionne un objet connecté entier — par exemple une voiture en mouvement — au lieu que
vous ayez à dessiner autour à la main. C'est l'un des nombreux accélérateurs superposés aux
[outils rectangle, cercle et lasso](selection.md) toujours disponibles ; ces outils manuels
fonctionnent toujours partout, et la baguette fait simplement gagner du temps lorsque les
conditions s'y prêtent.

!!! info "Où fonctionne la baguette"
    La baguette ne fonctionne que dans la **vue 3D**. Si vous êtes dans la vue XY, basculez
    d'abord vers la 3D (le sélecteur **3D | XY** à droite de la barre d'outils). Son raccourci
    clavier est ++w++.

<figure markdown="span">
  ![La barre d'options de l'outil baguette montrant Taille du voxel, Durée du voxel, Min/voxel et Appliquer](../assets/14-wand-options.png){ .glb }
  <figcaption>La barre d'options de l'outil baguette apparaît en haut lorsque la baguette est active.</figcaption>
</figure>

## Ce qu'elle fait

La baguette regarde le point sur lequel vous cliquez et croît vers l'extérieur, rassemblant
chaque événement proche appartenant au même objet. Comme les événements qui composent un
objet en mouvement se situent à proximité les uns des autres dans l'espace **et** dans le
temps, la baguette peut suivre la forme de l'objet et s'arrêter à ses bords — le tout à
partir d'un seul clic.

## Comment l'utiliser

1. Assurez-vous d'être dans la **vue 3D**.
2. Dans la barre d'outils, cliquez sur **Baguette** (ou appuyez sur ++w++). La barre
   d'options de l'outil apparaît en haut de la vue.
3. Déplacez votre souris sur un objet dans le nuage de points et **cliquez sur un point de
   celui-ci**. L'objet connecté entier est sélectionné et mis en surbrillance.
4. Attribuez la sélection à une étiquette comme d'habitude — cliquez sur la pastille
   d'étiquette pour l'activer, puis appuyez sur ++enter++ (ou cliquez sur **Attribuer à la
   sélection**).

Voilà tout le flux de travail : cliquez → l'objet est sélectionné.

## Ajouter à une sélection et en retirer

Vous avez rarement besoin de tout recommencer si la baguette attrape un peu trop ou un peu
trop peu. Maintenez une touche pendant que vous cliquez :

| Maintenir en cliquant | Résultat |
| --- | --- |
| *(rien)* | Remplace la sélection par le nouvel objet |
| ++shift++ | **Ajoute** l'objet cliqué à la sélection actuelle |
| ++ctrl++ (ou ++cmd++ sur Mac) | **Retire** l'objet cliqué de la sélection |

!!! tip
    Utilisez ++shift++-clic pour construire une sélection sur plusieurs objets, puis
    étiquetez-les tous en une fois.

## La barre d'options de l'outil

La barre d'options vous permet d'ajuster la façon dont la baguette décide de ce qui compte
comme « le même objet ». Les valeurs par défaut conviennent à la plupart des enregistrements
clairsemés, alors essayez d'abord un simple clic et n'ajustez ces valeurs que si le résultat
n'est pas tout à fait correct.

| Option | Par défaut | Ce qu'elle fait |
| --- | --- | --- |
| **Taille du voxel** | 15 px | Le plus grand écart spatial encore considéré comme le même objet. Plus petit = séparation plus fine ; plus grand = comble de plus grands écarts entre les parties d'un objet. |
| **Durée du voxel** | 100 ms | La fenêtre temporelle utilisée pour joindre les événements ensemble. |
| **Min/voxel** | 2 | Le nombre minimal d'événements dans une petite région pour qu'elle compte. Plus élevé = objets plus nets sur les enregistrements denses (élimine le bruit épars qui relierait sinon tout en une seule masse) ; 1 = le comportement hérité. |

### Le bouton Appliquer

Après avoir modifié l'une des valeurs ci-dessus, cliquez sur **Appliquer** (Apply) pour
relancer la baguette sur le dernier point que vous avez cliqué, en utilisant les nouveaux
réglages.

!!! warning "Les modifications ne sont pas appliquées automatiquement"
    Modifier une valeur à elle seule ne fait rien jusqu'à ce que vous cliquiez sur
    **Appliquer** ou effectuiez un nouveau clic. Un nouveau clic sur un point différent
    utilise également les paramètres actuels.

## Quand la baguette fonctionne et quand elle ne fonctionne pas { #when-the-wand-works-and-when-it-does-not }

La baguette est excellente sur certains enregistrements et inutile sur d'autres. Connaître la
différence évite beaucoup de frustration.

=== "Fonctionne à merveille"

    Sur les **enregistrements clairsemés provenant d'une caméra statique (fixe)**, chaque
    objet en mouvement est un groupe d'événements net et distinct, entouré d'espace vide. Un
    clic sur l'objet sélectionne le tout. C'est la baguette à son meilleur.

=== "Ne fonctionne pas"

    Sur les **enregistrements denses**, ou lorsque la **caméra elle-même est en mouvement**,
    les événements remplissent toute l'image. La croissance de région de la baguette joint
    alors tout ensemble et vous finissez par sélectionner la scène entière. C'est un
    comportement attendu, pas un bug.

!!! note "Que faire sur les enregistrements denses ou à caméra mobile"
    Basculez vers l'outil **lasso** (++l++) ou **rectangle** (++b++) et sélectionnez à la
    main. Ces outils fonctionnent à n'importe quelle densité. Voir
    [Outils de sélection](selection.md).

Si la baguette sélectionne systématiquement beaucoup trop, consultez l'entrée correspondante
dans [Dépannage](../reference/troubleshooting.md#the-wand-selects-far-too-much-the-whole-scene).
