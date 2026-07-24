# Auswahlwerkzeuge

!!! info "Maschinelle Übersetzung"
    Diese Übersetzung wurde von einem KI-Sprachmodell erstellt und kann Ungenauigkeiten enthalten.

Das Beschriften erfolgt immer in zwei Schritten: Zuerst **wählen** Sie eine Gruppe von
Ereignissen aus, dann **weisen** Sie ihnen ein Label zu. Diese Seite behandelt den ersten
Schritt — die Werkzeuge zur Auswahl der Ereignisse, die Sie meinen. Das Zuweisen von Labels
wird unter [Labels verwalten](labels.md) beschrieben.

## Die Werkzeuge in der Symbolleiste

Die Auswahlwerkzeuge befinden sich in der **Symbolleiste** (toolbar). Klicken Sie ein
Werkzeug an, um dorthin zu wechseln, oder drücken Sie den zugehörigen Buchstaben.

<figure markdown="span">
  ![Die Auswahlwerkzeuge in der Symbolleiste](../assets/08-toolbar.png){ .glb }
  <figcaption>Die Auswahlwerkzeuge: <strong>Verschieben</strong>, <strong>Rechteck</strong>, <strong>Lasso</strong> und <strong>Zauberstab</strong>. Das Werkzeug <strong>Kreis</strong> erscheint in der XY-Ansicht.</figcaption>
</figure>

| Werkzeug | Taste | Wo | Was es tut |
| --- | --- | --- | --- |
| **Verschieben** (Pan) | — | 3D und XY | Die Standardeinstellung. Bewegt die Ansicht; ein einzelner Klick untersucht einen Punkt. |
| **Rechteck** (Box) | ++b++ | 3D und XY | Ziehen Sie ein Rechteck auf, um die darin liegenden Ereignisse auszuwählen. |
| **Kreis** (Circle) | ++c++ | Nur XY | Malen Sie mit einem runden Pinsel über Ereignisse, um sie auszuwählen. |
| **Lasso** | ++l++ | 3D und XY | Zeichnen Sie eine freie Form, um die darin liegenden Ereignisse auszuwählen. |
| **Zauberstab** (Wand) | ++w++ | Nur 3D | Erweitert eine Auswahl ausgehend von einem einzelnen Klick. Siehe [Der Zauberstab](wand.md). |

!!! note "Manche Werkzeuge sind ansichtsspezifisch"
    Das Werkzeug **Kreis** erscheint nur in der **XY**-Ansicht, und der **Zauberstab**
    funktioniert nur in der **3D**-Ansicht. Wenn Sie ein Werkzeug nicht sehen können,
    wechseln Sie zuerst die Ansicht.

## Rechteckauswahl

1. Klicken Sie auf **Rechteck** (oder drücken Sie ++b++).
2. Ziehen Sie ein Rechteck über die gewünschten Ereignisse. → Die darin liegenden
   Ereignisse werden ausgewählt und hervorgehoben.

<figure markdown="span">
  ![Eine Rechteckauswahl über der 3D-Punktwolke](../assets/12-box-selection.png){ .glb }
  <figcaption>Eine Rechteckauswahl. Alles innerhalb des Rechtecks wird ausgewählt.</figcaption>
</figure>

## Lassoauswahl

1. Klicken Sie auf **Lasso** (oder drücken Sie ++l++).
2. Zeichnen Sie eine freie Umrisslinie um die gewünschten Ereignisse und lassen Sie dann
   los. → Die Ereignisse innerhalb der Form werden ausgewählt.

<figure markdown="span">
  ![Eine Lassoauswahl über der Punktwolke](../assets/13-lasso-selection.png){ .glb }
  <figcaption>Eine Lassoauswahl folgt genau der Form, die Sie zeichnen — nützlich für unregelmäßige Umrisse.</figcaption>
</figure>

## Kreisauswahl (nur XY)

1. Wechseln Sie in die **XY**-Ansicht.
2. Klicken Sie auf **Kreis** (oder drücken Sie ++c++).
3. Stellen Sie mit dem Schieberegler **Radius** die Pinselgröße ein.
4. Ziehen Sie über die Ereignisse, um sie in die Auswahl zu malen.

## Auswahlen mit Zusatztasten kombinieren

Standardmäßig **ersetzt** jede neue Auswahl die vorherige. Halten Sie beim Auswählen eine
Taste gedrückt, um sie stattdessen zu kombinieren.

| Beim Auswählen… | Ergebnis |
| --- | --- |
| Einfacher Klick / Ziehen | Die aktuelle Auswahl **ersetzen**. |
| ++shift++ halten | Zur aktuellen Auswahl **hinzufügen**. |
| ++ctrl++ halten | Von der aktuellen Auswahl **abziehen**. |

!!! tip "Schwierige Objekte schrittweise aufbauen"
    Beginnen Sie mit einem groben Rechteck, halten Sie dann ++shift++, um die verpassten
    Teile hinzuzufügen, und halten Sie ++ctrl++, um versehentlich erfasste Teile
    zu entfernen. (Auf einem Mac verwenden Sie ++cmd++ anstelle von ++ctrl++.)

## Durch die Tiefe hindurch auswählen

In der 3D-Ansicht erfasst eine bildschirmbasierte Auswahl normalerweise nur die Punkte, die
der Kamera am nächsten sind. Aktivieren Sie das Kontrollkästchen **Durchgehend** (Through),
damit die Auswahl **durch die gesamte Tiefe** der Punktwolke reicht und auch alle Punkte
hinter Ihrer Form erfasst.

- **Durchgehend aus** — wählt nur die sichtbaren, vorne liegenden Punkte aus.
- **Durchgehend ein** — wählt alles aus, was die Form abdeckt, von vorne bis hinten.

## Praktische Auswahlbefehle

| Befehl | Wie | Was er tut |
| --- | --- | --- |
| **Alles auswählen** | ++ctrl+a++ oder **Bearbeiten → Alles auswählen** | Wählt jedes sichtbare Ereignis aus. |
| **Auswahl aufheben** | ++esc++ | Hebt die aktuelle Auswahl auf. |
| **Auswahl löschen** (Clear Selected) | Schaltfläche **Auswahl löschen** (linkes Panel) | Entfernt die Labels von den ausgewählten Ereignissen. |

!!! warning "Auswahl aufheben vs. Auswahl löschen"
    ++esc++ hebt nur die **Auswahl auf** — es gibt die hervorgehobenen Ereignisse frei und
    ändert keine Labels. **Auswahl löschen** hingegen **entfernt die Labels** dieser
    Ereignisse. Siehe [Labels verwalten](labels.md).

---

Weiter: [Der Zauberstab](wand.md) oder [Labels verwalten](labels.md).
