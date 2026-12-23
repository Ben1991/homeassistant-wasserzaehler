# Lochraster mit Abstand zwischen Lötaugen · Revision B

Diese Anordnung ist eine Alternative für neue Aufbauten auf 5 × 7 cm Lochraster mit 18 × 24 einzelnen, durchkontaktierten Lötaugen im Raster 2,54 mm. Die elektrische Schaltung bleibt gleich. Die [Revision A](README.md) und die dort beschriebene KiCad-Platine bleiben unverändert. Wenn du bereits nach A gelötet hast, musst du nichts umbauen.

[Großes Bild als PNG](WZ57-RevB-Loetplan.png) · [Vektorgrafik](WZ57-RevB-Loetplan.svg) · [Zeichenskript](zeichne_loetplan_b.py)

![Bestückung und gespiegelte Lötseite für Revision B](WZ57-RevB-Loetplan.png)

## Wie klein darf die Platine sein?

Für den gezeichneten Aufbau reicht eine 3 × 7 cm Platine nicht aus. Die belegten Lochmitten reichen von B bis R und von Zeile 1 bis 15. Bei 2,54 mm Raster sind das bereits 40,64 × 35,56 mm. Die schmale Seite von 30 mm ist damit zu kurz, auch wenn du die Platine um 90° drehst.

Rechnerisch ergeben sich bei zusätzlich 2,54 mm Abstand von der äußersten Lochmitte zum jeweiligen Platinenrand etwa **46 × 41 mm**. Dafür müsste das belegte Lochfeld an den Rand einer passend gerasterten Platine verschoben und neu beschriftet werden. Die Zahl ist eine geometrische Untergrenze unter dieser Annahme. Der Wandler, USB-C-Stecker, Kabel und die Zugentlastung können mehr Platz brauchen.

Für einen kleineren Aufbau kommt **5 × 5 cm** infrage, wenn mindestens 17 × 15 einzeln isolierte Rundaugen im 2,54-mm-Raster samt Rand vorhanden sind. Miss die Platine und die Module vor dem Kauf oder Löten nach. Bei unveränderter Beschriftung ab A brauchst du 18 Spalten. Die 5 × 7 cm Platine aus dem Plan bleibt die einfachere Wahl. Eine 3 × 7 cm Platine würde einen neu angeordneten und geprüften Lötplan erfordern.

## Abstand und Drahtwege

Zwischen den Lötaugen verschiedener Bauteile und den einzelnen Drahtanschlüssen liegt im Plan mindestens eine freie Rasterposition. Das gilt auch bei diagonaler Nachbarschaft. **Ausnahmen sind die Stiftleisten des ESP32 und die benachbarten Pins des PC817.** Deren Abstände sind durch die Bauteile vorgegeben. Am selben Lötpunkt können außerdem mehrere Drähte zusammenkommen.

Löte an den engen Pinreihen sparsam und prüfe mit einer Lupe auf Brücken. Zwei Drähte müssen nicht gemeinsam durch ein Loch passen. Du kannst einen dünnen Draht auf der Lötseite am vorhandenen Lötauge befestigen, wenn dort Platz ist und der Draht gegen Zug gesichert ist. Alternativ kannst du die Drähte vorab zu einer isolierten Abzweigung verbinden. Halte die blanken Stellen vollständig bedeckt.

Der Sensoranschluss liegt jetzt rechts am Rand nahe beim Wandler. Bei zwölf Verbindungen sinkt die Summe der horizontalen und vertikalen Abstände zwischen den Lötpunkten von 109 auf 65 Rasterabstände, also von rund 277 auf 165 mm. Das sind etwa 40 % weniger nach diesem Vergleichsmaß. Die tatsächlichen Drahtlängen hängen von Führung und Lötzugabe ab.

Die Anordnung wurde anhand der Netzverbindungen und Rasterabstände geprüft. Die konkreten Modulabmessungen, mechanische Passung und das Verhalten unter Spannung wurden noch nicht am realen Aufbau geprüft. Vergleiche vor dem Löten die Stiftabstände und den Platz für Wandler und Kabel. Der Wandler wird isoliert befestigt und mit vier kurzen Litzen an K7, M7, O7 und Q7 angeschlossen. Die Lage seiner eigenen Pins kann abweichen.

## Bauteile von oben

