# Eine Aufnahme importieren

!!! info "Maschinelle Übersetzung"
    Diese Übersetzung wurde von einem KI-Sprachmodell erstellt und kann Ungenauigkeiten enthalten.

Bevor Sie etwas beschriften können, müssen Sie eine Aufnahme in Event Label Studio laden.
Dies nennt man **Importieren** (Import). Sie tun dies einmal pro Aufnahme; danach wird die Aufnahme
zu einem **Projekt**, das Sie jederzeit erneut öffnen können.

!!! note "Wo Aufnahmen gespeichert sind"
    Event Label Studio liest `.es`-Aufnahmen aus dem Ordner
    `event_camera_get_started/recordings/` innerhalb des Projekts. Wenn sich Ihre Aufnahme
    noch nicht dort befindet, siehe [Voraussetzungen & Installation](../getting-started/installation.md#step-5-add-your-recordings).

## Eine Aufnahme importieren

1. Klicken Sie in der Menüleiste auf **Datei → Importieren…** (File → Import). → Ein Dateiauswahldialog öffnet sich.

    <figure markdown="span">
      ![Das geöffnete Menü Datei mit hervorgehobenem Importieren](../assets/02-menu-file.png){ .glb }
      <figcaption>Das Menü <strong>Datei</strong>. Jeder Import beginnt hier.</figcaption>
    </figure>

2. Wählen Sie die gewünschte `.es`-Aufnahme und bestätigen Sie. → Ein Dialog **Projekt benennen**
   erscheint.
3. Geben Sie einen Namen für das Projekt ein und bestätigen Sie.

<figure markdown="span">
  ![Der Dialog Projekt benennen](../assets/05-name-project-dialog.png){ .glb }
  <figcaption>Der Dialog <strong>Projekt benennen</strong>. Der Name identifiziert dieses Projekt in der App.</figcaption>
</figure>

## Wie Namen und Projekte funktionieren

Der eingegebene Name benennt nicht nur das Projekt — er entscheidet auch, ob Sie
ein neues Projekt erstellen oder ein bestehendes öffnen.

| Was Sie eingeben | Was passiert |
| --- | --- |
| Ein **neuer** Name | Ein frisches, eigenständiges Projekt wird erstellt. |
| Dieselbe Aufnahme unter einem **anderen** Namen | Ein **getrenntes** Projekt wird erstellt, mit eigenen Labels. |
| Ein Name, der **bereits existiert** | Das bestehende Projekt wird **geöffnet statt** erneut importiert. |

!!! tip "Zwei Beschriftungsversuche, eine Aufnahme"
    Da dieselbe Aufnahme unter einem anderen Namen ein getrenntes Projekt ergibt, können Sie
    zwei unabhängige Beschriftungsversuche derselben Daten nebeneinander behalten.

Wenn Sie einen bereits vergebenen Namen eingeben, teilt die App es Ihnen deutlich mit:

> Ein Projekt mit diesem Namen existiert bereits — es wird geöffnet statt erneut importiert.

## Neue Projekte beginnen leer

Ein neu importiertes Projekt hat **keine voreingestellten Labels** — das Label-Schema ist leer. Sie
erstellen Ihre erste Klasse selbst im Abschnitt **Labels** des linken Panels. Siehe
[Labels verwalten](../labelling/labels.md).

## Was Sie während des Ladens sehen

Das Öffnen einer Aufnahme dauert einen Moment, besonders bei großen. Die App zeigt eine Reihe
kurzer Fortschrittsmeldungen, damit Sie wissen, dass sie arbeitet:

- *„Datensatz wird geöffnet"*
- *„Punkte werden geladen"*
- *„Backend-Cache-Aufgabe wird gestartet"*
- *„GPU-Puffer werden erstellt"*
- *„Cache bereit"*

Die **vergangene Zeit** wird daneben angezeigt. Wenn der Vorgang abgeschlossen ist, erscheint Ihre Aufnahme in der
3D-Ansicht.

!!! warning "Große Aufnahmen sind langsamer"
    Aufnahmen mit bis zu ungefähr **20 Millionen Ereignissen** bleiben angenehm interaktiv. Viel
    größere Aufnahmen lassen sich weiterhin öffnen, aber das Laden und Navigieren ist langsamer.

## Ein Projekt später erneut öffnen

Sie importieren eine Aufnahme kein zweites Mal. Um zu einem bereits erstellten Projekt zurückzukehren, verwenden Sie das
Untermenü **Zuletzt verwendete Projekte** (Recent Projects).

1. Klicken Sie auf **Datei → Zuletzt verwendete Projekte**. → Ein Untermenü listet jedes Projekt auf, das die App finden kann.

    <figure markdown="span">
      ![Das Untermenü Zuletzt verwendete Projekte](../assets/03-menu-recent.png){ .glb }
      <figcaption>Das Untermenü <strong>Zuletzt verwendete Projekte</strong> listet Ihre öffenbaren Projekte auf.</figcaption>
    </figure>

2. Klicken Sie auf das gewünschte Projekt. → Es öffnet sich sofort.

Wenn Sie noch keine Projekte erstellt haben, zeigt das Untermenü einfach **(leer)** an. Sie können
die Liste mit **Zuletzt verwendete Projekte löschen** aufräumen.

!!! note "Projekte im Detail verwalten"
    Um ein Projekt umzubenennen, zu exportieren, in einem Ordner anzuzeigen oder zu löschen, verwenden Sie die **Projektverwaltung**
    (**Datei → Projektverwaltung…**). Siehe
    [Die Projektverwaltung](../projects/manager.md).

---

Weiter: [3D- und XY-Ansichten](views.md).
