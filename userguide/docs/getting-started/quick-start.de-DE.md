# Schnellstart: Ihre ersten Labels

!!! info "Maschinelle Übersetzung"
    Diese Übersetzung wurde von einem KI-Sprachmodell erstellt und kann Ungenauigkeiten enthalten.

Diese Seite führt Sie durch das Beschriften Ihres allerersten Objekts, von einem
Kaltstart bis zu einer gespeicherten Datei, in etwa **zehn Minuten**. Folgen Sie jedem
Schritt der Reihe nach — nichts wird vorausgesetzt.

Am Ende haben Sie eine Aufnahme importiert, ein Label erstellt, ein Objekt ausgewählt, ihm
das Label zugewiesen und das Ergebnis exportiert.

!!! note "Bevor Sie beginnen"
    Stellen Sie sicher, dass die App [installiert](installation.md) ist und
    [läuft](launching.md). Sie sollten Event Label Studio in Ihrem Browser unter
    **http://127.0.0.1:5173** geöffnet sehen.

## Schritt 1 — Vom leeren Bildschirm aus starten

Wenn die App ohne geladenes Projekt öffnet, sehen Sie ein größtenteils leeres Fenster mit
der Menüleiste am oberen Rand.

<figure markdown="span">
  ![Das leere Event-Label-Studio-Fenster, bevor ein Projekt geladen ist](../assets/01-landing-empty.png){ .glb }
  <figcaption>Der Startbildschirm. Alles beginnt im Menü <strong>Datei</strong>.</figcaption>
</figure>

## Schritt 2 — Eine Aufnahme importieren

1. Klicken Sie in der Menüleiste auf **Datei → Importieren…**. → Ein Dateiauswahldialog
   öffnet sich.
2. Wählen Sie eine Ihrer `.es`-Aufnahmen und bestätigen Sie. → Ein Dialog **Projekt
   benennen** erscheint.
3. Geben Sie einen kurzen Namen für dieses Projekt ein, zum Beispiel `my-first-project`,
   und bestätigen Sie dann.

<figure markdown="span">
  ![Der Dialog "Projekt benennen", der nach einem Projektnamen fragt](../assets/05-name-project-dialog.png){ .glb }
  <figcaption>Der Dialog <strong>Projekt benennen</strong>. Über den Namen finden Sie dieses Projekt später wieder.</figcaption>
</figure>

!!! tip "Namen erzeugen getrennte Projekte"
    Wenn Sie **dieselbe** Aufnahme unter einem **anderen** Namen importieren, entsteht ein
    unabhängiges Projekt. Wenn Sie einen bereits vorhandenen Namen eingeben, teilt Ihnen
    die App mit:
    *"Ein Projekt mit diesem Namen existiert bereits — es wird geöffnet statt erneut
    importiert."*

Die App lädt nun die Aufnahme. Sie sehen kurze Fortschrittsmeldungen wie
*"Datensatz wird geöffnet"*, *"Punkte werden geladen"* und *"GPU-Puffer werden erstellt"*,
mit der angezeigten verstrichenen Zeit. Dies kann bei großen Aufnahmen einen Moment
dauern.

## Schritt 3 — Ihre Aufnahme in 3D betrachten

Wenn das Laden abgeschlossen ist, erscheint Ihre Aufnahme als eine Wolke von Punkten in
der **3D-Ansicht**. Jeder Punkt ist ein einzelnes Ereignis, positioniert nach seiner
horizontalen Position (x), vertikalen Position (y) und Zeit (t).

<figure markdown="span">
  ![Eine in der 3D-Ansicht geladene Aufnahme](../assets/06-project-3d.png){ .glb }
  <figcaption>Eine als 3D-Punktwolke dargestellte Aufnahme. Die Zeit verläuft entlang einer Achse, sodass bewegte Objekte als Streifen erscheinen.</figcaption>
</figure>

Um sich in der Wolke zu bewegen:

- **Drehen (umkreisen):** halten Sie die linke Maustaste gedrückt und ziehen Sie.
- **Zoomen:** drehen Sie am Mausrad.
- **Verschieben (Pan):** ziehen Sie mit der mittleren Maustaste.

Drehen Sie die Wolke, bis Sie ein bewegtes Objekt erkennen können — es sieht meist wie ein
diagonaler Streifen von Punkten aus.

## Schritt 4 — Ein Label erstellen

Neue Projekte beginnen **ohne Labels**, daher erstellen Sie das erste selbst.

1. Sehen Sie sich das **linke Panel** an. Suchen Sie den Abschnitt **Labels** weiter
   unten.
2. Klicken Sie in das Feld **Neues Label…**, geben Sie einen Klassennamen wie `Vehicle`
   ein und drücken Sie dann ++enter++. → Ein farbiger Chip mit dem Namen "Vehicle"
   erscheint in der Liste.

<figure markdown="span">
  ![Das linke Panel mit einem neuen Vehicle-Label](../assets/15-labels-panel.png){ .glb }
  <figcaption>Das linke Panel nach dem Erstellen eines "Vehicle"-Labels. Seine Farbe wird automatisch zugewiesen.</figcaption>
