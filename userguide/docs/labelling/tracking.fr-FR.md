# Suivi par propagation

!!! info "Traduction automatique"
    Cette traduction a été générée par un modèle de langage IA et peut contenir des inexactitudes.

Le **suivi par propagation** (propagation tracking) suit un objet à travers
l'enregistrement, ce qui vous évite de le resélectionner à chaque image. Vous étiquetez
l'objet une fois dans une image nette, et le traqueur reporte cette étiquette en avant (ou
en arrière) dans le temps.

Comme la [baguette magique](wand.md), c'est un **raccourci optionnel** construit par-dessus
les [outils de sélection](selection.md) manuels. Ces outils fonctionnent toujours ; la
propagation vous évite simplement de vous répéter. Les commandes se trouvent dans le panneau
**Propager la piste** (Propagate Track) à droite.

<figure markdown="span">
  ![Le panneau Propager la piste montrant Créer une piste, Direction et Propager](../assets/18-propagate-panel.png){ .glb }
  <figcaption>Le panneau Propager la piste dans le panneau de droite.</figcaption>
</figure>

## Le flux de travail de base

1. Déplacez-vous vers une **image nette** où votre objet est facile à voir et à séparer.
2. Sélectionnez l'objet (la [baguette](wand.md) ou le [lasso](selection.md) fonctionnent
   bien tous les deux).
3. Dans le panneau **Propager la piste**, cliquez sur **Créer une piste** (Create track). Le
   traqueur mémorise votre sélection comme point de départ.
4. Choisissez une **Direction** — **Avant** (Forward) (plus tard dans le temps) ou
   **Arrière** (Backward) (plus tôt dans le temps).
5. Cliquez sur **Propager** (Propagate). Le traqueur parcourt l'enregistrement, étiquetant
   l'objet image par image.

Pendant son exécution, le panneau affiche des chiffres en direct pour la piste :

| Chiffre | Signification |
| --- | --- |
| **Événements** | Combien d'événements ont été étiquetés jusqu'à présent. |
| **Tranches** | Combien de tranches temporelles (images) il a couvertes. |
| **Durée** | La portion de temps que la piste couvre désormais. |
| **Confiance** | À quel point le traqueur est sûr de l'étape actuelle. |

## Il se met en pause plutôt que de deviner

Le traqueur est délibérément prudent. Plutôt que de risquer d'étiqueter la mauvaise chose,
il **s'arrête et vous demande** lorsqu'il n'est pas sûr. Lorsqu'il se met en pause, le
panneau vous indique pourquoi. Les raisons possibles sont :

- **confiance faible**
- **cible similaire à proximité (croisement/fusion) — en pause**
- **aucun événement (cible perdue)**
- **bord de l'enregistrement atteint**
- **limite d'étapes atteinte**
- **limite de taille atteinte**

!!! info "Pourquoi la mise en pause est une bonne chose"
    Un traqueur qui ne s'arrête jamais sautera volontiers sur le mauvais objet lorsque deux
    objets se croisent. La mise en pause garde vos étiquettes correctes et vous laisse le
    contrôle.

## Choisir parmi les candidats

Lorsque le traqueur n'est pas sûr parce qu'il y a **plusieurs objets possibles** sur
lesquels continuer (par exemple deux objets qui se croisent), il affiche une **liste de
candidats**.

1. **Cliquez sur un candidat** dans la liste. Il est mis en surbrillance dans la vue afin que
   vous puissiez voir de quel objet il s'agit.
2. Une fois que vous avez trouvé le bon, cliquez sur **Utiliser ce candidat et continuer**
   (Use this candidate & continue). Le traqueur reprend sur cet objet.

## Réamorcer à une image en pause

Si le traqueur a dérivé ou perdu l'objet, vous pouvez le pointer à nouveau vers l'objet :

1. À l'image en pause, **sélectionnez l'objet vous-même** (baguette ou lasso).
2. Cliquez sur **Utiliser la sélection comme image clé** (Use selection as keyframe). Cela
   réamorce la piste à partir de votre nouvelle sélection et continue à partir de là.

## Terminer ou abandonner une piste

- Cliquez sur **Figer** (Freeze) pour terminer la piste et **conserver** les étiquettes
  qu'elle a créées.
- Cliquez sur **Annuler** (Cancel) pour terminer la piste et **abandonner** ses étiquettes.

## Flux de travail recommandé en deux étapes

Pour les résultats les plus propres, travaillez en deux passes :

1. **Propagez dans la vue XY.** La vue en plan d'image 2D facilite le suivi d'un objet image
   par image.
2. **Corrigez les oublis en 3D avec le lasso.** Basculez vers la vue 3D et utilisez le
   [lasso](selection.md) pour récupérer tous les événements que le traqueur a manqués autour
   de l'objet.

!!! tip
    Chaque modification de propagation va dans l'historique normal d'annulation. Si une piste
    tourne mal, appuyez sur ++ctrl+z++ pour l'annuler.

## Pages connexes

- [La baguette magique](wand.md) — la façon la plus rapide de faire la sélection initiale.
- [Outils de sélection](selection.md) — le lasso pour la passe de nettoyage.
- [Ce que fait le mode IA](../ai/overview.md) — un assistant optionnel à plus grande échelle.
