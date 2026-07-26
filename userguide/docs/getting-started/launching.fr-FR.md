# Lancer l'application

!!! info "Traduction automatique"
    Cette traduction a été générée par un modèle de langage IA et peut contenir des inexactitudes.

Une fois le logiciel [installé](installation.md), voici comment le démarrer chaque fois que
vous souhaitez l'utiliser.

## La méthode facile (Windows)

Double-cliquez sur **`app\run.bat`** dans le dossier principal du projet, ou exécutez-le depuis
un terminal :

```bat
app\run.bat
```

Ceci démarre les deux moitiés de l'application (le back end et la partie navigateur) puis
ouvre automatiquement votre navigateur à l'adresse **http://127.0.0.1:5173**. `app\run.bat`
trouve pour vous le bon environnement Python.

Laissez la fenêtre de terminal noire ouverte pendant que vous travaillez — la fermer arrête
l'application.

## La méthode manuelle (tout système d'exploitation)

Si vous n'êtes pas sous Windows, ou si vous préférez démarrer les parties vous-même, ouvrez
**deux** terminaux.

**Terminal 1 — le back end :**

```bash
cd app/backend
python app.py
```

Attendez qu'il indique qu'il fonctionne sur `127.0.0.1:5050`.

**Terminal 2 — la partie navigateur :**

```bash
cd app/frontend
npm run dev
```

Ouvrez ensuite vous-même **http://127.0.0.1:5173** dans votre navigateur.

!!! note
    Assurez-vous d'avoir activé l'environnement conda (`conda activate
    eventcamera-blender`) dans le terminal qui exécute le back end.

## Choisir une carte graphique (premier lancement)

La toute première fois que l'application s'ouvre, elle vous demande quelle carte graphique
utiliser pour dessiner le nuage de points. Trois choix vous sont proposés :

- **Dédié** (Discrete) — une carte graphique dédiée (la plus rapide ; choisissez-la si vous
  en avez une).
- **Intégré** (Integrated) — la carte graphique intégrée à votre processeur (convient aux
  enregistrements plus petits).
- **Par défaut** (Default) — laissez le système décider.

Vous pourrez modifier ce choix ultérieurement sous **Paramètres → Général → GPU**. La barre
d'état en bas affiche toujours la carte graphique réellement utilisée.

## Exécution sur un serveur distant

Si les enregistrements et le logiciel se trouvent sur une **machine différente** (par
exemple un serveur de laboratoire), la façon la plus simple et la plus sûre d'accéder à
l'application est un **tunnel SSH**. Sur votre propre ordinateur, exécutez :

```bash
ssh -L 5173:127.0.0.1:5173 user@your-server
```

Ouvrez ensuite **http://127.0.0.1:5173** dans votre navigateur local. Tout s'exécute sur le
serveur ; seul l'affichage vous parvient.

!!! tip
    Vous n'avez besoin de transférer que le port **5173**. La partie navigateur transmet
    ses propres requêtes au back end sur le serveur, vous n'avez donc pas besoin d'exposer
    le port 5050.

Sinon, sur un réseau local de confiance, vous pouvez démarrer la partie navigateur avec
`npm run dev -- --host 0.0.0.0` et ouvrir `http://<server-ip>:5173`. Ne faites cela
**que** sur un réseau auquel vous faites confiance, car il n'y a aucune protection par mot
de passe.

---

L'application est en cours d'exécution. Étape suivante :
[Démarrage rapide : vos premières étiquettes](quick-start.md).
