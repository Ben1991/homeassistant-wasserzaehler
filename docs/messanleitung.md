# Messanleitung – Wasserzähler mit PC817

**Noch keine praktische Hardwarefreigabe.** Diese Anleitung ist für einen ESP32-C3 Super Mini, einen 5→12-V-Step-up-Wandler, einen Heschen NPN-NO-Sensor und einen einzelnen PC817 DIP-4 gedacht. Sie gilt nicht unverändert für Optokopplermodule. Verwende kein zuvor überhitztes Board.

![Anschlussplan mit den Messpunkten M1 bis M11](messplan-wasserzaehler.svg)

Die violetten Markierungen zeigen die Stellen, an denen die Messspitzen angesetzt werden. Sie sind keine Bauteile oder zusätzlichen Verbindungen. M8 liegt **vor** R3 (PC817 Pin 4), M9 **nach** R3 (GPIO4). M6 bezeichnet in beiden Positionen den GND-Anschluss desselben ESP32. Die Zeichnung ist ein Anschlussplan, keine maßstabsgetreue Platinenabbildung: Aufdrucke und Datenblätter der tatsächlichen Teile prüfen.

## 1. Multimeter vorbereiten

- Schwarzes Kabel in **COM**, rotes in **V/Ω** (oft VΩHz). Niemals die A- oder mA-Buchse benutzen; eine Strommessung parallel zur Versorgung kann einen Kurzschluss erzeugen.
- Für Spannung: **V⎓ / DC V** (durchgezogene Linie über gestrichelter Linie), nicht V~. Automatische Bereichswahl oder bei manueller Wahl 20 V; bei unbekannter Spannung zunächst höher. Für alle Spannungsmessungen gilt dieselbe Einstellung.
- Für Widerstände: **Ω**, automatische Bereichswahl oder 20 kΩ. Nur stromlos und am einzelnen, elektrisch getrennten Widerstand messen.
- Für Durchgang: Symbol Lautsprecher/Schallwellen. Halte die Spitzen kurz zusammen: Das Gerät sollte piepen bzw. nahezu 0 Ω anzeigen; voneinander getrennt sollte es OL anzeigen. Nur stromlos messen.
- Stelle die Schaltung auf eine trockene, nichtleitende Unterlage. Verwende isolierte Messspitzen, möglichst geeignete isolierte Messklemmen. Keine benachbarten Pins mit einer Spitze überbrücken. Vor jedem Umstecken, Löten oder Wechsel zwischen Spannung und Widerstand alle Versorgungen entfernen. Bei fehlender Erfahrung Hilfe holen.

## 2. Stufe A – stromlos prüfen

Netzteil und USB abziehen, Entladung abwarten. Die folgende Tabelle gilt jeweils für die bereits aufgebauten Teilstücke. Nicht angeschlossene Teile bleiben getrennt. Prüfe vor Widerstand/Durchgang die Spannungsfreiheit der tatsächlich angeschlossenen Stromkreise. Bei Restspannung weiter warten; Kondensatoren nicht kurzschließen.

| Messung | Multimeter | Schwarze Spitze | Rote Spitze | Sollwert / Kontrolle |
|---|---|---|---|---|
| A1 | V⎓, 20 V | M2 Wandler IN− | M1 Wandler IN+ | Nahe 0 V |
| A2 | V⎓, 20 V | M4 Wandler OUT− | M3 Wandler OUT+ | Nahe 0 V |
| A3 | V⎓, 20 V | M6 ESP-GND | M5 ESP-5V | Nahe 0 V |
| A4 | V⎓, 20 V | M6 ESP-GND | M7 ESP-3V3 | Nahe 0 V |
| A5 | Ω, 20 kΩ | R1 linkes Bein | R1 rechtes Bein | 1,5 kΩ (alternativ 2,2 kΩ) |
| A6 | Ω, 20 kΩ | R2 oberes Bein | R2 unteres Bein | 10 kΩ |
| A7 | Ω, 20 kΩ | R3 linkes Bein | R3 rechtes Bein | 1 kΩ |

Die Bezeichnungen links/rechts/oben/unten beziehen sich auf die Grafik; Widerstände sind unpolar. Bei A5–A7 Widerstände **vor dem Einlöten** messen oder mindestens ein Bein elektrisch trennen. 220E = 220 Ω, nicht 2,2 kΩ. Die aufgedruckte Toleranz beachten (z. B. ±5 %).

### Kabel und Kurzschlüsse prüfen

| Messung | Multimeter | Schwarz | Rot | Sollwert |
|---|---|---|---|---|
| A8 | Durchgang | M1 | M5 | Durchgang der 5-V-Verteilung |
| A9 | Durchgang | M2 | M6 | Durchgang der GND-Verteilung |
| A10 | Durchgang | M3 | M10 | Durchgang der braunen Leitung |
| A11 | Durchgang | M4 | M11 | Durchgang der blauen Leitung |
| A12 | Durchgang | M6 | PC817 Pin 3 | Durchgang |
| A13 | Durchgang | PC817 Pin 2 | Sensor Schwarz an der Lötstelle | Durchgang |
| A14 | Durchgang | M2 | M1 | Kein dauerhaft nahezu 0 Ω messbarer Kurzschluss |
| A15 | Durchgang | M4 | M3 | Kein dauerhaft nahezu 0 Ω messbarer Kurzschluss |
| A16 | Durchgang | M6 | M5 | Kein dauerhaft nahezu 0 Ω messbarer Kurzschluss |

