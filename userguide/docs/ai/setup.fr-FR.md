# Configuration

!!! info "Traduction automatique"
    Cette traduction a été générée par un modèle de langage IA et peut contenir des inexactitudes.

Avant de pouvoir utiliser le [mode IA](overview.md), vous devez installer deux pièces
supplémentaires et l'activer. Vous n'avez à le faire qu'une seule fois. Toute cette page est
optionnelle — ignorez-la si vous n'utilisez pas l'assistant IA.

<figure markdown="span">
  ![Paramètres → MCP montrant l'état d'installation, le guide d'installation et l'interrupteur Autoriser le MCP](../assets/29-settings-mcp.png){ .glb }
  <figcaption>Paramètres → MCP affiche l'état d'installation, un guide d'installation et l'interrupteur Autoriser le MCP.</figcaption>
</figure>

## Étape 1 — Installer les paquets Python supplémentaires

Le mode IA nécessite deux paquets Python qui ne font **pas** partie de l'installation
standard. Dans un terminal où l'environnement conda du projet est actif, exécutez :

```bash
pip install pillow "mcp[cli]"
```

!!! note
    Si vous l'avez déjà fait lors de l'[installation](../getting-started/installation.md),
    vous pouvez ignorer cette étape.

## Étape 2 — Ouvrir Paramètres → MCP

1. Dans la barre de menus, cliquez sur **Paramètres**. La fenêtre Paramètres s'ouvre.
2. Choisissez la section **MCP**.

Le panneau affiche l'**état d'installation** actuel, avec deux vérifications :

- **« Enregistré dans .mcp.json »** — l'assistant IA sait comment atteindre l'application.
- **« Paquet Python mcp installé »** — le paquet de l'étape 1 est présent.

## Étape 3 — L'enregistrer auprès de votre assistant IA

Si l'état n'est pas encore complet, le panneau propose un **Guide d'installation** — une
invite toute prête que vous remettez à votre assistant de codage IA :

> *« Collez cette invite dans Claude Code et il installera et enregistrera le MCP
> automatiquement. »*

1. Cliquez sur **Copier** (Copy) pour copier l'invite.
2. Collez-la dans votre assistant de codage IA (par exemple Claude Code).
3. Laissez l'assistant s'exécuter — il installe et enregistre le MCP pour vous.
4. **Redémarrez votre assistant IA** afin qu'il prenne en compte le nouvel enregistrement.

## Étape 4 — Autoriser l'IA à fonctionner

Même une fois installée, l'IA ne fait rien tant que vous ne l'autorisez pas :

1. De retour dans **Paramètres → MCP**, activez **« Autoriser le MCP à fonctionner »**.

!!! warning "L'interrupteur de sécurité"
    Lorsque **« Autoriser le MCP à fonctionner »** est **désactivé**, *« toutes les
    opérations d'annotation MCP sont rejetées. »* Laissez-le désactivé chaque fois que vous
    n'exécutez pas activement une session IA. Vous pouvez le désactiver à tout moment pour
    arrêter l'assistant.

## Vous êtes prêt

Avec les paquets installés, le MCP enregistré et **« Autoriser le MCP à fonctionner »**
activé, vous pouvez exécuter une session. Voir
[Exécuter une session d'étiquetage par IA](using.md).
