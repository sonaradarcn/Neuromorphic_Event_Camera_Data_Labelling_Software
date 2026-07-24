# Der Zauberstab

!!! info "Maschinelle Übersetzung"
    Diese Übersetzung wurde von einem KI-Sprachmodell erstellt und kann Ungenauigkeiten enthalten.

Der **Zauberstab** (magic wand) ist eine optionale Abkürzung. Mit einem Klick wählt er ein
ganzes zusammenhängendes Objekt aus — zum Beispiel ein fahrendes Auto — anstatt dass Sie es
von Hand umranden müssen. Er ist einer von mehreren Beschleunigern, die auf den stets
verfügbaren [Rechteck-, Kreis- und Lassowerkzeugen](selection.md) aufbauen; diese manuellen
Werkzeuge funktionieren weiterhin überall, und der Zauberstab spart einfach Zeit, wenn die
Bedingungen passen.

!!! info "Wo der Zauberstab funktioniert"
    Der Zauberstab funktioniert nur in der **3D-Ansicht**. Wenn Sie sich in der XY-Ansicht
    befinden, wechseln Sie zuerst zu 3D (der Umschalter **3D | XY** rechts in der
    Symbolleiste). Sein Tastenkürzel ist ++w++.

<figure markdown="span">
  ![Die Werkzeugoptionsleiste des Zauberstabs mit Voxelgröße, Voxelzeit, Min/Voxel und Anwenden](../assets/14-wand-options.png){ .glb }
  <figcaption>Die Werkzeugoptionsleiste des Zauberstabs erscheint oben, wenn der Zauberstab aktiv ist.</figcaption>
</figure>

## Was er tut

Der Zauberstab betrachtet den angeklickten Punkt und wächst nach außen, wobei er jedes
nahegelegene Ereignis erfasst, das zum selben Objekt gehört. Da Ereignisse, die ein einzelnes
bewegtes Objekt bilden, im Raum **und** in der Zeit nahe beieinander liegen, kann der
Zauberstab der Form des Objekts folgen und an seinen Rändern stoppen — alles mit einem
einzigen Klick.

## So verwenden Sie ihn

1. Stellen Sie sicher, dass Sie sich in der **3D-Ansicht** befinden.
2. Klicken Sie in der Symbolleiste auf **Zauberstab** (oder drücken Sie ++w++). Die
   Werkzeugoptionsleiste erscheint oben in der Ansicht.
3. Bewegen Sie die Maus über ein Objekt in der Punktwolke und **klicken Sie auf einen Punkt
   darauf**. Das gesamte zusammenhängende Objekt wird ausgewählt und hervorgehoben.
4. Weisen Sie die Auswahl wie gewohnt einem Label zu — klicken Sie auf den Label-Chip, um ihn
   zu aktivieren, und drücken Sie dann ++enter++ (oder klicken Sie auf **Auswahl zuweisen**).

Das ist der gesamte Arbeitsablauf: Klicken → das Objekt ist ausgewählt.

## Zu einer Auswahl hinzufügen und davon abziehen

Sie müssen selten von vorne beginnen, wenn der Zauberstab etwas zu viel oder zu wenig erfasst.
Halten Sie beim Klicken eine Taste gedrückt:

| Beim Klicken halten | Ergebnis |
| --- | --- |
| *(nichts)* | Die Auswahl durch das neue Objekt ersetzen |
| ++shift++ | Das angeklickte Objekt zur aktuellen Auswahl **hinzufügen** |
| ++ctrl++ (oder ++cmd++ auf dem Mac) | Das angeklickte Objekt von der Auswahl **abziehen** |

!!! tip
    Verwenden Sie ++shift++-Klick, um eine Auswahl über mehrere Objekte hinweg aufzubauen,
    und beschriften Sie sie dann alle auf einmal.

## Die Werkzeugoptionsleiste

Die Optionsleiste erlaubt es Ihnen, einzustellen, wie der Zauberstab entscheidet, was als
„dasselbe Objekt" gilt. Die Standardwerte eignen sich für die meisten spärlichen Aufnahmen —
probieren Sie also zuerst einen einfachen Klick und passen Sie diese nur an, wenn das Ergebnis
nicht ganz stimmt.

| Option | Standard | Was sie tut |
| --- | --- | --- |
| **Voxelgröße** (Voxel size) | 15 px | Der größte räumliche Abstand, der noch als dasselbe Objekt behandelt wird. Kleiner = feinere Trennung; größer = überbrückt größere Lücken zwischen Teilen eines Objekts. |
| **Voxelzeit** (Voxel time) | 100 ms | Das Zeitfenster, das beim Zusammenfügen von Ereignissen verwendet wird. |
| **Min/Voxel** (Min/voxel) | 2 | Die Mindestanzahl von Ereignissen in einem kleinen Bereich, damit dieser zählt. Höher = sauberere Objekte bei dichten Aufnahmen (spärliches Rauschen wird entfernt, das sonst alles zu einem Klumpen verbinden würde); 1 = das alte Verhalten. |

### Die Schaltfläche „Anwenden"

Nachdem Sie einen der obigen Werte geändert haben, klicken Sie auf **Anwenden**, um den
Zauberstab mit den neuen Einstellungen erneut auf den zuletzt angeklickten Punkt anzuwenden.

!!! warning "Änderungen werden nicht automatisch übernommen"
    Das Ändern eines Wertes allein bewirkt nichts, bis Sie auf **Anwenden** klicken oder
    einen neuen Klick machen. Ein neuer Klick auf einen anderen Punkt verwendet ebenfalls die
    aktuellen Parameter.

## Wann der Zauberstab funktioniert und wann nicht { #when-the-wand-works-and-when-it-does-not }

Der Zauberstab ist in manchen Aufnahmen brillant und in anderen unbrauchbar. Den Unterschied
zu kennen, erspart viel Frustration.

=== "Funktioniert brillant"

    Bei **spärlichen Aufnahmen von einer statischen (feststehenden) Kamera** ist jedes
    bewegte Objekt ein sauberes, separates Ereigniscluster mit leerem Raum darum herum. Ein
    Klick auf das Objekt wählt das Ganze aus. So zeigt der Zauberstab sein Bestes.

=== "Funktioniert nicht"

    Bei **dichten Aufnahmen** oder wenn sich die **Kamera selbst bewegt**, füllen Ereignisse
    das gesamte Bild. Das Regionenwachstum des Zauberstabs verbindet dann alles miteinander,
    und Sie wählen am Ende die gesamte Szene aus. Das ist erwartetes Verhalten, kein Fehler.

!!! note "Was bei dichten Aufnahmen oder Aufnahmen mit bewegter Kamera zu tun ist"
    Wechseln Sie zum Werkzeug **Lasso** (++l++) oder **Rechteck** (++b++) und wählen Sie von
    Hand aus. Diese Werkzeuge funktionieren bei jeder Dichte. Siehe
    [Auswahlwerkzeuge](selection.md).

Wenn der Zauberstab immer wieder viel zu viel auswählt, lesen Sie den passenden Eintrag unter
[Fehlerbehebung](../reference/troubleshooting.md#the-wand-selects-far-too-much-the-whole-scene).
