# Die App starten

!!! info "Maschinelle Übersetzung"
    Diese Übersetzung wurde von einem KI-Sprachmodell erstellt und kann Ungenauigkeiten enthalten.

Sobald die Software [installiert](installation.md) ist, starten Sie sie jedes Mal so,
wenn Sie sie verwenden möchten.

## Der einfache Weg: der Ein-Klick-Starter

Der Ordner `app` enthält einen Starter pro Betriebssystem. Wählen Sie Ihren:

=== "Windows"

    Doppelklicken Sie im Ordner `app` auf **`run-windows.bat`** oder führen Sie es von
    einem Terminal aus:

    ```bat
    cd app
    run-windows.bat
    ```

=== "macOS"

    Doppelklicken Sie im Finder auf **`run-macos.command`** oder führen Sie es von einem
    Terminal aus:

    ```bash
    cd app
    ./run-macos.command
    ```

    !!! note "Das erste Mal unter macOS"
        Wenn beim Doppelklick nichts passiert, ist die Datei möglicherweise noch nicht als
        ausführbar markiert. Führen Sie einmal `chmod +x run-macos.command` aus. Wenn Sie
        das Projekt als ZIP heruntergeladen statt geklont haben, verweigert macOS
        möglicherweise auch das Öffnen der Datei; klicken Sie sie beim ersten Mal mit der
        rechten Maustaste an und wählen Sie **Öffnen**, um dies zu erlauben.

=== "Linux"

    Führen Sie es von einem Terminal aus:

    ```bash
    cd app
    ./run-linux.sh
    ```

    !!! note "Wenn er nicht startet"
        Führen Sie einmal `chmod +x run-linux.sh` aus, um die Datei als ausführbar zu
        markieren. Auf einem Rechner ohne Desktop kann der Starter keinen Browser für Sie
        öffnen, daher gibt er stattdessen die Adresse aus — öffnen Sie sie selbst.

Welchen Starter Sie auch verwenden, er tut dieselben drei Dinge: Er startet beide Hälften
der App (das Back-End und den Browser-Teil), er öffnet Ihren Browser unter
**http://127.0.0.1:5173** und er findet die richtige Python-Umgebung für Sie.

Lassen Sie das Terminalfenster während der Arbeit geöffnet. Wenn Sie es schließen oder
++ctrl+c++ drücken, wird die gesamte App gestoppt.

## Der manuelle Weg (jedes Betriebssystem)

Wenn Sie es vorziehen, die beiden Teile selbst zu starten, öffnen Sie **zwei** Terminals.

**Terminal 1 — das Back-End:**

```bash
cd app/backend
python app.py
```

Warten Sie, bis angezeigt wird, dass es unter `127.0.0.1:5050` läuft.

**Terminal 2 — der Browser-Teil:**

```bash
cd app/frontend
npm run dev
```

Öffnen Sie dann selbst **http://127.0.0.1:5173** in Ihrem Browser.

!!! note
    Stellen Sie sicher, dass Sie die conda-Umgebung (`conda activate
    eventcamera-blender`) in dem Terminal aktiviert haben, das das Back-End ausführt.

## Eine Grafikkarte wählen (erster Start)

Beim allerersten Öffnen der App werden Sie gefragt, welche Grafikkarte (GPU) zum Zeichnen
der Punktwolke verwendet werden soll. Sie haben drei Möglichkeiten:

- **Dediziert** — eine dedizierte Grafikkarte (am schnellsten; wählen Sie diese, wenn Sie
  eine haben).
- **Integriert** — die in Ihren Prozessor eingebaute Grafik (für kleinere Aufnahmen
  ausreichend).
- **Standard** — das System entscheiden lassen.

Sie können dies später unter **Einstellungen → Allgemein → GPU** ändern. Die Statusleiste
am unteren Rand zeigt immer die tatsächlich verwendete Grafikkarte an.

## Auf einem entfernten Server ausführen

Wenn die Aufnahmen und die Software auf einem **anderen Rechner** liegen (zum Beispiel
einem Laborserver), ist der einfachste und sicherste Weg, die App zu erreichen, ein
**SSH-Tunnel**. Führen Sie auf Ihrem eigenen Computer aus:

```bash
ssh -L 5173:127.0.0.1:5173 user@your-server
```

Öffnen Sie dann **http://127.0.0.1:5173** in Ihrem lokalen Browser. Alles läuft auf dem
Server; nur die Anzeige kommt zu Ihnen.

!!! tip
    Sie müssen nur Port **5173** weiterleiten. Der Browser-Teil leitet seine eigenen
    Anfragen an das Back-End auf dem Server weiter, sodass Sie Port 5050 nicht freigeben
    müssen.

Alternativ können Sie in einem vertrauenswürdigen lokalen Netzwerk den Browser-Teil mit
`npm run dev -- --host 0.0.0.0` starten und `http://<server-ip>:5173` öffnen. Tun Sie dies
**nur** in einem Netzwerk, dem Sie vertrauen, da es keinen Passwortschutz gibt.

---

Die App läuft. Weiter: [Schnellstart: Ihre ersten Labels](quick-start.md).
