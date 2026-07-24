# Propagationstracking

!!! info "Maschinelle Übersetzung"
    Diese Übersetzung wurde von einem KI-Sprachmodell erstellt und kann Ungenauigkeiten enthalten.

**Propagationstracking** (propagation tracking) folgt einem Objekt durch die Aufnahme, sodass
Sie es nicht in jedem Bild neu auswählen müssen. Sie beschriften das Objekt einmal in einem
klaren Bild, und der Tracker trägt dieses Label vorwärts (oder rückwärts) durch die Zeit.

Wie der [Zauberstab](wand.md) ist dies eine **optionale Abkürzung**, die auf den manuellen
[Auswahlwerkzeugen](selection.md) aufbaut. Diese Werkzeuge funktionieren immer; die
Propagation erspart Ihnen nur Wiederholungen. Die Bedienelemente befinden sich im Panel
**Track propagieren** (Propagate Track) auf der rechten Seite.

<figure markdown="span">
  ![Das Panel Track propagieren mit Track erstellen, Richtung und Propagieren](../assets/18-propagate-panel.png){ .glb }
  <figcaption>Das Panel Track propagieren im rechten Panel.</figcaption>
</figure>

## Der grundlegende Arbeitsablauf

1. Gehen Sie zu einem **klaren Bild**, in dem Ihr Objekt leicht zu sehen und abzugrenzen ist.
2. Wählen Sie das Objekt aus (der [Zauberstab](wand.md) oder das [Lasso](selection.md) eignen
   sich beide gut).
3. Klicken Sie im Panel **Track propagieren** auf **Track erstellen**. Der Tracker merkt sich
   Ihre Auswahl als Ausgangspunkt.
4. Wählen Sie eine **Richtung** — **Vorwärts** (später in der Zeit) oder **Rückwärts** (früher
   in der Zeit).
5. Klicken Sie auf **Propagieren**. Der Tracker durchläuft die Aufnahme und beschriftet das
   Objekt Bild für Bild.

Während der Ausführung zeigt das Panel Live-Werte für den Track:

| Wert | Bedeutung |
| --- | --- |
| **Ereignisse** | Wie viele Ereignisse bisher beschriftet wurden. |
| **Schnitte** | Wie viele Zeitschnitte (Bilder) es abgedeckt hat. |
| **Spanne** | Der Zeitabschnitt, den der Track nun abdeckt. |
| **Konfidenz** | Wie sicher sich der Tracker beim aktuellen Schritt ist. |

## Er pausiert, anstatt zu raten

Der Tracker ist bewusst vorsichtig. Anstatt zu riskieren, das Falsche zu beschriften, **hält
er an und fragt Sie**, wenn er unsicher ist. Wenn er pausiert, teilt Ihnen das Panel den Grund
mit. Die möglichen Gründe sind:

- **geringe Konfidenz**
- **nahes ähnliches Ziel (Kreuzung/Verschmelzung) — pausiert**
- **keine Ereignisse (Ziel verloren)**
- **Aufnahmerand erreicht**
- **Schrittlimit erreicht**
- **Größenlimit erreicht**

!!! info "Warum das Pausieren eine gute Sache ist"
    Ein Tracker, der nie anhält, springt bereitwillig auf das falsche Objekt, wenn sich zwei
    Objekte kreuzen. Das Pausieren hält Ihre Labels korrekt und gibt Ihnen die Kontrolle.

## Zwischen Kandidaten wählen

Wenn der Tracker unsicher ist, weil es **mehrere mögliche Objekte** gibt, auf denen er
fortfahren könnte (zum Beispiel zwei sich kreuzende Objekte), zeigt er eine **Kandidatenliste**.

1. **Klicken Sie auf einen Kandidaten** in der Liste. Er wird in der Ansicht hervorgehoben,
   sodass Sie sehen können, welches Objekt es ist.
2. Wenn Sie den richtigen gefunden haben, klicken Sie auf **Diesen Kandidaten verwenden &
   fortfahren**. Der Tracker setzt auf diesem Objekt fort.

## Neu ansetzen an einem pausierten Bild

Wenn der Tracker abgedriftet ist oder das Objekt verloren hat, können Sie ihn erneut auf das
Objekt ausrichten:

1. Wählen Sie am pausierten Bild **das Objekt selbst aus** (Zauberstab oder Lasso).
2. Klicken Sie auf **Auswahl als Keyframe verwenden**. Dies setzt den Track ausgehend von
   Ihrer frischen Auswahl neu an und fährt von dort fort.

## Einen Track abschließen oder verwerfen

- Klicken Sie auf **Einfrieren**, um den Track zu beenden und die von ihm erstellten Labels zu
  **behalten**.
- Klicken Sie auf **Abbrechen**, um den Track zu beenden und seine Labels zu **verwerfen**.

## Empfohlener zweistufiger Arbeitsablauf

Für die saubersten Ergebnisse arbeiten Sie in zwei Durchgängen:

1. **Propagieren Sie in der XY-Ansicht.** Die 2D-Bildebenen-Ansicht macht es leicht, einem
   Objekt Bild für Bild zu folgen.
2. **Beheben Sie die Fehler in 3D mit dem Lasso.** Wechseln Sie in die 3D-Ansicht und
   verwenden Sie das [Lasso](selection.md), um alle Ereignisse aufzunehmen, die der Tracker
   rund um das Objekt übersehen hat.

!!! tip
    Jede Propagationsänderung geht in den normalen Rückgängig-Verlauf ein. Wenn ein Track
    schiefgeht, drücken Sie ++ctrl+z++, um ihn rückgängig zu machen.

## Verwandte Seiten

- [Der Zauberstab](wand.md) — der schnellste Weg, die anfängliche Auswahl zu treffen.
- [Auswahlwerkzeuge](selection.md) — das Lasso für den Bereinigungsdurchgang.
- [Was der KI-Modus tut](../ai/overview.md) — ein optionaler Assistent für größeren Umfang.
