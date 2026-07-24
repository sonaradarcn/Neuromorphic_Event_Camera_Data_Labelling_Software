# Bereiche & Filter

!!! info "Maschinelle Übersetzung"
    Diese Übersetzung wurde von einem KI-Sprachmodell erstellt und kann Ungenauigkeiten enthalten.

Das Panel **Bereiche & Filter** (Ranges & Filters) steuert, **welcher Teil einer Aufnahme
geladen und angezeigt wird**. Nutzen Sie es, um sich auf ein Zeitfenster, eine Region des
Bildes oder eine Polarität zu konzentrieren — was auch große Aufnahmen schnell hält. Es
befindet sich im rechten Panel.

<figure markdown="span">
  ![Das Panel Bereiche & Filter mit Zeitbereich, Raumbereich, Polarität und Stichprobe](../assets/17-ranges-filters.png){ .glb }
  <figcaption>Das Panel Bereiche &amp; Filter im rechten Panel.</figcaption>
</figure>

## Was Sie filtern können

| Steuerung | Was sie begrenzt |
| --- | --- |
| **Zeitbereich** (Start / Ende) | Nur Ereignisse zwischen diesen beiden Zeitstempeln werden geladen. |
| **Raumbereich** (X / Y) | Nur Ereignisse innerhalb dieses Rechtecks im Bild werden geladen. |
| **Polarität** (Alle / ON / OFF) | Zeigt alle Ereignisse, nur aufhellende (ON) Ereignisse oder nur abdunkelnde (OFF) Ereignisse. |
| **Stichprobe** (Sample) | Eine Obergrenze dafür, wie viele Punkte geladen werden, für eine leichtere, schnellere Vorschau. |

## Ihre Änderungen anwenden

Das Ändern eines Wertes aktualisiert die Ansicht **nicht** sofort. Ihre Änderungen bleiben als
ausstehend, bis Sie sie laden.

1. Stellen Sie die gewünschten Werte im Panel ein.
2. Beachten Sie das Kennzeichen **„Ausstehende Änderungen noch nicht geladen"** — es erinnert
   Sie daran, dass die Ansicht noch das alte Fenster zeigt.
3. Klicken Sie auf **Laden** (oder drücken Sie ++ctrl+s++). Das sichtbare Fenster wird mit
   Ihren angewendeten Filtern neu geladen, und das Kennzeichen verschwindet.

!!! tip "Filter nutzen, um große Aufnahmen zu beschleunigen"
    Laden Sie bei einer Aufnahme mit zehn Millionen Ereignissen zuerst ein **kurzes
    Zeitfenster** oder einen kleineren **Stichprobe**-Wert. Sie können an diesem Fenster
    arbeiten und dann den Bereich weiterschieben. Siehe
    [Fehlerbehebung](../reference/troubleshooting.md#a-large-recording-is-very-slow-to-open).

### Zurücksetzen

Klicken Sie auf **Zurücksetzen**, um die Bereiche auf ihre Standardwerte (die vollständige
Aufnahme) zurückzusetzen. Denken Sie daran, danach auf **Laden** zu klicken, um das
Zurücksetzen anzuwenden.

## Alles innerhalb der Bereiche auswählen

Die Bereiche sind auch praktisch, um Ereignisse **auszuwählen**, nicht nur um sie anzuzeigen.

- Drücken Sie ++f++ (oder verwenden Sie **Nach Bereich auswählen** in der Symbolleiste), um
  jedes Ereignis auszuwählen, das in die aktuellen Bereiche fällt. Sie können sie dann alle
  auf einmal einem Label zuweisen.

## Einen ganzen Bereich malen

Um alles im aktuellen Bereich in einer Aktion zu beschriften, verwenden Sie **Bereich malen**:

1. Stellen Sie die Bereiche ein, die Sie abdecken möchten.
2. Öffnen Sie das Menü **Bearbeiten** und klicken Sie auf **Bereich malen** (auch in der
   Symbolleiste verfügbar).
3. Jedes Ereignis innerhalb des Bereichs wird dem aktiven Label zugewiesen.

!!! note "Nach Filter löschen"
    Drücken Sie ++e++, um die **Labels zu löschen** von Ereignissen innerhalb des aktuellen
    Filters — das Gegenteil des Malens eines Bereichs.

## Verwandte Seiten

- [Auswahlwerkzeuge](selection.md) — Rechteck, Kreis und Lasso.
- [Labels verwalten](labels.md) — Labels erstellen und Auswahlen zuweisen.
- [Durch die Zeit navigieren](../viewing/time.md) — die Wiedergabeleiste und das Zeit-Scrollen.
