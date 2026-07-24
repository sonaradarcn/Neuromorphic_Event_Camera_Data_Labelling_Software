# Wann man es verwendet (und wann nicht)

!!! info "Maschinelle Übersetzung"
    Diese Übersetzung wurde von einem KI-Sprachmodell erstellt und kann Ungenauigkeiten enthalten.

Der [KI-Modus](overview.md) ist bei der richtigen Aufnahme mächtig und bei der falschen
unbrauchbar. Diese Seite hilft Ihnen, sich zu entscheiden, bevor Sie Zeit — oder etwas vom
Budget Ihres KI-Assistenten — darauf verwenden.

## Die schnelle Entscheidungshilfe

| Ihre Aufnahme | KI-Modus? | Warum |
| --- | --- | --- |
| **Statische (feststehende) Kamera** | :material-check: Gut | Objekte stehen still vor einem gleichmäßigen Hintergrund und sind daher leicht zu trennen. |
| **Spärliche Ereignisse** | :material-check: Gut | Jedes Objekt ist ein sauberes, separates Cluster, das die Geometriestufe isolieren kann. |
| **Objekte ähneln Ihren beschrifteten Beispielen** | :material-check: Gut | Die Kalibrierung gleicht neue Objekte mit Ihren Beispielen ab, sodass ähnlich aussehende Objekte gut beschriftet werden. |
| **Bewegte Kamera** | :material-close: Schlecht | Kamerabewegung füllt das Bild mit Ereignissen; die Geometriestufe verschmilzt alles miteinander. |
| **Dichte Ereignisse** | :material-close: Schlecht | Objekte berühren und überlappen sich, sodass sie nicht auseinandergehalten werden können. |
| **Starkes Rauschen** | :material-close: Schlecht | Rauschen verbindet Objekte zu einem Klumpen. |

## Was bei einer schlecht geeigneten Aufnahme passiert

Die erste Aufgabe der KI ist eine **Geometriestufe**, die die Aufnahme in Kandidatenobjekte
trennt. Bei dichten Aufnahmen oder Aufnahmen mit Kamerabewegung **kann** diese Stufe die
Objekte **nicht** auseinanderziehen — sie verschmilzt die gesamte Szene zu einer Masse. Wenn
das geschieht, **lehnt der Assistent die Beschriftung ab**, statt zu raten. Das ist das
richtige, sichere Verhalten.

!!! note "Ablehnen ist eine Funktion, kein Versagen"
    Ein Werkzeug, das Daten selbstsicher beschriftet, die es nicht trennen kann, würde Ihr
    Projekt mit falschen Labels füllen. Dass der Assistent anhält, schützt Ihren Datensatz.

## Was Sie stattdessen tun sollten

Beschriften Sie bei einer schlecht geeigneten Aufnahme von Hand. Die **manuellen Werkzeuge
funktionieren immer, bei jeder Dichte**:

- [Rechteck, Kreis und Lasso](../labelling/selection.md) — wählen Sie jede beliebige Gruppe
  von Ereignissen direkt aus.
- [Propagationstracking](../labelling/tracking.md) — folgen Sie einem Objekt durch die Zeit.

Dies sind der Hauptweg zum Beschriften; der Zauberstab und die KI sind Abkürzungen für den
Fall, dass die Bedingungen es erlauben.

## Ein Hinweis zu den Kosten

!!! warning "Der KI-Assistent verbraucht sein eigenes Budget"
    Das Ausführen des Assistenten kostet echte **Zeit** und, je nach Assistent, **Tokens** aus
    seinem eigenen Budget. Bei einer schlecht geeigneten Aufnahme ist dieser Aufwand
    verschwendet, weil der Assistent ablehnen wird. Prüfen Sie zuerst die obige Hilfe und
    beschriften Sie schlecht geeignete Aufnahmen von Hand.

## Verwandte Seiten

- [Was der KI-Modus tut](overview.md)
- [Eine KI-Beschriftungssitzung durchführen](using.md)
- [Der Zauberstab](../labelling/wand.md#when-the-wand-works-and-when-it-does-not) — dieselbe
  Regel „spärlich vs. dicht" gilt.
