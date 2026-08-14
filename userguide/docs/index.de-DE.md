# Event Label Studio — Benutzerhandbuch

!!! info "Maschinelle Übersetzung"
    Diese Übersetzung wurde von einem KI-Sprachmodell erstellt und kann Ungenauigkeiten enthalten.

Willkommen! **Event Label Studio** (ELS) ist ein Werkzeug zum **Beschriften von
Ereigniskamera-Aufnahmen**. Damit können Sie jedem Ereignis in einer Aufnahme ein Label
geben — zum Beispiel "Auto", "Fußgänger" oder "Rauschen" —, indem die Aufnahme als
interaktive dreidimensionale Punktwolke dargestellt wird, die Sie drehen, auswählen und
bemalen können.

Dieses Handbuch richtet sich an Personen, die die Software **noch nie zuvor verwendet
haben**. Jede Aufgabe ist in kleine nummerierte Schritte unterteilt, und die meisten
Bildschirme sind in einem Bild dargestellt. Sie benötigen keinerlei
Programmierkenntnisse, um dem Handbuch zu folgen.

<figure markdown="span">
  ![Event Label Studio zeigt eine Aufnahme in der 3D-Ansicht](assets/06-project-3d.png){ .glb }
  <figcaption>Event Label Studio mit einer in der 3D-Ansicht geladenen Aufnahme.</figcaption>
</figure>

## Wie es funktioniert, in drei Animationen

<figure class="anim-figure" markdown="span">
  <iframe class="anim" src="../assets/anim/m9-sensor.html" title="Animation: was eine neuromorphe Kamera ist" loading="lazy"></iframe>
  <figcaption>Eine gewöhnliche Kamera liest den ganzen Sensor im Takt einer Uhr aus. Eine neuromorphe Kamera tut das nicht: Jedes Pixel beobachtet seine eigene Helligkeit und meldet sich, für sich allein und mikrosekundengenau, nur dann, wenn diese Helligkeit sich ändert.</figcaption>
</figure>

<figure class="anim-figure" markdown="span">
  <iframe class="anim" src="../assets/anim/m1-concept.html" title="Animation: warum die Zeitachse zählt" loading="lazy"></iframe>
  <figcaption>Presst man eine Aufnahme zu einem Bild zusammen, verschmelzen die beiden Objekte; gibt man den Ereignissen ihre eigene Zeitachse, liegen sie in getrennten Schichten.</figcaption>
</figure>

<figure class="anim-figure" markdown="span">
  <iframe class="anim" src="../assets/anim/m8-workflow.html" title="Animation: eine Beschriftungssitzung von Anfang bis Ende" loading="lazy"></iframe>
  <figcaption>Eine Sitzung von Anfang bis Ende: Aufnahme laden, Klassen festlegen, filtern, Beschriftungsweg wählen, prüfen, exportieren.</figcaption>
</figure>

Alle drei Animationen laufen von selbst und wiederholen sich. Ein Klick pausiert oder setzt fort.

## Was können Sie damit tun?

<div class="grid cards" markdown>

-   :material-cursor-default-click: __Ereignisse von Hand auswählen und beschriften__

    Zeichnen Sie Rechtecke, Kreise oder Lasso-Formen um Gruppen von Ereignissen und
    weisen Sie ihnen ein Label zu. Siehe [Auswahlwerkzeuge](labelling/selection.md).

-   :material-auto-fix: __Ein ganzes Objekt mit einem Klick beschriften__

    Der **Zauberstab** (Wand) erweitert eine Auswahl von einem einzelnen Klick aus, um
    ein ganzes bewegtes Objekt abzudecken. Siehe [Der Zauberstab](labelling/wand.md).

-   :material-motion-play: __Ein Objekt durch die Zeit verfolgen__

    Die **Propagationsverfolgung** (Propagation tracking) folgt einem Objekt durch die
    gesamte Aufnahme, sodass Sie es nicht in jedem Bild neu auswählen müssen. Siehe
    [Propagationsverfolgung](labelling/tracking.md).

-   :material-robot-happy: __Einen KI-Assistenten helfen lassen__

    Der optionale **KI-Modus** lernt aus den Labels, die Sie bereits erstellt haben, und
    beschriftet den Rest für Sie. Siehe [Was der KI-Modus tut](ai/overview.md).

-   :material-export: __Für maschinelles Lernen exportieren__

    Speichern Sie Ihre Labels als `.npz`, `.ply` oder `.csv`, bereit zum Trainieren
    eines Modells. Siehe [Labels & Daten exportieren](projects/export.md).

</div>

## Neu hier? Beginnen Sie hiermit

1. [Voraussetzungen & Installation](getting-started/installation.md) — was Sie benötigen
   und wie Sie es einrichten.
2. [Die App starten](getting-started/launching.md) — wie Sie die Software starten.
3. [Schnellstart: Ihre ersten Labels](getting-started/quick-start.md) — beschriften Sie
   Ihr erstes Objekt in etwa zehn Minuten.
4. [Die Oberfläche auf einen Blick](getting-started/interface.md) — eine Führung durch
   jeden Teil des Bildschirms.

!!! tip "So lesen Sie dieses Handbuch"
    Die Seiten sind oben auf der Seite gruppiert (**Erste Schritte**, **Daten
    anzeigen**, **Beschriften** usw.). Arbeiten Sie sich innerhalb jeder Gruppe beim
    ersten Mal der Reihe nach durch die Seiten. Später können Sie über das Suchfeld oben
    direkt zur gewünschten Funktion springen.

!!! note "Ein Hinweis zur Schreibweise"
    Alles, worauf Sie klicken, ist in **Fettschrift** geschrieben, zum Beispiel **Datei →
    Importieren…**. Tasten, die Sie drücken, werden so dargestellt: ++ctrl+z++. Genauer
    Bildschirmtext steht in "Anführungszeichen".
