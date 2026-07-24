# Labels & Daten exportieren

!!! info "Maschinelle Übersetzung"
    Diese Übersetzung wurde von einem KI-Sprachmodell erstellt und kann Ungenauigkeiten enthalten.

Wenn Sie eine Aufnahme beschriftet haben, verwandelt der **Export** Ihre Arbeit in Dateien,
die Sie anderweitig verwenden können — zum Beispiel um ein Machine-Learning-Modell zu
trainieren oder die Punktwolke in einem anderen Programm zu öffnen.

<figure markdown="span">
  ![Der Dialog Labels exportieren mit Dateityp-Kontrollkästchen und Unterabtastungsoptionen](../assets/23-export-dialog.png){ .glb }
  <figcaption>Der Dialog Labels exportieren.</figcaption>
</figure>

## Den Exportdialog öffnen

Klicken Sie in der Menüleiste auf **Datei → Labels exportieren…**. Der Dialog Labels
exportieren erscheint.

!!! note "Verwenden Sie das Menü"
    Das Tastenkürzel ++ctrl+e++ ist in diesem Build nicht belegt. Öffnen Sie den Exportdialog
    stattdessen über **Datei → Labels exportieren…**.

## Auswählen, was gespeichert wird

Aktivieren Sie einen oder mehrere Dateitypen. Sie können mehrere auf einmal exportieren:

| Kontrollkästchen | Datei | Am besten für |
| --- | --- | --- |
| **.npz (Labels)** | Ein NumPy-Archiv der Ereignisse und ihrer Labels. | Das Trainieren eines Modells in Python. |
| **.ply (Punktwolke)** | Eine Standard-Punktwolkendatei. | Das Anzeigen in anderer 3D-Software. |
| **.csv (Tabelle)** | Eine einfache Tabelle, eine Zeile pro Ereignis. | Tabellenkalkulationen und schnelle Inspektion. |

## Vollständige Daten oder eine kleinere Vorschau

Der Umschalter **„Punktwolke / Tabelle unterabtasten"** entscheidet, wie viele Daten in die
Datei kommen:

- **Aus** — jedes Ereignis wird exportiert. Dies ist **verlustfrei** (nichts wird verworfen),
  aber die Dateien können groß sein.
- **Ein** — eine kleinere, zeitlich geschichtete **Vorschau** wird exportiert. Verwenden Sie
  das Feld **Stichprobengröße**, um festzulegen, wie viele Punkte. Dies ist praktisch für
  einen schnellen Blick oder eine leichtgewichtige Stichprobe.

!!! info "Wie Dateien benannt werden"
    Ein unterabgetasteter Export wird mit **`_preview`** im Dateinamen gekennzeichnet, sodass
    Sie eine Vorschau auf einen Blick von einem vollständigen Export unterscheiden können.

## Nur die beschrifteten Ereignisse

Aktivieren Sie **„Nur beschriftete Ereignisse"**, um jedes nicht beschriftete Ereignis
wegzulassen. Dies ist ideal, um einen **Trainingssatz** zu erstellen, bei dem das
Hintergrundrauschen nicht erwünscht ist.

## Bevor Sie speichern

Der Dialog zeigt eine **Zusammenfassung** des Exportsatzes — wie viele Ereignisse geschrieben
werden und welche Benennung verwendet wird (ein `_preview`-Name für eine Unterabtastung oder
andernfalls der vollständige Name). Prüfen Sie sie und bestätigen Sie dann, um die Dateien zu
speichern.

!!! warning "Noch nichts beschriftet?"
    Wenn das Projekt keine Labels hat, **warnt Sie** der Dialog vor dem Export. Gehen Sie
    zurück und beschriften Sie zuerst einige Ereignisse, sonst enthält der Export keine
    nützlichen Labels.

## Verwandte Seiten

- [Die Projektverwaltung](manager.md) — Sie können auch von dort aus **exportieren**.
- [Video, Bildschirmfoto & Drucken](media.md) — andere Wege, Ausgaben aus der App zu erhalten.