A8–A13 prüfen jeweils eine direkte Leitung; nicht durch Widerstände hindurch auf Durchgang prüfen. Kontrolliere auch alle restlichen Lötverbindungen anhand der Grafik (jeweils beide Enden derselben Leitung). A14–A16 sind nur eine erste Kurzschlusskontrolle; Kondensatoren und Halbleiter können die Anzeige beeinflussen. Bei anhaltendem Piepen, sehr kleinem Widerstand oder unklarem Ergebnis nicht einschalten, sondern den Aufbau fachkundig prüfen lassen. Eine bestandene Durchgangsprüfung allein beweist keine sichere Schaltung.

## 3. Stufe B – Wandler allein einschalten

ESP32, Sensor und Optokoppler noch nicht anschließen. Wandler über die strombegrenzte 5-V-Versorgung betreiben. Messspitzen wie angegeben ansetzen.

| Messung | Multimeter | Schwarz | Rot | Sollwert |
|---|---|---|---|---|
| B1 | V⎓, 20 V | M2 IN− | M1 IN+ | +4,75 bis +5,25 V |
| B2 | V⎓, 20 V | M4 OUT− | M3 OUT+ | +11,5 bis +12,5 V; Ziel 12,0 V |

Bei negativem oder falschem Wert ausschalten, Polung und Wandler prüfen. Bei einstellbarem Wandler nach Herstelleranleitung einstellen. Erst stromlos die restliche Schaltung anschließen. Das freie Ende von R3 bleibt von GPIO4 getrennt.

## 4. Stufe C – vollständiger Aufbau ohne GPIO4-Verbindung

Strombegrenzte Versorgung einschalten, USB bleibt getrennt. Beide Versorgungs- und Signalspannungen unter Last prüfen. Mit einem Stahlstück vor der blauen Sensorfläche testen; die Messspitzen bleiben dabei unverändert.

| Messung | Multimeter | Schwarz | Rot | Sollwert |
|---|---|---|---|---|
| C1 | V⎓, 20 V | M6 ESP-GND | M5 ESP-5V | +4,75 bis +5,25 V |
| C2 | V⎓, 20 V | M11 Sensor Blau | M10 Sensor Braun | +11,5 bis +12,5 V |
| C3 | V⎓, 20 V | M6 ESP-GND | M7 ESP-3V3 | +3,15 bis +3,45 V; tatsächlichen Wert notieren |
| C4 | V⎓, 20 V | M6 ESP-GND | M8 PC817 Pin 4 | Ohne Metall: mindestens 2,8 V, höchstens gemessene 3V3-Spannung (Messgerätetoleranz beachten) |
| C5 | V⎓, 20 V | M6 ESP-GND | M8 PC817 Pin 4 | Mit Metall: 0 bis 0,5 V |
| C6 | V⎓, 20 V | M6 ESP-GND | M8 PC817 Pin 4 | Metall weg: wie C4; C5/C6 fünfmal wiederholen |

**STOPP:** Bei falschen Pegeln, Hitze, Geruch, Rauch oder Neustarts sofort ausschalten. Auch eine leuchtende Sensor-LED ist kein Beweis für einen korrekten Pegel. 12 V an M8 oder M9 sind ein Verdrahtungsfehler. Ein möglicherweise durch Überspannung beschädigtes oder stark erhitztes ESP32-Board ersetzen und nicht am PC anschließen. R1 = 2,2 kΩ ist nur nach bestandener vollständiger Prüfung eine Alternative zu 1,5 kΩ.

## 5. Stufe D – GPIO4 verbinden und prüfen

Erst A–C vollständig bestehen. Ausschalten, den ESP32 vollständig vom Rest trennen, separat per USB flashen. USB wieder abziehen. Stromlos den ESP32 wieder anschließen und das freie Ende von R3 an GPIO4 (M9) löten. Mit der vorgesehenen 5-V-Versorgung einschalten.

| Messung | Multimeter | Schwarz | Rot | Sollwert |
|---|---|---|---|---|
| D1 | V⎓, 20 V | M6 ESP-GND | M9 GPIO4 | Ohne Metall: ≥ 2,8 V und nicht über 3V3 |
| D2 | V⎓, 20 V | M6 ESP-GND | M9 GPIO4 | Mit Metall: 0 bis 0,6 V |
| D3 | V⎓, 20 V | M6 ESP-GND | M9 GPIO4 | Metall weg: wie D1; D2/D3 fünfmal wiederholen |

Bei Abweichung ausschalten. Impulszähler im Log oder Home Assistant prüfen: fünf getrennte Annäherungen ergeben fünf Impulse, Stillstand darf keinen weiteren Impuls ergeben. USB und externe Versorgung niemals parallel anschließen.

**Grenze des Multimeters:** Es zeigt vor allem statische Pegel. Kurze Spannungsspitzen und Impulsformen lassen sich damit nicht zuverlässig beurteilen. Für die endgültige Hardwarefreigabe sind zusätzlich eine geeignete Oszilloskopmessung, Neustart-, Temperatur-, Dauer- und Volumenprüfungen erforderlich. Siehe [Hardwareprüfung](hardware-pruefung.md) und [Disclaimer](../DISCLAIMER.md).
