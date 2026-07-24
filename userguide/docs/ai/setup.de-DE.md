# Einrichtung

!!! info "Maschinelle Übersetzung"
    Diese Übersetzung wurde von einem KI-Sprachmodell erstellt und kann Ungenauigkeiten enthalten.

Bevor Sie den [KI-Modus](overview.md) verwenden können, müssen Sie zwei zusätzliche Teile
installieren und ihn einschalten. Dies müssen Sie nur einmal tun. Diese ganze Seite ist
optional — überspringen Sie sie, wenn Sie den KI-Assistenten nicht verwenden.

<figure markdown="span">
  ![Einstellungen → MCP mit Installationsstatus, Installationsanleitung und dem Schalter „MCP zulassen"](../assets/29-settings-mcp.png){ .glb }
  <figcaption>Einstellungen → MCP zeigt den Installationsstatus, eine Installationsanleitung und den Schalter „MCP zulassen".</figcaption>
</figure>

## Schritt 1 — Die zusätzlichen Python-Pakete installieren

Der KI-Modus benötigt zwei Python-Pakete, die **nicht** Teil der Standardinstallation sind.
Führen Sie in einem Terminal mit aktiver conda-Umgebung des Projekts aus:

```bash
pip install pillow "mcp[cli]"
```

!!! note
    Wenn Sie dies bereits während der [Installation](../getting-started/installation.md) getan
    haben, können Sie diesen Schritt überspringen.

## Schritt 2 — Einstellungen → MCP öffnen

1. Klicken Sie in der Menüleiste auf **Einstellungen**. Das Einstellungsfenster öffnet sich.
2. Wählen Sie den Abschnitt **MCP**.

Das Panel zeigt den aktuellen **Installationsstatus** mit zwei Prüfungen:

- **„In .mcp.json registriert"** — der KI-Assistent weiß, wie er die App erreicht.
- **„mcp Python-Paket installiert"** — das Paket aus Schritt 1 ist vorhanden.

## Schritt 3 — Bei Ihrem KI-Assistenten registrieren

Wenn der Status noch nicht vollständig ist, bietet das Panel eine **Installationsanleitung** —
einen vorgefertigten Prompt, den Sie an Ihren KI-Programmierassistenten übergeben:

> *„Fügen Sie diesen Prompt in Claude Code ein, und es installiert und registriert den MCP
> automatisch."*

1. Klicken Sie auf **Kopieren**, um den Prompt zu kopieren.
2. Fügen Sie ihn in Ihren KI-Programmierassistenten ein (zum Beispiel Claude Code).
3. Lassen Sie den Assistenten laufen — er installiert und registriert den MCP für Sie.
4. **Starten Sie Ihren KI-Assistenten neu**, damit er die neue Registrierung übernimmt.

## Schritt 4 — Der KI den Betrieb erlauben

Auch nach der Installation tut die KI nichts, bis Sie es erlauben:

1. Aktivieren Sie zurück in **Einstellungen → MCP** die Option **„MCP-Betrieb zulassen"**.

!!! warning "Der Sicherheitsschalter"
    Wenn **„MCP-Betrieb zulassen"** **aus** ist, werden *„alle
    MCP-Beschriftungsoperationen abgelehnt."* Lassen Sie ihn aus, wann immer Sie nicht aktiv
    eine KI-Sitzung durchführen. Sie können ihn jederzeit ausschalten, um den Assistenten zu
    stoppen.

## Sie sind bereit

Mit den installierten Paketen, dem registrierten MCP und aktivierter Option **„MCP-Betrieb
zulassen"** können Sie eine Sitzung durchführen. Siehe
[Eine KI-Beschriftungssitzung durchführen](using.md).
