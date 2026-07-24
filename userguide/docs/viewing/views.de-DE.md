# 3D- und XY-Ansichten

!!! info "Maschinelle Übersetzung"
    Diese Übersetzung wurde von einem KI-Sprachmodell erstellt und kann Ungenauigkeiten enthalten.

Event Label Studio zeigt Ihre Aufnahme auf zwei Arten: als **3D**-Punktwolke, die Sie frei
drehen können, und als flaches **XY**-Bild, das wie ein normales Kamerabild aussieht. Sie wechseln
jederzeit zwischen ihnen, und Ihre Labels bleiben in beiden exakt gleich.

## Zwischen 3D und XY wechseln

Der Umschalter **3D | XY** befindet sich auf der rechten Seite der **Symbolleiste**.

<figure markdown="span">
  ![Die Symbolleiste in der 3D-Ansicht](../assets/08-toolbar.png){ .glb }
  <figcaption>Die Symbolleiste in <strong>3D</strong>. Der Ansichtsumschalter befindet sich rechts, neben dem Punktgröße-Schieberegler.</figcaption>
</figure>

- Klicken Sie auf **3D**, um die vollständige Punktwolke mit der Zeit als Achse zu sehen.
- Klicken Sie auf **XY**, um die flache Bildebene zu sehen.

## Die 3D-Ansicht

In der 3D-Ansicht ist die Aufnahme eine Wolke aus Punkten. Jeder Punkt ist ein Ereignis, platziert nach
seiner horizontalen Position (x), vertikalen Position (y) und **Zeit** (t). Da die Zeit eine
Achse ist, erscheint ein bewegtes Objekt als **Streifen**, der durch die Wolke verläuft — was es
einfach macht, ganze Objekte zu sehen und auszuwählen.

<figure markdown="span">
  ![Eine Aufnahme in der 3D-Ansicht](../assets/06-project-3d.png){ .glb }
  <figcaption>Die 3D-Ansicht. Bewegte Objekte erscheinen als diagonale Streifen, weil die Zeit eine der Achsen ist.</figcaption>
</figure>

Um sich in der Wolke zu bewegen, verwenden Sie das Werkzeug **Verschieben** (Pan) (die Standardeinstellung) und Ihre Maus:

| Aktion | Wie |
| --- | --- |
| **Umkreisen (drehen)** | Halten Sie die linke Maustaste gedrückt und ziehen Sie. |
| **Verschieben (schieben)** | Ziehen Sie mit der mittleren Maustaste. |
| **Zoomen** | Drehen Sie das Mausrad. |

!!! tip "Die Orientierung verloren?"
    Drehen Sie langsam. Es hilft, ein wenig zu umkreisen, dann zu zoomen, dann wieder zu umkreisen, anstatt
    die Wolke schnell zu drehen.

## Die XY-Ansicht

Die **XY**-Ansicht flacht die Wolke auf die Bildebene ab, sodass sie wie ein Bild von
der Kamera aussieht. Die Zeit ist hier keine Achse mehr; stattdessen bewegen Sie sich durch die Zeit mit der
**Wiedergabeleiste** am unteren Rand.

<figure markdown="span">
  ![Eine Aufnahme in der XY-Ansicht mit der Wiedergabeleiste](../assets/07-project-xy.png){ .glb }
  <figcaption>Die XY-Ansicht. Sie sieht aus wie ein Kamerabild, mit der Wiedergabeleiste darunter.</figcaption>
</figure>

Die XY-Ansicht ist der beste Ort, um die Aufnahme **abzuspielen** und das Werkzeug **Kreis** (Circle)
sowie die [Propagationsverfolgung](../labelling/tracking.md) zu verwenden. Siehe
[Durch die Zeit bewegen](time.md) für die Wiedergabesteuerung.

## Das XY-Bild ausrichten

Wenn die Aufnahme gedreht oder gespiegelt erscheint, hat die **XY**-Symbolleiste zusätzliche Schaltflächen, um dies
zu beheben. Diese ändern nur, wie das Bild *angezeigt* wird — sie verändern weder Ihre Daten noch
Ihre Labels.

<figure markdown="span">
  ![Die XY-Symbolleiste mit Kreis, Drehen, Y spiegeln und X spiegeln](../assets/08b-toolbar-xy.png){ .glb }
  <figcaption>Die XY-Symbolleiste fügt das Werkzeug <strong>Kreis</strong> sowie die Bedienelemente <strong>Drehen</strong>, <strong>Y spiegeln</strong> und <strong>X spiegeln</strong> hinzu.</figcaption>
</figure>

| Bedienelement | Was es tut |
| --- | --- |
| **Drehen** | Dreht das Bild um **0°, 90°, 180°** oder **270°**. |
| **Y spiegeln** | Spiegelt das Bild von oben nach unten. |
| **X spiegeln** | Spiegelt das Bild von links nach rechts. |

!!! note
    Diese Ausrichtungssteuerungen befinden sich nur in der **XY**-Symbolleiste. Wechseln Sie zuerst zu XY, wenn
    Sie sie nicht sehen können.

---

Weiter: [Farben, Punktgröße & Panels](display.md).
