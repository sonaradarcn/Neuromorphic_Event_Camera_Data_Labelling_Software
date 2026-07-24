# Labels verwalten

!!! info "Maschinelle Übersetzung"
    Diese Übersetzung wurde von einem KI-Sprachmodell erstellt und kann Ungenauigkeiten enthalten.

Ein **Label** ist eine Klasse, die Sie Ereignissen zuweisen — zum Beispiel „Fahrzeug",
„Fußgänger" oder „Rauschen". Diese Seite behandelt alles rund um Labels: das Erstellen, die
Auswahl des aktiven Labels, das Anwenden auf eine Auswahl, das Löschen und das Ablesen der
Zählungen. All dies geschieht im Abschnitt **Labels** des linken Panels.

<figure markdown="span">
  ![Das linke Panel mit Datensatz, Statistik und Labels](../assets/09-left-panel.png){ .glb }
  <figcaption>Das linke Panel. <strong>Labels</strong> befindet sich unten; <strong>Statistik</strong> darüber.</figcaption>
</figure>

## Ein Label erstellen

Neue Projekte beginnen **ohne Labels**, Sie erstellen also Ihre eigenen.

1. Klicken Sie im Abschnitt **Labels** auf das Feld **Neues Label…**.
2. Geben Sie einen Klassennamen ein, zum Beispiel `Vehicle`.
3. Drücken Sie ++enter++ (oder klicken Sie auf das **+**). → Ein farbiger Chip mit diesem
   Namen erscheint in der Liste.

<figure markdown="span">
  ![Das linke Panel nach dem Erstellen eines Labels „Vehicle"](../assets/15-labels-panel.png){ .glb }
  <figcaption>Ein neues Label „Vehicle". Seine Farbe wird automatisch gewählt.</figcaption>
</figure>

Wiederholen Sie dies, um so viele Klassen hinzuzufügen, wie Sie benötigen.

## Das aktive Label wählen

Das **aktive** Label ist dasjenige, das angewendet wird, wenn Sie eine Auswahl zuweisen. Es
ist immer nur ein Label gleichzeitig aktiv.

- **Klicken Sie auf einen Chip** in der Label-Liste, um ihn zu aktivieren, **oder**
- Drücken Sie ++1++, ++2++ oder ++3++, um das **erste**, **zweite** oder **dritte** Label zu aktivieren.

## Einer Auswahl ein Label zuweisen

Sobald Sie [einige Ereignisse ausgewählt](selection.md) und das aktive Label gewählt haben:

- Drücken Sie ++enter++, **oder**
- Klicken Sie im Abschnitt **Labels** auf **Auswahl zuweisen**.

→ Die ausgewählten Ereignisse nehmen die Farbe des aktiven Labels an. Die Schaltfläche zeigt
eine Zählung in Klammern, zum Beispiel **Auswahl zuweisen (1 240)**, die Ihnen mitteilt, wie
viele Ereignisse beschriftet werden.

## Labels von einer Auswahl entfernen

Um die Labels von Ereignissen zu entfernen, die Sie ausgewählt haben:

- Drücken Sie ++delete++ oder ++backspace++, **oder**
- Klicken Sie im Abschnitt **Labels** auf **Auswahl löschen**.

→ Diese Ereignisse werden wieder **nicht beschriftet**. Dies löscht die Label-Klasse selbst
nicht.

## Alle Labels auf einmal entfernen

Um alle Labels aus der gesamten Aufnahme zu entfernen, verwenden Sie **Alle Labels löschen**.
Die App bittet Sie zuerst um Bestätigung:

> Jedes Ereignis wird nicht beschriftet.

!!! warning "Dies betrifft die gesamte Aufnahme"
    **Alle Labels löschen** entfernt Labels von *jedem* Ereignis, nicht nur von Ihrer Auswahl.
    Verwenden Sie es nur, wenn Sie die Beschriftung von vorne beginnen möchten.

## Eine Label-Klasse löschen

Um eine Klasse vollständig aus der Liste zu entfernen, löschen Sie das Label. Die App bittet
Sie mit dem Namen des Labels um Bestätigung:

> Label „Vehicle" löschen? Dies kann nicht rückgängig gemacht werden.

## Die Zählungen ablesen

Zwei Stellen zeigen Ihnen, wie Ihre Beschriftung vorankommt.

### Statistik (linkes Panel)

Der Abschnitt **Statistik** zeigt:

- **Gesamt** — die Gesamtzahl der Ereignisse im sichtbaren Fenster.
- **Nicht beschriftet** — wie viele davon noch kein Label haben.

### Label-Histogramm (rechtes Panel)

Das **Label-Histogramm** im rechten Panel zeigt einen Balken für jede Klasse und zählt die ihr
zugewiesenen Ereignisse. Es aktualisiert sich, während Sie beschriften.

<figure markdown="span">
  ![Das mit Zählungen gefüllte Label-Histogramm](../assets/15b-label-histogram.png){ .glb }
  <figcaption>Das Label-Histogramm. Jeder Balken zählt die Ereignisse, die dieses Label tragen.</figcaption>
</figure>

## Einen einzelnen Punkt untersuchen

Klicken Sie bei aktivem Werkzeug **Verschieben** auf ein einzelnes Ereignis, um seine Details
in einem Tooltip zu sehen.

<figure markdown="span">
  ![Ein Tooltip für ein einzelnes Ereignis](../assets/16-point-tooltip.png){ .glb }
  <figcaption>Der Einzelpunkt-Tooltip zeigt die ID, das Label und die Polarität des Ereignisses.</figcaption>
</figure>

Der Tooltip zeigt:

- **Ereignis-ID** — die Nummer des Ereignisses.
- **Label** — sein aktuelles Label, falls vorhanden.
- **Polarität** — **ON (1)** oder **OFF (0)**.

Er bietet außerdem die Aktionen **Fokussieren**, **Anwenden** und **Löschen** für diesen Punkt.

## Rückgängig und Wiederholen

Nichts ist endgültig, bis Sie exportieren — Sie können also gefahrlos mit dem Beschriften
experimentieren.

| Aktion | Wie |
| --- | --- |
| **Rückgängig** | ++ctrl+z++, die Schaltfläche Rückgängig in der Symbolleiste oder **Bearbeiten → Rückgängig**. |
| **Wiederholen** | ++ctrl+y++, die Schaltfläche Wiederholen in der Symbolleiste oder **Bearbeiten → Wiederholen**. |

!!! tip "Alles ist rückgängig machbar"
    Jede Beschriftungsaktion kann rückgängig gemacht werden, einschließlich der vom
    KI-Assistenten vorgenommenen Änderungen. Wenn etwas schiefgeht, drücken Sie ++ctrl+z++,
    bis alles wieder so ist, wie Sie es wollten.

---

Weiter: [Bereiche & Filter](filters.md) oder [Propagationstracking](tracking.md).
