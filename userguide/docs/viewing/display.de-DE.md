# Farben, Punktgröße & Panels

!!! info "Maschinelle Übersetzung"
    Diese Übersetzung wurde von einem KI-Sprachmodell erstellt und kann Ungenauigkeiten enthalten.

Diese Seite behandelt, wie die Punktwolke eingefärbt wird, wie Sie die Größe der Punkte ändern
und wie Sie die Seitenpanels für mehr Platz einklappen. Diese Einstellungen ändern nur, wie die
Aufnahme **aussieht** — sie verändern niemals Ihre Daten oder Ihre Labels.

## Nach Polarität einfärben

Jedes Ereignis hat eine **Polarität**: Es ist entweder ein **ON**-Ereignis (Helligkeit stieg an) oder ein
**OFF**-Ereignis (Helligkeit sank ab). Event Label Studio färbt **nicht beschriftete** Ereignisse
nach ihrer Polarität ein, damit Sie die Struktur der Szene erkennen können.

<figure markdown="span">
  ![Die nach Polarität eingefärbte Punktwolke](../assets/11-color-polarity.png){ .glb }
  <figcaption>Nach Polarität einfärben: <strong>ON</strong>-Ereignisse sind orange, <strong>OFF</strong>-Ereignisse sind blau.</figcaption>
</figure>

| Polarität | Farbe |
| --- | --- |
| **ON** (Helligkeit stieg an) | Orange |
| **OFF** (Helligkeit sank ab) | Blau |

Sobald Sie Ereignissen ein Label zuweisen, nehmen sie stattdessen die Farbe des **Labels** an,
anstelle der Polaritätsfarben.

!!! note "Es gibt keine Option zum Einfärben nach Zeit"
    In diesem Build werden nicht beschriftete Ereignisse nur nach **Polarität** eingefärbt. Es gibt keinen
    Umschalter, um sie nach Zeitstempel einzufärben.

### Die Polaritätsfarben anpassen

Zwei Einstellungen steuern das Aussehen der Polarität. Öffnen Sie **Einstellungen** in der Menüleiste und gehen Sie zum
Abschnitt **Anzeige**.

- **Farbe für nicht beschriftet** — ein Farbwähler für nicht beschriftete Ereignisse.
- **Polaritätskontrast** — ein Schieberegler, der ON-Ereignisse heller und OFF-Ereignisse dunkler macht,
  was Ihnen hilft, die beiden zu unterscheiden.

## Punktgröße

Wenn die Punkte zu klein und spärlich oder zu groß und verklumpt aussehen, passen Sie den Schieberegler **Punktgröße**
in der **Symbolleiste** an.

<figure markdown="span">
  ![Die Symbolleiste mit dem Punktgröße-Schieberegler](../assets/08-toolbar.png){ .glb }
  <figcaption>Der Schieberegler <strong>Punktgröße</strong> befindet sich rechts in der Symbolleiste.</figcaption>
</figure>

- Ziehen Sie den Schieberegler nach **links** für kleinere Punkte, nach **rechts** für größere Punkte.
- Der Bereich reicht von etwa **×0,2** bis **×3,0**.

!!! tip "Ihre Wahl wird gespeichert"
    Die von Ihnen eingestellte Punktgröße wird **über Sitzungen hinweg gespeichert**, sodass Sie sie nicht
    jedes Mal neu einstellen müssen, wenn Sie die App öffnen.

## Die Seitenpanels einklappen

Um der Hauptansicht mehr Platz zu geben, können Sie das linke oder rechte Panel einklappen.

1. Suchen Sie die kleine Schaltfläche **‹** oder **›** an der Innenkante eines Panels.
2. Klicken Sie darauf. → Das Panel klappt ein und die Hauptansicht wird größer.
3. Klicken Sie erneut auf dieselbe Schaltfläche, um das Panel zurückzuholen.

<figure markdown="span">
  ![Das linke Panel mit seiner Einklapp-Schaltfläche](../assets/09-left-panel.png){ .glb }
  <figcaption>Die Schaltflächen <strong>‹</strong> und <strong>›</strong> an den Panelkanten klappen die Panels ein.</figcaption>
</figure>

!!! note "Wo sich jede Einstellung befindet"
    - **Punktgröße** befindet sich in der **Symbolleiste**.
    - **Farbe für nicht beschriftet** und **Polaritätskontrast** befinden sich unter **Einstellungen → Anzeige**.
    - Das **linke Panel** selbst enthält nur **Datensatz**, **Statistik** und **Labels** —
      es gibt darin keine Farbsteuerungen.

---

Weiter: [Durch die Zeit bewegen](time.md).
