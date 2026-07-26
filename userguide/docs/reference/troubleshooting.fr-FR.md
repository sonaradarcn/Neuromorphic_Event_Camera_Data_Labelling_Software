# Dépannage

!!! info "Traduction automatique"
    Cette traduction a été générée par un modèle de langage IA et peut contenir des inexactitudes.

Problèmes courants et comment les résoudre.

## L'application ne s'ouvre pas dans le navigateur

- Vérifiez que **les deux** parties sont en cours d'exécution. Avec le lanceur de votre
  plateforme, c'est automatique ; démarrées manuellement, vous avez besoin du back end
  (`python app.py`) **et** de la partie navigateur (`npm run dev`) en cours d'exécution en
  même temps.
- Ouvrez **http://127.0.0.1:5173** (pas 5050). Le port 5050 est le back end et n'est pas
  destiné à être consulté directement.
- Si le terminal qui exécute le lanceur a été fermé, l'application s'arrête. Redémarrez-le.

## Rien ne se passe quand je modifie un réglage du côté serveur

Le back end ne se recharge **pas** automatiquement. Si vous avez modifié du code ou de la
configuration du back end, arrêtez-le et redémarrez-le (fermez et relancez le lanceur, ou
redémarrez `python app.py`). La partie navigateur, en revanche, se rafraîchit d'elle-même.

## Un gros enregistrement est très lent à ouvrir

L'interface reste fluide jusqu'à environ **20 millions d'événements**. Les enregistrements
plus volumineux prennent nettement plus de temps à charger, parce que les données doivent
être construites et transférées vers le navigateur. L'enregistrement s'ouvrira quand même ;
il faut simplement de la patience. Conseils :

- Utilisez **Plages et filtres** pour ne charger que la fenêtre temporelle sur laquelle vous
  travaillez. Voir [Plages et filtres](../labelling/filters.md).
- Réduisez la valeur **Échantillon** pour prévisualiser moins de points pendant que vous
  naviguez.

## « MCP désactivé » ou « projet non ouvert dans l'application »

Ce sont des **messages de sécurité, pas des erreurs**. L'assistant IA n'est autorisé à
toucher que le projet actuellement ouvert dans l'application, et uniquement lorsque le mode
IA est activé. Pour les résoudre :

- Ouvrez le projet sur lequel vous voulez que l'IA travaille, et gardez l'application au
  premier plan.
- Activez **Paramètres → MCP → « Autoriser le MCP à fonctionner »**.

Voir [Exécuter une session d'étiquetage par IA](../ai/using.md).

## La carte graphique affichée est incorrecte, ou l'affichage est sur la mauvaise carte

La barre d'état affiche la carte qui dessine **réellement** la vue. Si vous avez une carte
graphique externe qui pilote l'affichage, le navigateur ne peut pas revenir à la carte
intégrée tant que cet affichage est connecté — c'est une limitation du système
d'exploitation, pas de l'application. Vous pouvez choisir une carte préférée sous
**Paramètres → Général → GPU**.

## La baguette sélectionne beaucoup trop (la scène entière)

Sur les enregistrements **denses**, ou lorsque la caméra elle-même est en mouvement, les
événements remplissent l'image et la croissance de région de la baguette joint tout ensemble.
C'est attendu. Dans ces situations, utilisez plutôt les outils **rectangle ou lasso** (les
deux fonctionnent dans la vue 3D) — ils fonctionnent à n'importe quelle densité. Voir
[La baguette magique](../labelling/wand.md#when-the-wand-works-and-when-it-does-not).

## Mes étiquettes ont disparu / j'ai fait une erreur

Appuyez sur ++ctrl+z++ pour annuler. Cela inclut les modifications effectuées par l'assistant
IA, qui vont dans le même historique d'annulation. Vous pouvez annuler plusieurs étapes à la
suite.

## Toujours bloqué ?

Ouvrez un ticket sur la page GitHub du projet :
[github.com/sonaradarcn/Event-Label-Studio](https://github.com/sonaradarcn/Event-Label-Studio).
