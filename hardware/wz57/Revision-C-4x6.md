# Lochraster 4 × 6 cm · Revision C

Diese Alternative ist für eine Lochrasterplatine mit **14 Spalten und 20 Reihen**, einzeln isolierten, durchkontaktierten Lötaugen und 2,54-mm-Raster gezeichnet. Zähle die Löcher vor dem Aufbau nach. Platinen mit 4 × 6 cm können eine andere Lochzahl haben. Die [Revision A](README.md) und [Revision B](Revision-B.md) bleiben unverändert.

[Bestückungs- und Lötplan als SVG](WZ57-RevC-4x6.svg)

![Bestückungsseite und gespiegelte Lötseite für Revision C auf einem 14 × 20 Lochfeld](WZ57-RevC-4x6.svg)

## Ausrichtung und Bauteile

Lege die Platine hochkant vor dich. USB-C zeigt nach oben. A1 ist das runde Loch oben links. Die ESP-Stiftleisten sitzen in C2–C9 und I2–I9. Der Abstand C–I beträgt sechs Rasterabstände, also 15,24 mm. Prüfe vor dem Löten, dass dein Board genau diese Pinlage zulässt und die Beschriftung auf der rechten Reihe von oben mit 5V, GND, 3V3, 4 beginnt.

| Bauteil | Lötaugen | Zuordnung |
|---|---|---|
| ESP32-C3 Super Mini | C2–C9, I2–I9 | USB-C oben; I2 5V, I3 GND, I4 3V3, I5 GPIO4 |
| R1 1,5 kΩ | M13 und M17 | Zwischen 12 V und PC817 Pin 1 |
| R2 10 kΩ | K6 und K10 | Pull-up zwischen 3V3 und Signal |
| R3 1 kΩ | E11 und I11 | Zwischen Signal und GPIO4 |
| PC817 DIP-4 | E13, H13, E14, H14 | Pin 3, 2, 4, 1 in dieser Reihenfolge |
| Wandleranschlüsse | N1, N4, N10 | IN+, IN− und OUT− |
| Wandler OUT+ | direkt an R1 M13 | Isoliert geführte Leitung vom Wandler |
| Sensor schwarz | direkt an PC817 Pin 2, H13 | NPN-Schaltausgang |
| Sensor braun und blau | isolierte Abzweige außerhalb der Platine | Braun an Wandler OUT+; Blau an OUT− |

Am PC817 liegt Pin 1 bei H14. Den Punkt am Gehäuse vor dem Einsetzen mit der Skizze vergleichen.

## Verdrahtung

Auf der Unterseite sind die Koordinaten links-rechts gespiegelt. USB-C bleibt beim Umdrehen oben. Verbinde die Lötpunkte mit isoliertem Draht. Die Farbzüge im Bild zeigen die elektrischen Verbindungen. Wähle den tatsächlichen Verlauf so, dass kein Draht über ein Lötauge eines fremden Netzes gelötet oder eingeklemmt wird.

| Verbindung | Von | Nach |
|---|---|---|
| 1 | ESP 5V I2 | Wandler IN+ an N1 |
| 2 | ESP GND I3 | Wandler IN− an N4 |
| 3 | ESP GND I3 | PC817 Pin 3 an E13 |
| 4 | ESP 3V3 I4 | R2 K6 |
| 5 | ESP GPIO4 I5 | R3 I11 über einen freien Weg um die Pinreihe |
| 6 | PC817 Pin 1 H14 | R1 M17 |
| 7 | PC817 Pin 4 E14 | isolierte Signal-Abzweigung |
| 8 | R2 K10 | isolierte Signal-Abzweigung |
| 9 | R3 E11 | isolierte Signal-Abzweigung |
| 10 | Wandler OUT− | Sensor blau und Platinenpunkt N10 über isolierte Abzweigung |
| 11 | Wandler OUT+ | R1 M13 und Sensor braun über isolierte Abzweigung |
| 12 | Sensor schwarz | PC817 Pin 2 H13 |

Die Abzweigungen für Signal, Sensor blau und Sensor braun liegen **außerhalb der Platine**. Isoliere jede Verbindung vollständig mit passendem Schrumpfschlauch und sichere die Kabel gegen Zug. So müssen keine mehreren Drähte in ein knappes Loch gestopft werden. Der Wandler wird mechanisch und elektrisch isoliert in derselben Einhausung befestigt. Seine genaue Platinenform ist nicht verlässlich dokumentiert, daher ist eine Montage auf diesem 4 × 6 cm Layout nicht zugesichert. Lass ihn nicht an seinen Leitungen hängen.

Zwischen den Lötaugen verschiedener Bauteile und Anschlüsse hält die Anordnung mindestens ein freies Loch, auch diagonal. Ausnahmen sind die konstruktiv eng liegenden Pins des ESP32 und PC817. Die Abstände wurden für die oben genannten Lochpositionen rechnerisch geprüft. Prüfe nach dem Löten mit Lupe und Multimeter auf Lötbrücken und falsche Verbindungen.

## Prüfen vor dem Einschalten

Der Aufbau wurde am Raster und anhand der Schaltungsverbindungen geprüft. Er wurde nicht an einer realen 4 × 6 cm Platine aufgebaut oder unter Spannung getestet. Bauteilabmessungen, Durchkontaktierung und tatsächlicher Platz für USB-C und Wandler sind vor dem Einbau zu prüfen. Das GTIWUNG-Modul ist laut Produktangabe für höchstens 5 V Eingang vorgesehen. Miss die Spannung am 5V-Pin des ESP32 unter USB-Versorgung, bevor du den Wandler anschließt. Bei mehr als der für dein konkretes Modul zugelassenen Eingangsspannung darfst du ihn so nicht anschließen.

Die Platine hat keine zusätzliche Sicherung. Vor dem Verbinden mit GPIO4 bleibt die Signalleitung R3 I11–I5 offen. Prüfe zuerst Versorgung und Pegel gemäß der [Messanleitung](../../docs/messanleitung.md). 12 V dürfen nicht an einen ESP32-Pin gelangen. Bei Kurzschluss, unerwartetem Pegel oder Erwärmung sofort USB abziehen. Verwende kein zuvor überhitztes Board. Weitere Grenzen stehen in der [Hardwareprüfung](../../docs/hardware-pruefung.md).

