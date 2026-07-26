# Lancer l'application

!!! info "Traduction automatique"
    Cette traduction a été générée par un modèle de langage IA et peut contenir des inexactitudes.

Une fois le logiciel [installé](installation.md), voici comment le démarrer chaque fois que
vous souhaitez l'utiliser.

## La méthode facile : le lanceur en un clic

Le dossier `app` contient un lanceur par système d'exploitation. Choisissez le vôtre :

=== "Windows"

    Double-cliquez sur **`run-windows.bat`** dans le dossier `app`, ou exécutez-le depuis
    un terminal :

    ```bat
    cd app
    run-windows.bat
    ```

=== "macOS"

    Double-cliquez sur **`run-macos.command`** dans le Finder, ou exécutez-le depuis un
    terminal :

    ```bash
    cd app
    ./run-macos.command
    ```

    !!! note "La première fois sous macOS"
        Si rien ne se passe lorsque vous double-cliquez, le fichier n'est peut-être pas
        encore marqué comme exécutable. Exécutez `chmod +x run-macos.command` une fois. Si
        vous avez téléchargé le projet sous forme de ZIP au lieu de le cloner, macOS peut
        également refuser d'ouvrir le fichier ; faites un clic droit dessus et choisissez
        **Ouvrir** la première fois pour l'autoriser.

=== "Linux"

    Exécutez-le depuis un terminal :

    ```bash
    cd app
    ./run-linux.sh
    ```

    !!! note "S'il ne démarre pas"
        Exécutez `chmod +x run-linux.sh` une fois pour marquer le fichier comme exécutable.
        Sur une machine sans environnement de bureau, le lanceur ne peut pas ouvrir de
        navigateur pour vous ; il affiche donc l'adresse à la place — ouvrez-la vous-même.

Quel que soit le lanceur que vous utilisez, il fait les trois mêmes choses : il démarre les
deux moitiés de l'application (le back end et la partie navigateur), il ouvre votre navigateur
à l'adresse **http://127.0.0.1:5173**, et il trouve pour vous le bon environnement Python.

Laissez la fenêtre de terminal ouverte pendant que vous travaillez. La fermer, ou appuyer sur
++ctrl+c++, arrête toute l'application.

## La méthode manuelle (tout système d'exploitation)

Si vous préférez démarrer les deux parties vous-même, ouvrez **deux** terminaux.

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