</figure>

Das gerade erstellte Label ist nun das **aktive** Label — dasjenige, das angewendet wird,
wenn Sie einer Auswahl ein Label zuweisen.

## Schritt 5 — Das Objekt auswählen

1. Klicken Sie in der **Symbolleiste** auf das Werkzeug **Rechteck** (Box) (oder drücken
   Sie ++b++).
2. Ziehen Sie ein Rechteck um das Objekt, das Sie in Schritt 3 gefunden haben. → Die
   Punkte darin wechseln zur Auswahlhervorhebung.

<figure markdown="span">
  ![Eine über einen Teil der 3D-Wolke gezeichnete Rechteckauswahl](../assets/12-box-selection.png){ .glb }
  <figcaption>Eine Rechteckauswahl. Nur die Punkte innerhalb des Rechtecks sind ausgewählt.</figcaption>
</figure>

!!! tip "Einige Punkte übersehen?"
    Halten Sie ++shift++ gedrückt und ziehen Sie erneut, um weitere Punkte zur Auswahl
    **hinzuzufügen**. Halten Sie ++ctrl++ gedrückt und ziehen Sie, um Punkte zu
    **entfernen**. Ein einfaches Ziehen ersetzt die Auswahl.

## Schritt 6 — Das Label zuweisen

Geben Sie Ihrem ausgewählten Objekt das Label "Vehicle":

- Drücken Sie ++enter++, **oder**
- Klicken Sie im Abschnitt **Labels** auf die Schaltfläche **Auswahl zuweisen**.

→ Die ausgewählten Punkte nehmen die Farbe des Labels an. Sie haben soeben Ihr erstes
Objekt beschriftet.

## Schritt 7 — Das Label-Histogramm prüfen

Öffnen Sie das **rechte Panel** und sehen Sie sich das **Label-Histogramm** an. Es zeigt,
wie viele Ereignisse nun jedes Label tragen.

<figure markdown="span">
  ![Das Label-Histogramm zeigt die Anzahl für das Vehicle-Label](../assets/15b-label-histogram.png){ .glb }
  <figcaption>Das Label-Histogramm. Jeder Balken zählt die diesem Label zugewiesenen Ereignisse.</figcaption>
</figure>

Der Abschnitt **Statistik** im linken Panel aktualisiert sich ebenfalls und zeigt die
**Gesamt**zahl der Ereignisse und wie viele noch **Nicht beschriftet** sind.

## Schritt 8 — Einen Fehler gemacht? Rückgängig

Wenn Sie die falschen Punkte beschriftet haben, drücken Sie ++ctrl+z++ für **Rückgängig**.
Drücken Sie es erneut, um einen Schritt weiter zurückzugehen. Zum Wiederholen drücken Sie
++ctrl+y++. Jede Beschriftungsaktion kann rückgängig gemacht werden, also können Sie ruhig
experimentieren.

## Schritt 9 — Ihre Labels exportieren

Wenn Sie zufrieden sind, exportieren Sie Ihre Labels in eine Datei. (Ihre Beschriftung
wird während der Arbeit automatisch im Projekt gespeichert; das Exportieren erzeugt eine
Datei zur Verwendung an anderer Stelle.)

1. Klicken Sie auf **Datei → Labels exportieren…**. → Der Exportdialog öffnet sich.
2. Kreuzen Sie die gewünschten Formate an: **.npz (Labels)**, **.ply (Punktwolke)** oder
   **.csv (Tabelle)**.
3. Bestätigen Sie den Export.

!!! note "Zum Tastenkürzel"
    Das Menü zeigt ++ctrl+e++ neben **Labels exportieren…**, aber dieses Tastenkürzel ist
    in diesem Build nicht aktiv. Verwenden Sie immer **Datei → Labels exportieren…** aus
    dem Menü.

Das ist der vollständige Ablauf: **importieren → beschriften → exportieren**.
Herzlichen Glückwunsch!

## Wie es weitergeht

<div class="grid cards" markdown>

-   :material-view-dashboard-outline: __Den Bildschirm kennenlernen__

    Eine geführte Tour durch jeden Teil des Fensters. Siehe
    [Die Oberfläche auf einen Blick](interface.md).

-   :material-cursor-default-click: __Weitere Möglichkeiten zum Auswählen__

    Rechteck-, Kreis- und Lasso-Werkzeuge sowie Hinzufügen-/Abziehen-Modifikatoren. Siehe
    [Auswahlwerkzeuge](../labelling/selection.md).

-   :material-tag-multiple: __Mit mehreren Labels arbeiten__

    Klassen erstellen, zwischen ihnen wechseln und sie verwalten. Siehe
    [Labels verwalten](../labelling/labels.md).

-   :material-auto-fix: __Ein ganzes Objekt mit einem Klick beschriften__

    Der Zauberstab erweitert eine Auswahl von einem einzelnen Punkt aus. Siehe
    [Der Zauberstab](../labelling/wand.md).

</div>
