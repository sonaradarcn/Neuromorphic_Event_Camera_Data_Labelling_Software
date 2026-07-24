# Prérequis et installation

!!! info "Traduction automatique"
    Cette traduction a été générée par un modèle de langage IA et peut contenir des inexactitudes.

Cette page explique ce dont vous avez besoin sur votre ordinateur et comment installer
Event Label Studio pour la première fois. Vous n'avez à le faire qu'une seule fois.

## Ce dont vous avez besoin

| Élément | Détails |
| --- | --- |
| **Système d'exploitation** | Windows, macOS ou Linux. Windows dispose d'un lanceur en un clic ; les autres systèmes démarrent l'application avec deux commandes. |
| **Un navigateur web** | Google Chrome est recommandé. L'application s'exécute dans le navigateur. |
| **Python 3.10** | Installé via un environnement *conda* (expliqué ci-dessous). |
| **Node.js 18 ou plus récent** | Nécessaire pour exécuter la partie de l'application que vous voyez dans le navigateur. |
| **Vos enregistrements** | Un ou plusieurs enregistrements de caméra événementielle au format `.es`. |

!!! info "Qu'est-ce que conda ?"
    *Conda* est un outil gratuit qui installe Python et toutes les pièces supplémentaires
    dont le logiciel a besoin, sans perturber quoi que ce soit d'autre sur votre
    ordinateur. Si vous ne l'avez pas, installez d'abord **Miniconda** depuis le site
    officiel.

## Étape 1 — Télécharger le logiciel

Téléchargez ou clonez le projet depuis GitHub :

```bash
git clone https://github.com/sonaradarcn/Event-Label-Studio.git
cd Event-Label-Studio
```

Si on vous a plutôt remis un fichier `.zip`, décompressez-le et ouvrez le dossier obtenu
dans un terminal.

## Étape 2 — Créer l'environnement Python

Depuis l'intérieur du dossier du projet, exécutez :

```bash
conda env create -f environment.yml
conda activate eventcamera-blender
```

La première commande lit le fichier `environment.yml` inclus et installe Python 3.10 ainsi
que tous les paquets dont le back end a besoin (Flask, NumPy, SciPy et d'autres). Cela peut
prendre quelques minutes. La seconde commande fait basculer votre terminal dans ce nouvel
environnement, qui s'appelle désormais **eventcamera-blender**.

## Étape 3 — Installer la partie navigateur

```bash
cd prototype/frontend
npm install
cd ../..
```

Ceci télécharge les paquets utilisés par l'interface. Cela n'a besoin d'être fait qu'une
seule fois également.

## Étape 4 (optionnelle) — Activer l'assistant IA

Le mode d'étiquetage assisté par IA nécessite deux paquets Python supplémentaires qui ne
font **pas** partie de `environment.yml` :

```bash
pip install pillow "mcp[cli]"
```

Vous pouvez ignorer cette étape maintenant et la faire plus tard si vous décidez d'essayer
le mode IA. Voir [Configuration](../ai/setup.md) pour le reste de la configuration de l'IA.

## Étape 5 — Ajouter vos enregistrements

Placez vos enregistrements `.es` dans ce dossier à l'intérieur du projet :

```
event_camera_get_started/recordings/
```

Ils apparaîtront alors lorsque vous importerez un enregistrement dans l'application.

---

L'installation est terminée. Étape suivante : [Lancer l'application](launching.md).

!!! warning "Aucune protection par mot de passe"
    Event Label Studio n'a ni identifiant ni mot de passe. Ne l'exécutez que sur votre
    propre ordinateur ou sur un réseau de confiance. Si vous devez y accéder depuis une
    autre machine, utilisez la méthode du tunnel SSH décrite dans
    [Lancer l'application](launching.md#running-on-a-remote-server).
