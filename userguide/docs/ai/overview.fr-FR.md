# Ce que fait le mode IA

!!! info "Traduction automatique"
    Cette traduction a été générée par un modèle de langage IA et peut contenir des inexactitudes.

Event Label Studio peut confier une partie du travail d'étiquetage à un **assistant IA**.
C'est entièrement **optionnel**. Tout ce que fait l'IA, vous pouvez le faire à la main avec
les [outils de sélection](../labelling/selection.md), la
[baguette magique](../labelling/wand.md) et le
[suivi par propagation](../labelling/tracking.md). L'IA est simplement un moyen d'aller plus
vite lorsqu'un enregistrement s'y prête.

<figure markdown="span">
  ![La pastille d'état MCP dans le coin inférieur gauche de la fenêtre](../assets/22-mcp-chip.png){ .glb }
  <figcaption>La pastille d'état MCP (en bas à gauche) montre ce que fait l'assistant IA.</figcaption>
</figure>

## Comment ça marche, en langage simple

Le mode IA fonctionne selon le principe de **calibration d'abord**. Cela signifie qu'il
apprend à partir de **vos propres étiquettes** avant de faire quoi que ce soit, afin que son
travail ressemble au vôtre :

1. **Il apprend vos règles.** À partir des exemples que vous avez déjà étiquetés, il calcule
   la **taille** et la **durée** typiques de chaque classe, et il conserve quelques
   **exemples visuels** de chaque classe à titre de comparaison.
2. **Il propose des objets.** Il parcourt l'enregistrement et met en avant des objets
   candidats (tracklets) susceptibles d'appartenir à une classe.
3. **Il juge chacun d'eux par rapport à vos exemples.** Un candidat n'est accepté que s'il
   ressemble aux exemples que vous avez étiquetés. Tout ce qui ne correspond pas est laissé
   tel quel.
4. **Il étiquette densément.** Pour les objets acceptés, il remplit tous les événements
   correspondants, pas seulement un contour grossier.
5. **Le mode complétion comble les lacunes.** Il peut aussi ranger les événements de bordure
   autour des objets que vous avez déjà étiquetés à la main, afin que les bords soient
   complets.

## Qui l'exécute réellement

Voici l'élément clé à comprendre : **l'application n'a pas de bouton « exécuter l'IA ».**

L'assistant IA est un **programme distinct que vous exécutez vous-même** — par exemple Claude
Code — sur le même ordinateur. L'application ouvre une petite connexion locale (un **serveur
MCP**) et affiche son état ; vous pointez votre assistant IA vers le projet ouvert et lui
demandez d'effectuer l'étiquetage. Voir [Configuration](setup.md) et
[Exécuter une session d'étiquetage par IA](using.md).

## Il est sûr par conception

!!! info "Ce que l'IA peut et ne peut pas toucher"
    - Elle ne peut travailler que sur le **projet actuellement ouvert** dans l'application.
      Elle ne peut atteindre aucun autre projet ni aucun autre fichier.
    - Chaque modification qu'elle effectue va dans l'**historique normal d'annulation** —
      appuyez sur ++ctrl+z++ pour annuler une modification de l'IA, exactement comme les
      vôtres.
    - La vue **se met à jour en direct** pendant qu'elle travaille, vous pouvez donc regarder
      et l'arrêter à tout moment.
    - Vous pouvez la bloquer entièrement avec un seul interrupteur (**Paramètres → MCP →
      « Autoriser le MCP à fonctionner »**).

## Quand elle aide — et quand elle n'aide pas

L'IA fonctionne mieux sur les **enregistrements clairsemés provenant d'une caméra statique**,
où les objets ressemblent aux exemples que vous avez étiquetés. Sur les enregistrements
**denses** ou à **mouvement de caméra**, elle **refusera** plutôt que de deviner. Ceci est
traité en détail dans [Quand l'utiliser (et quand ne pas l'utiliser)](when-to-use.md).

## Étapes suivantes

1. [Configuration](setup.md) — installer les pièces supplémentaires et l'activer.
2. [Exécuter une session d'étiquetage par IA](using.md) — la routine étape par étape.
3. [Quand l'utiliser (et quand ne pas l'utiliser)](when-to-use.md) — choisir les bons
   enregistrements.
