# Eine KI-Beschriftungssitzung durchführen

!!! info "Maschinelle Übersetzung"
    Diese Übersetzung wurde von einem KI-Sprachmodell erstellt und kann Ungenauigkeiten enthalten.

Diese Seite führt durch eine tatsächliche KI-gestützte Sitzung von Anfang bis Ende. Sie setzt
voraus, dass Sie bereits die [Einrichtung](setup.md) durchlaufen haben und dass **„MCP-Betrieb
zulassen"** eingeschaltet ist.

Denken Sie an das Modell: **Ihr KI-Programmierassistent** (zum Beispiel Claude Code) läuft
separat auf **demselben Computer** und erledigt die Arbeit; die App hält das Projekt geöffnet,
stellt es dem Assistenten zur Verfügung und zeigt Ihnen den Status an.

<figure markdown="span">
  ![Der MCP-Statuschip in der unteren linken Ecke](../assets/22-mcp-chip.png){ .glb }
  <figcaption>Beobachten Sie den MCP-Statuschip, während der Assistent arbeitet.</figcaption>
</figure>

## Schritt für Schritt

1. **Öffnen Sie Ihr Projekt in der App und lassen Sie es geöffnet.** Der Assistent kann nur
   das aktuell geöffnete Projekt berühren, lassen Sie es also im Vordergrund.
2. **Beschriften Sie zuerst einige Beispiele von Hand.** Wählen Sie eine Klasse und beschriften
   Sie mehrere klare Beispiele davon mit dem [Zauberstab](../labelling/wand.md) oder dem
   [Lasso](../labelling/selection.md). Diese Beispiele sind das, woran sich die KI kalibriert
   — je repräsentativer sie sind, desto besser die Ergebnisse.
3. **Bitten Sie Ihren KI-Assistenten, die Arbeit zu erledigen.** Bitten Sie in Ihrem
   KI-Programmierassistenten (der auf demselben Rechner läuft), die Beschriftung für das
   geöffnete Projekt zu **kalibrieren und zu vervollständigen**.
4. **Sehen Sie ihm bei der Arbeit zu.** Die Ansicht **aktualisiert sich von selbst**, während
   der Assistent beschriftet. Der **MCP-Statuschip** unten links ändert sich:
    - **„MCP aktiv"** (bernsteinfarben), während er beschriftet.
    - **„MCP inaktiv"** (grün), wenn er fertig ist.
5. **Prüfen Sie, was er getan hat.** Klicken Sie auf den **Statuschip**, um den Dialog
   **Letzte MCP-Operationen** zu öffnen, der auflistet, was der Assistent geändert hat. Klicken
   Sie auf **Aktualisieren**, um die Liste zu aktualisieren.

## KI-Änderungen rückgängig machen

Jede Änderung, die der Assistent vornimmt, geht in denselben **Rückgängig-Verlauf** ein wie
Ihre eigene Arbeit.

- Drücken Sie ++ctrl+z++, um die letzte KI-Änderung rückgängig zu machen. Drücken Sie erneut,
  um weiter zurückzugehen.

!!! tip
    Da KI-Änderungen rückgängig machbar sind, können Sie den Assistenten einen Versuch
    machen lassen, das Ergebnis überprüfen und es einfach rückgängig machen, wenn es Ihnen
    nicht gefällt. Nichts ist endgültig, bis Sie exportieren.

## Den Assistenten stoppen

Um den Assistenten in jedem Moment zu blockieren:

1. Öffnen Sie **Einstellungen → MCP**.
2. Schalten Sie **„MCP-Betrieb zulassen"** aus.

Solange es ausgeschaltet ist, werden *alle MCP-Beschriftungsoperationen abgelehnt* — der
Assistent kann nichts ändern, selbst wenn das Projekt noch geöffnet ist.

!!! note "Kein Fehler"
    Wenn Ihr Assistent meldet, dass MCP deaktiviert ist oder das Projekt nicht geöffnet ist,
    ist das ein **Sicherheitsmechanismus**, kein Fehler. Öffnen Sie das Projekt und schalten
    Sie **„MCP-Betrieb zulassen"** wieder ein. Siehe
    [Fehlerbehebung](../reference/troubleshooting.md#mcp-is-disabled-or-project-not-open-in-the-app).

## Verwandte Seiten

- [Was der KI-Modus tut](overview.md) — wie die Kalibrierung funktioniert.
- [Wann man es verwendet (und wann nicht)](when-to-use.md) — die richtigen Aufnahmen wählen.
- [Einrichtung](setup.md) — Installation und der Schalter „MCP zulassen".
