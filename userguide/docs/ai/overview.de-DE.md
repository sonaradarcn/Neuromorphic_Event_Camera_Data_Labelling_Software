# Was der KI-Modus tut

!!! info "Maschinelle Übersetzung"
    Diese Übersetzung wurde von einem KI-Sprachmodell erstellt und kann Ungenauigkeiten enthalten.

Event Label Studio kann einen Teil der Beschriftungsarbeit an einen **KI-Assistenten**
abgeben. Dies ist völlig **optional**. Alles, was die KI tut, können Sie von Hand mit den
[Auswahlwerkzeugen](../labelling/selection.md), dem [Zauberstab](../labelling/wand.md) und dem
[Propagationstracking](../labelling/tracking.md) erledigen. Die KI ist einfach eine
Möglichkeit, schneller voranzukommen, wenn eine Aufnahme dafür geeignet ist.

<figure markdown="span">
  ![Der MCP-Statuschip in der unteren linken Ecke des Fensters](../assets/22-mcp-chip.png){ .glb }
  <figcaption>Der MCP-Statuschip (unten links) zeigt, was der KI-Assistent gerade tut.</figcaption>
</figure>

## Wie es funktioniert, in einfachen Worten

Der KI-Modus ist **kalibrierungsorientiert** (calibration-first). Das bedeutet, dass er aus
**Ihren eigenen Labels** lernt, bevor er irgendetwas tut, sodass seine Arbeit wie Ihre aussieht:

1. **Er lernt Ihre Regeln.** Aus den bereits von Ihnen beschrifteten Beispielen ermittelt er
   die typische **Größe** und **Dauer** jeder Klasse und behält einige **visuelle Beispiele**
   jeder Klasse zum Vergleich.
2. **Er schlägt Objekte vor.** Er durchsucht die Aufnahme und schlägt Kandidatenobjekte
   (Tracklets) vor, die zu einer Klasse gehören könnten.
3. **Er beurteilt jedes anhand Ihrer Beispiele.** Ein Kandidat wird nur akzeptiert, wenn er
   den von Ihnen beschrifteten Beispielen ähnelt. Alles, was nicht passt, bleibt unberührt.
4. **Er beschriftet dicht.** Für akzeptierte Objekte füllt er alle passenden Ereignisse aus,
   nicht nur einen groben Umriss.
5. **Der Ergänzungsmodus füllt die Lücken.** Er kann auch die Randereignisse rund um Objekte
   aufräumen, die Sie bereits von Hand beschriftet haben, sodass die Ränder vollständig sind.

## Wer es tatsächlich ausführt

Das ist der entscheidende Punkt: **Die App hat keine Schaltfläche „KI ausführen".**

Der KI-Assistent ist ein **separates Programm, das Sie selbst ausführen** — zum Beispiel
Claude Code — auf demselben Computer. Die App öffnet eine kleine lokale Verbindung (einen
**MCP-Server**) und zeigt deren Status an; Sie richten Ihren KI-Assistenten auf das geöffnete
Projekt und bitten ihn, die Beschriftung durchzuführen. Siehe [Einrichtung](setup.md) und
[Eine KI-Beschriftungssitzung durchführen](using.md).

## Sicher durch Design

!!! info "Was die KI berühren kann und was nicht"
    - Sie kann nur an dem **aktuell in der App geöffneten Projekt** arbeiten. Sie kann kein
      anderes Projekt und keine andere Datei erreichen.
    - Jede Änderung, die sie vornimmt, geht in den **normalen Rückgängig-Verlauf** ein —
      drücken Sie ++ctrl+z++, um eine KI-Änderung rückgängig zu machen, genau wie Ihre eigene.
    - Die Ansicht **aktualisiert sich live**, während sie arbeitet, sodass Sie zusehen und sie
      jederzeit stoppen können.
    - Sie können sie mit einem einzigen Schalter vollständig blockieren (**Einstellungen → MCP
      → „MCP-Betrieb zulassen"**).

## Wann es hilft — und wann nicht

Die KI funktioniert am besten bei **spärlichen Aufnahmen von einer statischen Kamera**, bei
denen die Objekte wie die von Ihnen beschrifteten Beispiele aussehen. Bei **dichten**
Aufnahmen oder Aufnahmen mit **Kamerabewegung** wird sie **ablehnen**, statt zu raten. Dies
wird ausführlich unter [Wann man es verwendet (und wann nicht)](when-to-use.md) behandelt.

## Nächste Schritte

1. [Einrichtung](setup.md) — die zusätzlichen Teile installieren und aktivieren.
2. [Eine KI-Beschriftungssitzung durchführen](using.md) — der Schritt-für-Schritt-Ablauf.
3. [Wann man es verwendet (und wann nicht)](when-to-use.md) — die richtigen Aufnahmen wählen.
