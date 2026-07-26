# Die App starten

!!! info "Maschinelle Übersetzung"
    Diese Übersetzung wurde von einem KI-Sprachmodell erstellt und kann Ungenauigkeiten enthalten.

Sobald die Software [installiert](installation.md) ist, starten Sie sie jedes Mal so,
wenn Sie sie verwenden möchten.

## Der einfache Weg (Windows)

Doppelklicken Sie auf **`app\run.bat`** im Hauptprojektordner oder führen Sie es von einem
Terminal aus:

```bat
app\run.bat
```

Dies startet beide Hälften der App (das Back-End und den Browser-Teil) und öffnet dann
automatisch Ihren Browser unter **http://127.0.0.1:5173**. `app\run.bat` findet die richtige
Python-Umgebung für Sie.

Lassen Sie das schwarze Terminalfenster während der Arbeit geöffnet — beim Schließen wird
die App gestoppt.

## Der manuelle Weg (jedes Betriebssystem)

Wenn Sie nicht unter Windows arbeiten oder es vorziehen, die Teile selbst zu starten,
öffnen Sie **zwei** Terminals.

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
