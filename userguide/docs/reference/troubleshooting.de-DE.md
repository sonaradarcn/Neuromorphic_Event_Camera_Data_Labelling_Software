# Fehlerbehebung

!!! info "Maschinelle Übersetzung"
    Diese Übersetzung wurde von einem KI-Sprachmodell erstellt und kann Ungenauigkeiten enthalten.

Häufige Probleme und wie man sie behebt.

## Die App öffnet sich nicht im Browser

- Prüfen Sie, dass **beide** Teile laufen. Mit dem Starter für Ihre Plattform geschieht dies
  automatisch; wenn Sie
  manuell starten, müssen das Backend (`python app.py`) **und** der Browser-Teil
  (`npm run dev`) gleichzeitig laufen.
- Öffnen Sie **http://127.0.0.1:5173** (nicht 5050). Port 5050 ist das Backend und ist nicht
  dafür gedacht, direkt betrachtet zu werden.
- Wenn das Terminal, das den Starter ausführt, geschlossen wurde, stoppt die App. Starten Sie es
  erneut.

## Nichts passiert, wenn ich eine Einstellung auf der Serverseite ändere

Das Backend lädt sich **nicht** automatisch neu. Wenn Sie Backend-Code oder -Konfiguration
geändert haben, stoppen und starten Sie es neu (den Starter schließen und erneut ausführen oder
`python app.py` neu starten). Der Browser-Teil hingegen aktualisiert sich von selbst.

## Eine große Aufnahme öffnet sich sehr langsam

Die Oberfläche bleibt bis zu etwa **20 Millionen Ereignissen** flüssig. Größere Aufnahmen
brauchen merklich länger zum Laden, weil die Daten aufgebaut und an den Browser übertragen
werden müssen. Die Aufnahme öffnet sich trotzdem; sie braucht einfach Geduld. Tipps:

- Verwenden Sie **Bereiche & Filter**, um nur das Zeitfenster zu laden, an dem Sie gerade
  arbeiten. Siehe [Bereiche & Filter](../labelling/filters.md).
- Verringern Sie den **Stichprobe**-Wert, um während des Navigierens weniger Punkte in der
  Vorschau anzuzeigen.

## „MCP ist deaktiviert" oder „Projekt in der App nicht geöffnet"

Dies sind **Sicherheitsmeldungen, keine Fehler**. Der KI-Assistent darf nur das Projekt
berühren, das aktuell in der App geöffnet ist, und nur, wenn der KI-Modus eingeschaltet ist.
Um sie zu beheben:

- Öffnen Sie das Projekt, an dem die KI arbeiten soll, und lassen Sie die App im Vordergrund.
- Aktivieren Sie **Einstellungen → MCP → „MCP-Betrieb zulassen"**.

Siehe [Eine KI-Beschriftungssitzung durchführen](../ai/using.md).

## Die angezeigte Grafikkarte ist falsch, oder die Anzeige läuft über die falsche Karte

Die Statusleiste zeigt die Karte, die die Ansicht **tatsächlich** zeichnet. Wenn eine externe
Grafikkarte die Anzeige antreibt, kann der Browser nicht auf die eingebaute Karte zurückgreifen,
solange diese Anzeige angeschlossen ist — das ist eine Einschränkung des Betriebssystems, nicht
der App. Sie können unter **Einstellungen → Allgemein → GPU** eine bevorzugte Karte wählen.

## Der Zauberstab wählt viel zu viel aus (die gesamte Szene)

Bei **dichten** Aufnahmen oder wenn sich die Kamera selbst bewegt, füllen Ereignisse das Bild,
und das Regionenwachstum des Zauberstabs verbindet alles miteinander. Das ist zu erwarten.
Verwenden Sie in diesen Situationen stattdessen die Werkzeuge **Rechteck oder Lasso** (beide
funktionieren in der 3D-Ansicht) — sie funktionieren bei jeder Dichte.
Siehe [Der Zauberstab](../labelling/wand.md#when-the-wand-works-and-when-it-does-not).

## Meine Labels sind verschwunden / ich habe einen Fehler gemacht

Drücken Sie ++ctrl+z++, um rückgängig zu machen. Dies umfasst auch die vom KI-Assistenten
vorgenommenen Änderungen, die in denselben Rückgängig-Verlauf eingehen. Sie können mehrere
Schritte hintereinander rückgängig machen.

## Immer noch nicht weiter?

Öffnen Sie ein Issue auf der GitHub-Seite des Projekts:
[github.com/sonaradarcn/Event-Label-Studio](https://github.com/sonaradarcn/Event-Label-Studio).
