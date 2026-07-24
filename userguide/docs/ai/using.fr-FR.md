# Exécuter une session d'étiquetage par IA

!!! info "Traduction automatique"
    Cette traduction a été générée par un modèle de langage IA et peut contenir des inexactitudes.

Cette page parcourt une session assistée par IA réelle, du début à la fin. Elle suppose que
vous avez déjà suivi [Configuration](setup.md) et que **« Autoriser le MCP à fonctionner »**
est activé.

Rappelez-vous le modèle : **votre assistant de codage IA** (par exemple Claude Code)
s'exécute séparément sur le **même ordinateur** et effectue le travail ; l'application garde
le projet ouvert, l'expose à l'assistant et vous en affiche l'état.

<figure markdown="span">
  ![La pastille d'état MCP dans le coin inférieur gauche](../assets/22-mcp-chip.png){ .glb }
  <figcaption>Surveillez la pastille d'état MCP pendant que l'assistant travaille.</figcaption>
</figure>

## Étape par étape

1. **Ouvrez votre projet dans l'application et gardez-le ouvert.** L'assistant ne peut
   toucher que le projet actuellement ouvert, laissez-le donc au premier plan.
2. **Étiquetez d'abord quelques exemples à la main.** Choisissez une classe et étiquetez
   plusieurs exemples nets de celle-ci à l'aide de la [baguette](../labelling/wand.md) ou du
   [lasso](../labelling/selection.md). Ces exemples sont ceux par rapport auxquels l'IA se
   calibre — plus ils sont représentatifs, meilleurs sont ses résultats.
3. **Demandez à votre assistant IA de faire le travail.** Dans votre assistant de codage IA
   (s'exécutant sur la même machine), demandez-lui de **calibrer et compléter l'étiquetage**
   du projet ouvert.
4. **Regardez-le travailler.** La vue **se met à jour d'elle-même** au fur et à mesure que
   l'assistant étiquette. La **pastille d'état MCP** en bas à gauche change :
    - **« MCP en cours »** (ambre) pendant qu'il étiquette.
    - **« MCP inactif »** (vert) lorsqu'il a terminé.
5. **Vérifiez ce qu'il a fait.** Cliquez sur la **pastille d'état** pour ouvrir la boîte de
   dialogue **Opérations MCP récentes**, qui répertorie ce que l'assistant a modifié. Cliquez
   sur **Actualiser** (Refresh) pour mettre à jour la liste.

## Annuler les modifications de l'IA

Chaque modification que l'assistant effectue va dans le **même historique d'annulation** que
votre propre travail.

- Appuyez sur ++ctrl+z++ pour annuler la modification la plus récente de l'IA. Appuyez à
  nouveau pour continuer à reculer.

!!! tip
    Comme les modifications de l'IA sont annulables, vous pouvez laisser l'assistant essayer,
    examiner le résultat et simplement l'annuler s'il ne vous plaît pas. Rien n'est permanent
    tant que vous n'avez pas exporté.

## Arrêter l'assistant

Pour bloquer l'assistant à tout moment :

1. Ouvrez **Paramètres → MCP**.
2. Désactivez **« Autoriser le MCP à fonctionner »**.

Tant qu'il est désactivé, *toutes les opérations d'annotation MCP sont rejetées* —
l'assistant ne peut rien modifier, même si le projet est toujours ouvert.

!!! note "Ce n'est pas une erreur"
    Si votre assistant signale que le MCP est désactivé ou que le projet n'est pas ouvert,
    c'est un **garde-fou de sécurité**, pas un défaut. Ouvrez le projet et réactivez
    **« Autoriser le MCP à fonctionner »**. Voir
    [Dépannage](../reference/troubleshooting.md#mcp-is-disabled-or-project-not-open-in-the-app).

## Pages connexes

- [Ce que fait le mode IA](overview.md) — comment fonctionne la calibration.
- [Quand l'utiliser (et quand ne pas l'utiliser)](when-to-use.md) — choisir les bons
  enregistrements.
- [Configuration](setup.md) — installation et interrupteur Autoriser le MCP.
