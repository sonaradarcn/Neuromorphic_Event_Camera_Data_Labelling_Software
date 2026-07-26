# FAQ

!!! info "Traduction automatique"
    Cette traduction a été générée par un modèle de langage IA et peut contenir des inexactitudes.

Réponses courtes aux questions fréquentes. Si la vôtre n'y figure pas, essayez
[Dépannage](troubleshooting.md).

## Puis-je importer le même enregistrement deux fois ?

Oui. Lorsque vous importez, une boîte de dialogue **« Nommer le projet »** demande un nom.
Importer le **même enregistrement sous un nom différent** crée un projet indépendant, vous
pouvez donc conserver des ensembles d'étiquettes distincts pour le même enregistrement. Si
vous réutilisez un nom qui existe déjà, l'application vous indique *« Un projet portant ce nom
existe déjà — il sera ouvert au lieu d'être réimporté. »*

## Les nouveaux projets sont-ils fournis avec des étiquettes ?

Non. Les nouveaux projets démarrent **sans étiquette prédéfinie** — un schéma vide. Vous créez
vos propres classes d'étiquettes avec la zone **« Nouvelle étiquette… »**. Voir
[Gérer les étiquettes](../labelling/labels.md).

## Pourquoi ne puis-je pas colorer les événements par le temps ?

Dans cette version, vous ne le pouvez pas. Les événements non étiquetés sont colorés
uniquement par **polarité** (ON dans une couleur, OFF dans une autre). Il n'y a aucune
commande pour les colorer par horodatage. Voir
[Couleurs, taille des points et panneaux](../viewing/display.md) pour les options de couleur
qui existent réellement.

## Mes données sont-elles téléversées quelque part ?

Non. Tout s'exécute **localement** sur votre propre machine — la partie navigateur, le back
end et (si vous l'utilisez) l'assistant IA. Rien n'est téléversé vers un serveur.

## D'autres personnes peuvent-elles l'utiliser via le réseau ?

Uniquement via une **connexion de confiance**. L'application n'a **ni identifiant ni mot de
passe**, la façon sûre d'y accéder depuis une autre machine est donc un **tunnel SSH**
(`ssh -L 5173:127.0.0.1:5173 user@server`). Voir
[Lancer l'application](../getting-started/launching.md#running-on-a-remote-server). Ne
l'exposez que sur des réseaux auxquels vous faites confiance.

## Comment annuler une modification de l'IA ?

Appuyez sur ++ctrl+z++. Les modifications effectuées par l'[assistant IA](../ai/overview.md)
vont dans le **même historique d'annulation** que les vôtres, vous pouvez donc les annuler
exactement comme des changements manuels.

## Quels formats puis-je exporter ?

Trois : **.npz** (étiquettes), **.ply** (nuage de points) et **.csv** (table). Vous pouvez en
exporter plusieurs à la fois. Voir
[Exporter les étiquettes et les données](../projects/export.md).

## Pourquoi la baguette a-t-elle sélectionné la scène entière ?

Parce que l'enregistrement est **dense**, ou que la **caméra est en mouvement**. Dans ces
cas, les événements remplissent l'image et la [baguette magique](../labelling/wand.md) joint
tout en une seule sélection. C'est attendu — basculez vers l'outil **lasso** ou
**rectangle**, qui fonctionnent à n'importe quelle densité.

## Combien d'événements peut-il gérer ?

L'interface reste fluide jusqu'à environ **20 millions d'événements**. Les enregistrements
plus volumineux s'ouvrent quand même — ils prennent simplement plus de temps à charger et à
transférer vers le navigateur. Le back end lui-même peut gérer environ **167 millions
d'événements**. Utilisez les [Plages et filtres](../labelling/filters.md) pour charger une
fenêtre plus petite et garder les choses rapides.

## Pourquoi l'assistant IA ne veut-il pas étiqueter mon enregistrement ?

S'il **refuse**, l'enregistrement est probablement **dense** ou filmé avec une **caméra en
mouvement**, de sorte que son étape de géométrie ne peut pas séparer les objets. C'est
délibéré — il préfère s'arrêter plutôt que de deviner. Étiquetez ces enregistrements à la
main. Voir [Quand l'utiliser (et quand ne pas l'utiliser)](../ai/when-to-use.md).

## Dois-je redémarrer après avoir modifié quelque chose ?

Uniquement pour les modifications du **back end** — le back end Flask ne se recharge pas de
lui-même, alors redémarrez-le (fermez et relancez `app\run.bat`, ou redémarrez `python app.py`).
La partie navigateur se rafraîchit d'elle-même.

## Que fait le raccourci ++ctrl+s++ ?

C'est **Charger** — il applique les [Plages et filtres](../labelling/filters.md) actuels et
rafraîchit la fenêtre visible. Il n'**enregistre pas** de fichier ; l'enregistrement se fait
via [Exporter les étiquettes…](../projects/export.md).

---

Vous avez toujours une question ? Voir [Dépannage](troubleshooting.md) ou ouvrez un ticket sur
[GitHub](https://github.com/sonaradarcn/Event-Label-Studio).
