# FAQ

!!! info "Maschinelle Übersetzung"
    Diese Übersetzung wurde von einem KI-Sprachmodell erstellt und kann Ungenauigkeiten enthalten.

Kurze Antworten auf häufige Fragen. Wenn Ihre nicht dabei ist, versuchen Sie es mit der
[Fehlerbehebung](troubleshooting.md).

## Kann ich dieselbe Aufnahme zweimal importieren?

Ja. Beim Importieren fragt ein Dialog **„Projekt benennen"** nach einem Namen. Wenn Sie
**dieselbe Aufnahme unter einem anderen Namen** importieren, wird ein unabhängiges Projekt
erstellt, sodass Sie getrennte Label-Sätze für dieselbe Aufnahme behalten können. Wenn Sie
einen bereits vorhandenen Namen wiederverwenden, teilt Ihnen die App mit: *„Ein Projekt mit
diesem Namen existiert bereits — es wird geöffnet statt erneut importiert."*

## Kommen neue Projekte mit Labels?

Nein. Neue Projekte beginnen mit **keinen vordefinierten Labels** — einem leeren Schema. Sie
erstellen Ihre eigenen Label-Klassen mit dem Feld **„Neues Label…"**. Siehe
[Labels verwalten](../labelling/labels.md).

## Warum kann ich Ereignisse nicht nach Zeit einfärben?

In diesem Build können Sie das nicht. Nicht beschriftete Ereignisse werden nur nach
**Polarität** eingefärbt (ON in einer Farbe, OFF in einer anderen). Es gibt kein Steuerelement,
um sie nach Zeitstempel einzufärben. Siehe [Farben, Punktgröße &amp; Panels](../viewing/display.md)
für die vorhandenen Farboptionen.

## Werden meine Daten irgendwohin hochgeladen?

Nein. Alles läuft **lokal** auf Ihrem eigenen Rechner — der Browser-Teil, das Backend und (wenn
Sie ihn verwenden) der KI-Assistent. Es wird nichts auf irgendeinen Server hochgeladen.

## Können andere Personen es über das Netzwerk nutzen?

Nur über eine **vertrauenswürdige Verbindung**. Die App hat **keine Anmeldung und kein
Passwort**, daher ist der sichere Weg, sie von einem anderen Rechner aus zu erreichen, ein
**SSH-Tunnel** (`ssh -L 5173:127.0.0.1:5173 user@server`). Siehe
[Die App starten](../getting-started/launching.md#running-on-a-remote-server). Machen Sie sie
nur in Netzwerken zugänglich, denen Sie vertrauen.

## Wie mache ich eine KI-Änderung rückgängig?

Drücken Sie ++ctrl+z++. Änderungen des [KI-Assistenten](../ai/overview.md) gehen in denselben
**Rückgängig-Verlauf** ein wie Ihre eigenen, sodass Sie sie genau wie manuelle Änderungen
zurücknehmen können.

## Welche Formate kann ich exportieren?

Drei: **.npz** (Labels), **.ply** (Punktwolke) und **.csv** (Tabelle). Sie können mehrere auf
einmal exportieren. Siehe [Labels & Daten exportieren](../projects/export.md).

## Warum hat der Zauberstab die gesamte Szene ausgewählt?

Weil die Aufnahme **dicht** ist oder sich die **Kamera bewegt**. In diesen Fällen füllen
Ereignisse das Bild, und der [Zauberstab](../labelling/wand.md) verbindet alles zu einer
Auswahl. Das ist zu erwarten — wechseln Sie zum Werkzeug **Lasso** oder **Rechteck**, die bei
jeder Dichte funktionieren.

## Wie viele Ereignisse kann es verarbeiten?

Die Oberfläche bleibt bis zu etwa **20 Millionen Ereignissen** flüssig. Größere Aufnahmen
öffnen sich trotzdem — sie brauchen einfach länger zum Laden und Übertragen an den Browser. Das
Backend selbst kann rund **167 Millionen Ereignisse** verarbeiten. Verwenden Sie
[Bereiche & Filter](../labelling/filters.md), um ein kleineres Fenster zu laden und die Dinge
schnell zu halten.

## Warum beschriftet der KI-Assistent meine Aufnahme nicht?

Wenn er **ablehnt**, ist die Aufnahme wahrscheinlich **dicht** oder wurde mit einer **bewegten
Kamera** gefilmt, sodass seine Geometriestufe die Objekte nicht trennen kann. Das ist
beabsichtigt — er hält lieber an, als zu raten. Beschriften Sie solche Aufnahmen von Hand.
Siehe [Wann man es verwendet (und wann nicht)](../ai/when-to-use.md).

## Muss ich nach einer Änderung neu starten?

Nur bei **Backend**-Änderungen — das Flask-Backend lädt sich nicht von selbst neu, starten Sie
es also neu (`app\run.bat` schließen und erneut ausführen oder `python app.py` neu starten). Der
Browser-Teil aktualisiert sich von selbst.

## Was macht das Tastenkürzel ++ctrl+s++?

Es ist **Laden** — es wendet die aktuellen [Bereiche & Filter](../labelling/filters.md) an und
aktualisiert das sichtbare Fenster. Es speichert **keine** Datei; das Speichern erfolgt über
[Labels exportieren…](../projects/export.md).

---

Haben Sie noch eine Frage? Siehe [Fehlerbehebung](troubleshooting.md) oder öffnen Sie ein Issue
auf [GitHub](https://github.com/sonaradarcn/Event-Label-Studio).
