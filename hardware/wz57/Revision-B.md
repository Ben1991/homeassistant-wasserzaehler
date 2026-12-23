# Lochraster mit kürzeren Wegen · Revision B

Diese Anordnung ist eine Alternative für neue Aufbauten auf 5 × 7 cm Lochraster mit 18 × 24 einzelnen, durchkontaktierten Lötaugen im Raster 2,54 mm. Die Bauteile und die elektrische Schaltung bleiben gleich. Die [Revision A](README.md) und die dort beschriebene KiCad-Platine bleiben unverändert. Wenn du bereits nach A gelötet hast, musst du nichts umbauen.

[Großes Bild als PNG](WZ57-RevB-Loetplan.png) · [Vektorgrafik](WZ57-RevB-Loetplan.svg) · [Zeichenskript](zeichne_loetplan_b.py)

![Bestückung und gespiegelte Lötseite für Revision B](WZ57-RevB-Loetplan.png)

## Was sich verbessert

Der Sensoranschluss liegt jetzt rechts am Rand nahe beim Wandler. Die Widerstände und der PC817 sitzen näher an ihren jeweiligen Anschlüssen. Bei zwölf Verbindungen sinkt die Summe der horizontalen und vertikalen Abstände zwischen den Lötpunkten von 109 auf 57 Rasterabstände, also von rund 277 auf 145 mm. Das sind etwa 48 % weniger nach diesem Vergleichsmaß. Die tatsächlichen Drahtlängen hängen von Führung, Biegungen und Lötzugabe ab.

Die Anordnung wurde anhand der Netzverbindungen geprüft. Die konkreten Modulabmessungen, mechanische Passung und das Verhalten unter Spannung wurden noch nicht am realen Aufbau geprüft. Vergleiche deshalb vor dem Löten die Stiftabstände und den Platz für Wandler und Kabel. Der Wandler wird isoliert befestigt und mit vier kurzen Litzen an K7, M7, O7 und Q7 angeschlossen. Die Lage seiner eigenen Pins kann abweichen.

## Bauteile von oben

Halte USB-C oben. A1 ist das erste runde Lötauge oben links. Die länglichen Randkontakte bleiben frei. Die beiden ESP-Stiftreihen liegen wie bisher an B1–B8 und H1–H8. Prüfe den Abstand von 15,24 mm und die Beschriftung H1 5V, H2 GND, H3 3V3, H4 GPIO4.

| Bauteil | Lötaugen | Anschluss |
|---|---|---|
| R1 1,5 kΩ | Q8 und Q12 | Strombegrenzung der PC817-LED |
| R2 10 kΩ | H9 und H13 | Pull-up auf 3,3 V |
| R3 1 kΩ | J9 und J13 | In Reihe zu GPIO4 |
| PC817 DIP-4 | P13, P12, M12, M13 | Pin 1, 2, 3, 4 in dieser Reihenfolge |
| Wandler | K7, M7, O7, Q7 | IN+, IN−, OUT−, OUT+ |
| Sensor | R9, R11, R13 | Blau, Braun, Schwarz |

Der Punkt am PC817 liegt von oben gesehen unten rechts bei P13. Biege die Widerstandsbeine passend auf 10,16 mm Lochabstand. Prüfe, dass die Körper und Leitungen Platz haben. Der Sensoranschluss liegt am rechten Rand. Sichere das Kabel außerhalb der Lötstellen gegen Zug.

## Unterseite verdrahten

Drehe die Platine seitlich um. USB-C bleibt oben, A1 liegt nun rechts. Löte isolierte Drähte jeweils nur an ihren Enden an. Die gezeichneten Linien zeigen eine mögliche Führung. Halte die Isolierung an Kreuzungen intakt und von heißen oder scharfkantigen Lötstellen fern.

| Draht | Von | Nach |
|---|---|---|
| 01 | H1 | K7 |
| 02 | H2 | M7 |
| 03 | M7 | M12 |
| 04 | O7 | R9 |
| 05 | Q7 | Q8 |
| 06 | Q8 | R11 |
| 07 | Q12 | P13 |
| 08 | R13 | P12 |
| 09 | H3 | H9 |
| 10 | H13 | J13 |
| 11 | J13 | M13 |
| 12 | J9 | H4 |

Draht 12 bleibt bis nach der Signalprüfung weg. M7, Q8 und J13 haben mehrere Anschlüsse am selben Lötpunkt. Verteile bei Platzmangel die Enden auf freie Nachbarlöcher und verbinde diese mit kurzen isolierten Drahtbrücken. Beispielsweise kannst du bei M7 das Loch L7, bei Q8 das Loch P8 und bei J13 das Loch I13 verwenden. Die Zusatzbrücken sind nicht eingezeichnet. Prüfe, dass die Löcher tatsächlich frei sind. Stopfe keine mehreren Litzen und Bauteilbeine in ein zu kleines Loch.

## Prüfen

Trenne vor jeder Änderung alle Stromquellen. Prüfe die Verbindungen und unbeabsichtigte Lötbrücken stromlos. Es ist keine eigene Sicherung eingeplant. Kläre vor dem Einschalten die Belastbarkeit des 5V-Pins und den Kurzschlussschutz des Wandlers anhand der [Hardwareprüfung](../../docs/hardware-pruefung.md). Verwende eine geeignete strombegrenzte Prüfversorgung. Ein früher überhitztes Board nicht weiterverwenden.

Die [Messanleitung](../../docs/messanleitung.md) beschreibt die elektrische Reihenfolge. Ihre Messpunktnummern bleiben gleich. Für Revision B gelten diese Lochpositionen.

| Messpunkt | Loch | Messpunkt | Loch |
|---|---|---|---|
| M1 IN+ | K7 | M2 IN− | M7 |
| M3 OUT+ | Q7 | M4 OUT− | O7 |
| M5 5V | H1 | M6 GND | H2 |
| M7 3V3 | H3 | M8 PC817 Pin 4 | M13 |
| M9 GPIO4 | H4 | C7 freies R3-Ende | J9 |
| M10 Braun | R11 | M11 Blau | R9 |

Messpunkt M7 und Loch M7 sind verschiedene Dinge. Prüfe R1, R2 und R3 vor dem Einlöten einzeln. Für die Durchgangsprüfung liegt PC817 Pin 3 an M12 und Pin 2 an P12. Miss vor dem Anschluss von GPIO4 den Pegel an M13 und J9 gegen H2 mit und ohne Metall. Erst nach bestandener Prüfung A bis C die Versorgung trennen, Spannungsfreiheit prüfen und Draht 12 einsetzen. Danach Stufe D prüfen. Bei abweichenden Werten oder Erwärmung abschalten.