Halte USB-C oben. A1 ist das erste runde Lötauge oben links. Die länglichen Randkontakte bleiben frei. Die beiden ESP-Stiftreihen liegen wie bisher an B1–B8 und H1–H8. Prüfe den Abstand von 15,24 mm und die Beschriftung H1 5V, H2 GND, H3 3V3, H4 GPIO4.

| Bauteil | Lötaugen | Anschluss |
|---|---|---|
| R1 1,5 kΩ | N15 und R15 | Strombegrenzung der PC817-LED |
| R2 10 kΩ | H10 und H14 | Pull-up auf 3,3 V |
| R3 1 kΩ | J9 und J13 | In Reihe zu GPIO4 |
| PC817 DIP-4 | O12, O11, L11, L12 | Pin 1, 2, 3, 4 in dieser Reihenfolge |
| Wandler | K7, M7, O7, Q7 | IN+, IN−, OUT−, OUT+ |
| Sensor | R9, R11, R13 | Blau, Schwarz, Braun |

Der Punkt am PC817 liegt von oben gesehen unten rechts bei O12. Biege die Widerstandsbeine passend auf 10,16 mm Lochabstand. Prüfe, dass die Körper und Leitungen Platz haben. Sichere das Sensorkabel außerhalb der Lötstellen gegen Zug.

## Unterseite verdrahten

Drehe die Platine seitlich um. USB-C bleibt oben, A1 liegt nun rechts. Löte isolierte Drähte jeweils nur an ihren Enden an. Die gezeichneten Linien zeigen eine mögliche Führung. Halte die Isolierung an Kreuzungen intakt und von heißen oder scharfkantigen Lötstellen fern.

| Draht | Von | Nach |
|---|---|---|
| 01 | H1 | K7 |
| 02 | H2 | M7 |
| 03 | M7 | L11 |
| 04 | O7 | R9 |
| 05 | Q7 | R13 |
| 06 | R13 | R15 |
| 07 | N15 | O12 |
| 08 | R11 | O11 |
| 09 | H3 | H10 |
| 10 | H14 | J13 |
| 11 | J13 | L12 |
| 12 | J9 | H4 |

Draht 12 bleibt bis nach der Signalprüfung weg. M7, R13 und J13 haben mehrere Anschlüsse am selben Lötpunkt. Wenn ein Lötauge zu voll wird, verteile die Enden auf freie Lötaugen mit Abstand und verbinde sie mit einer kurzen isolierten Drahtbrücke. Prüfe dabei die Abstände zu allen anderen belegten Löchern. Zusätzliche Brücken sind im Bild nicht eingezeichnet. Stopfe keine mehreren Litzen und Bauteilbeine in ein zu kleines Loch.

## Prüfen

Trenne vor jeder Änderung alle Stromquellen. Prüfe die Verbindungen und unbeabsichtigte Lötbrücken stromlos. Es ist keine eigene Sicherung eingeplant. Kläre vor dem Einschalten die Belastbarkeit des 5V-Pins und den Kurzschlussschutz des Wandlers anhand der [Hardwareprüfung](../../docs/hardware-pruefung.md). Verwende eine geeignete strombegrenzte Prüfversorgung. Ein früher überhitztes Board nicht weiterverwenden.

Die [Messanleitung](../../docs/messanleitung.md) beschreibt die elektrische Reihenfolge. Ihre Messpunktnummern bleiben gleich. Für Revision B gelten diese Lochpositionen.

| Messpunkt | Loch | Messpunkt | Loch |
|---|---|---|---|
| M1 IN+ | K7 | M2 IN− | M7 |
| M3 OUT+ | Q7 | M4 OUT− | O7 |
| M5 5V | H1 | M6 GND | H2 |
| M7 3V3 | H3 | M8 PC817 Pin 4 | L12 |
| M9 GPIO4 | H4 | C7 freies R3-Ende | J9 |
| M10 Braun | R13 | M11 Blau | R9 |

Messpunkt M7 und Loch M7 sind verschiedene Dinge. Prüfe R1, R2 und R3 vor dem Einlöten einzeln. Für die Durchgangsprüfung liegt PC817 Pin 3 an L11 und Pin 2 an O11. Miss vor dem Anschluss von GPIO4 den Pegel an L12 und J9 gegen H2 mit und ohne Metall. Erst nach bestandener Prüfung A bis C die Versorgung trennen, Spannungsfreiheit prüfen und Draht 12 einsetzen. Danach Stufe D prüfen. Bei abweichenden Werten oder Erwärmung abschalten.
