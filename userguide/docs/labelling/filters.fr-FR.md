# Plages et filtres

!!! info "Traduction automatique"
    Cette traduction a été générée par un modèle de langage IA et peut contenir des inexactitudes.

Le panneau **Plages et filtres** (Ranges & Filters) contrôle **quelle partie d'un
enregistrement est chargée et affichée**. Utilisez-le pour vous concentrer sur une fenêtre
temporelle, une région de l'image ou une polarité — ce qui garde aussi les gros
enregistrements rapides. Il se trouve dans le panneau de droite.

<figure markdown="span">
  ![Le panneau Plages et filtres avec les commandes Plage temporelle, Plage spatiale, Polarité et Échantillon](../assets/17-ranges-filters.png){ .glb }
  <figcaption>Le panneau Plages et filtres dans le panneau de droite.</figcaption>
</figure>

## Ce que vous pouvez filtrer

| Commande | Ce qu'elle limite |
| --- | --- |
| **Plage temporelle** (Début / Fin) | Seuls les événements situés entre ces deux horodatages sont chargés. |
| **Plage spatiale** (X / Y) | Seuls les événements à l'intérieur de ce rectangle de l'image sont chargés. |
| **Polarité** (Toutes / ON / OFF) | Affiche tous les événements, uniquement les événements d'éclaircissement (ON), ou uniquement les événements d'assombrissement (OFF). |
| **Échantillon** | Un plafond sur le nombre de points chargés, pour un aperçu plus léger et plus rapide. |

## Appliquer vos modifications

Modifier une valeur ne met **pas** à jour la vue immédiatement. Vos modifications sont
conservées en attente jusqu'à ce que vous les chargiez.

1. Réglez les valeurs souhaitées dans le panneau.
2. Remarquez le badge **« Modifications en attente non encore chargées »** — il vous rappelle
   que la vue affiche encore l'ancienne fenêtre.
3. Cliquez sur **Charger** (Load) (ou appuyez sur ++ctrl+s++). La fenêtre visible se
   recharge avec vos filtres appliqués et le badge disparaît.

!!! tip "Utilisez les filtres pour accélérer les gros enregistrements"
    Sur un enregistrement contenant des dizaines de millions d'événements, chargez d'abord
    une **courte fenêtre temporelle** ou une valeur d'**Échantillon** plus petite. Vous
    pouvez travailler sur cette fenêtre, puis déplacer la plage. Voir
    [Dépannage](../reference/troubleshooting.md#a-large-recording-is-very-slow-to-open).

### Réinitialiser

Cliquez sur **Réinitialiser** (Reset) pour restaurer les plages à leurs valeurs par défaut
(l'enregistrement complet). N'oubliez pas de cliquer sur **Charger** ensuite pour appliquer
la réinitialisation.

## Sélectionner tout ce qui se trouve dans les plages

Les plages sont également pratiques pour **sélectionner** des événements, pas seulement pour
les afficher.

- Appuyez sur ++f++ (ou utilisez **Sélectionner par plage** (Select by Range) sur la barre
  d'outils) pour sélectionner chaque événement qui tombe à l'intérieur des plages actuelles.
  Vous pouvez ensuite les attribuer tous à une étiquette en une fois.

## Peindre une plage entière

Pour étiqueter tout ce qui se trouve dans la plage actuelle en une seule action, utilisez
**Peindre la plage** (Paint Range) :

1. Réglez les plages que vous voulez couvrir.
2. Ouvrez le menu **Édition** et cliquez sur **Peindre la plage** (également disponible sur
   la barre d'outils).
3. Chaque événement à l'intérieur de la plage est attribué à l'étiquette active.

!!! note "Effacer par filtre"
    Appuyez sur ++e++ pour **effacer les étiquettes** des événements à l'intérieur du filtre
    actuel — l'inverse de peindre une plage.

## Pages connexes

- [Outils de sélection](selection.md) — rectangle, cercle et lasso.
- [Gérer les étiquettes](labels.md) — créer des étiquettes et attribuer des sélections.
- [Se déplacer dans le temps](../viewing/time.md) — la barre de lecture et le défilement
  temporel.
