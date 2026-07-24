# Video, Bildschirmfoto & Drucken

!!! info "Maschinelle Übersetzung"
    Diese Übersetzung wurde von einem KI-Sprachmodell erstellt und kann Ungenauigkeiten enthalten.

Neben dem [Exportieren der Daten](export.md) kann Event Label Studio **Bilder und Video** von
dem erzeugen, was Sie auf dem Bildschirm sehen — nützlich für Berichte, Folien und das Teilen
von Ergebnissen. Alle drei befinden sich im Menü **Datei**.

## Ein Video rendern

**Video rendern…** verwandelt die Wiedergabe der Aufnahme in eine **Videodatei**, die Sie
behalten und teilen können.

1. Klicken Sie in der Menüleiste auf **Datei → Video rendern…**. Der Dialog Video rendern
   öffnet sich.
2. Wählen Sie Ihre Optionen und bestätigen Sie. Die App rendert die Wiedergabe in eine
   Videodatei.

<figure markdown="span">
  ![Der Dialog Video rendern](../assets/24-render-video-dialog.png){ .glb }
  <figcaption>Der Dialog Video rendern.</figcaption>
</figure>

## Ein Bildschirmfoto aufnehmen

**Bildschirmfoto** erfasst die **aktuelle Ansicht** in hoher Qualität — besser als eine normale
Bildschirmaufnahme, weil es die Ansicht neu rendert, anstatt die Bildschirmpixel zu kopieren.

1. Klicken Sie in der Menüleiste auf **Datei → Bildschirmfoto**.
2. Die Ansicht wird in hoher Qualität neu gerendert und das Bild in Ihre **Zwischenablage**
   kopiert.
3. Wechseln Sie zu einem anderen Programm (einem Dokument, einem Chat, einem Bildbearbeiter)
   und **fügen Sie es ein** (++ctrl+v++).

!!! info "Es geht in die Zwischenablage, nicht in eine Datei"
    Ein Bildschirmfoto speichert **keine** Datei. Das Bild wartet in Ihrer Zwischenablage, bis
    Sie es irgendwo einfügen. Wenn Sie eine Datei benötigen, fügen Sie es in einen
    Bildbearbeiter ein und speichern Sie von dort.

## Als PDF drucken

**Drucken…** erzeugt ein sauberes, hochwertiges PDF der aktuellen 3D- oder XY-Ansicht.

1. Klicken Sie in der Menüleiste auf **Datei → Drucken…**. Der Druckdialog öffnet sich.
2. Wählen Sie die Seiten**ausrichtung** — **Querformat** oder **Hochformat**.
3. Bestätigen Sie, um das PDF zu erzeugen.

<figure markdown="span">
  ![Der Druckdialog mit Ausrichtungsoptionen](../assets/25-print-dialog.png){ .glb }
  <figcaption>Der Druckdialog. Der Hintergrund ist in der Ausgabe transparent.</figcaption>
</figure>

!!! note "Über die gedruckte Ausgabe"
    Der Dialog erklärt: *„Aktuelle 3D-/XY-Ansicht drucken. Seitenausrichtung wählen; der
    Hintergrund wird transparent."* Im PDF sind die **Achsen und Beschriftungen scharfes
    Vektor-SVG** (sie bleiben bei jeder Vergrößerung scharf), während die Punkte als
    hochauflösendes Bild gespeichert werden.

## Verwandte Seiten

- [Labels & Daten exportieren](export.md) — Labels und Punktwolke als Datendateien speichern.
- [3D- und XY-Ansichten](../viewing/views.md) — die Ansicht einrichten, bevor Sie sie erfassen.
