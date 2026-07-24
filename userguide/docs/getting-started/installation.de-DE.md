# Voraussetzungen & Installation

!!! info "Maschinelle Übersetzung"
    Diese Übersetzung wurde von einem KI-Sprachmodell erstellt und kann Ungenauigkeiten enthalten.

Diese Seite erklärt, was Sie auf Ihrem Computer benötigen und wie Sie Event Label Studio
zum ersten Mal installieren. Dies müssen Sie nur einmal tun.

## Was Sie benötigen

| Element | Details |
| --- | --- |
| **Betriebssystem** | Windows, macOS oder Linux. Windows hat einen Ein-Klick-Starter; andere Systeme starten die App mit zwei Befehlen. |
| **Ein Webbrowser** | Google Chrome wird empfohlen. Die App läuft im Browser. |
| **Python 3.10** | Installiert über eine *conda*-Umgebung (unten erklärt). |
| **Node.js 18 oder neuer** | Wird benötigt, um den Teil der App auszuführen, den Sie im Browser sehen. |
| **Ihre Aufnahmen** | Eine oder mehrere Ereigniskamera-Aufnahmen im Format `.es`. |

!!! info "Was ist conda?"
    *Conda* ist ein kostenloses Werkzeug, das Python und alle zusätzlichen Bestandteile
    installiert, die die Software benötigt, ohne etwas anderes auf Ihrem Computer zu
    stören. Wenn Sie es nicht haben, installieren Sie zuerst **Miniconda** von der
    offiziellen Website.

## Schritt 1 — Die Software herunterladen

Laden Sie das Projekt von GitHub herunter oder klonen Sie es:

```bash
git clone https://github.com/sonaradarcn/Event-Label-Studio.git
cd Event-Label-Studio
```

Wenn Sie stattdessen eine `.zip`-Datei erhalten haben, entpacken Sie sie und öffnen Sie
den entstandenen Ordner in einem Terminal.

## Schritt 2 — Die Python-Umgebung erstellen

Führen Sie im Projektordner aus:

```bash
conda env create -f environment.yml
conda activate eventcamera-blender
```

Der erste Befehl liest die enthaltene Datei `environment.yml` und installiert Python 3.10
zusammen mit jedem Paket, das das Back-End benötigt (Flask, NumPy, SciPy und andere). Das
kann einige Minuten dauern. Der zweite Befehl schaltet Ihr Terminal in diese neue
Umgebung um, die nun **eventcamera-blender** heißt.

## Schritt 3 — Den Browser-Teil installieren

```bash
cd prototype/frontend
npm install
cd ../..
```

Dies lädt die von der Oberfläche verwendeten Pakete herunter. Auch dies muss nur einmal
getan werden.

## Schritt 4 (optional) — Den KI-Assistenten aktivieren

Der KI-gestützte Beschriftungsmodus benötigt zwei zusätzliche Python-Pakete, die **nicht**
Teil von `environment.yml` sind:

```bash
pip install pillow "mcp[cli]"
```

Sie können dies jetzt überspringen und später nachholen, wenn Sie sich entscheiden, den
KI-Modus auszuprobieren. Siehe [Einrichtung](../ai/setup.md) für den Rest der
KI-Einrichtung.

## Schritt 5 — Ihre Aufnahmen hinzufügen

Legen Sie Ihre `.es`-Aufnahmen in diesen Ordner innerhalb des Projekts:

```
event_camera_get_started/recordings/
```

Sie erscheinen dann, wenn Sie in der App eine Aufnahme importieren.

---

Die Installation ist abgeschlossen. Weiter: [Die App starten](launching.md).

!!! warning "Kein Passwortschutz"
    Event Label Studio hat keine Anmeldung und kein Passwort. Führen Sie es nur auf Ihrem
    eigenen Computer oder in einem vertrauenswürdigen Netzwerk aus. Wenn Sie es von einem
    anderen Rechner aus erreichen müssen, verwenden Sie die SSH-Tunnel-Methode, die in
    [Die App starten](launching.md#running-on-a-remote-server) beschrieben ist.
