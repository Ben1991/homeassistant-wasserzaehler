# Messanleitung – Wasserzähler mit PC817

**Noch keine praktische Hardwarefreigabe.** Diese Anleitung ist für einen ESP32-C3 Super Mini mit eigener 5-V-USB-C-Versorgung, einen separat versorgten 5→12-V-Step-up-Wandler, einen Heschen NPN-NO-Sensor und einen einzelnen PC817 DIP-4 gedacht. Die beiden 5-V-Versorgungen bleiben elektrisch getrennt. Sie gilt nicht unverändert für Optokopplermodule. Verwende kein zuvor überhitztes Board.

![Anschlussplan mit den Messpunkten M1 bis M11](messplan-wasserzaehler.svg)

Die violetten Markierungen zeigen die Stellen, an denen die Messspitzen angesetzt werden. Sie sind keine Bauteile oder zusätzlichen Verbindungen. M8 liegt **vor** R3 (PC817 Pin 4), M9 **nach** R3 (GPIO4). M6 bezeichnet in beiden Positionen den GND-Anschluss desselben ESP32. Der ESP32 wird über USB-C versorgt. Es gibt keine verdrahtete Verbindung vom Step-up-Eingang zum ESP32-5V-Pin oder ESP32-GND. Die Zeichnung ist ein Anschlussplan, keine maßstabsgetreue Platinenabbildung: Aufdrucke und Datenblätter der tatsächlichen Teile prüfen.

## Wann kommt welche Messung?

Arbeite die [Aufbauanleitung](../README.md#4-aufbau-und-messungen) in dieser Reihenfolge ab. Die Firmware wird vorher auf dem losen ESP32 installiert.

| Wann? | Messungen | Was ist angeschlossen? |
|---|---|---|
| Vor dem Löten | A5–A7 | Nur die einzelnen Widerstände, keine Versorgung |
| Wandler angeschlossen, noch ohne Strom | A1, A2, A14, A15 | Nur Wandler an der abgezogenen eigenen 5-V-Versorgungsleitung |
| Wandler einschalten | B1, B2 | Nur Wandler an strombegrenzter 5-V-Versorgung; USB-C am ESP32 abgezogen |
| Alles außer GPIO4 verdrahtet, wieder ohne Strom | A1–A4, A8–A16 (A5–A7 nur falls noch nicht geprüft) | Gesamter Aufbau, freies R3-Ende isoliert, beide Versorgungen und USB abgezogen |
| Aufbau unter Spannung, GPIO4 noch frei | C1–C6 | ESP32 über USB-C-Netzteil und Wandler über separate 5-V-Quelle, kein PC-USB |
| Nach bestandener Stufe C: stromlos R3 an GPIO4 anschließen | D1–D3 nach erneutem Einschalten | Beide getrennten Versorgungen aktiv, kein PC-USB |

Achte bei jedem Wechsel der Verdrahtung darauf, dass wirklich alle Stromquellen getrennt sind. Bei unklaren oder falsch gemessenen Werten nicht zur nächsten Stufe wechseln.

## 1. Multimeter vorbereiten

- Schwarzes Kabel in **COM**, rotes in **V/Ω** (oft VΩHz). Niemals die A- oder mA-Buchse benutzen; eine Strommessung parallel zur Versorgung kann einen Kurzschluss erzeugen.
- Für Spannung: **V⎓ / DC V** (durchgezogene Linie über gestrichelter Linie), nicht V~. Automatische Bereichswahl oder bei manueller Wahl 20 V; bei unbekannter Spannung zunächst höher. Für alle Spannungsmessungen gilt dieselbe Einstellung. Ein negatives Vorzeichen bedeutet bei den erwarteten positiven Versorgungsspannungen: Messspitzen oder Verdrahtung prüfen, vorher ausschalten.
- Für Widerstände: **Ω**, automatische Bereichswahl oder 20 kΩ. Nur stromlos und am einzelnen, elektrisch getrennten Widerstand messen.
- Für Durchgang: Symbol Lautsprecher/Schallwellen. Halte die Spitzen kurz zusammen: Das Gerät sollte piepen bzw. nahezu 0 Ω anzeigen; voneinander getrennt sollte es OL anzeigen. Nur stromlos messen.
- Stelle die Schaltung auf eine trockene, nichtleitende Unterlage. Verwende isolierte Messspitzen, möglichst geeignete isolierte Messklemmen. Keine benachbarten Pins mit einer Spitze überbrücken. Vor jedem Umstecken, Löten oder Wechsel zwischen Spannung und Widerstand alle Versorgungen entfernen. Bei fehlender Erfahrung Hilfe holen.

## 2. Stufe A – stromlos prüfen

USB-C-Netzteil des ESP32 und die 5-V-Quelle des Wandlers abziehen, Entladung abwarten. Die folgenden Tabellen gelten jeweils für die bereits aufgebauten Teilstücke (siehe Ablauf oben). Nicht angeschlossene Teile bleiben getrennt. Prüfe vor Widerstand/Durchgang die Spannungsfreiheit der tatsächlich angeschlossenen Stromkreise. Bei Restspannung weiter warten; Kondensatoren nicht kurzschließen.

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
| A8 | Durchgang | 5-V-Quellen-Plus am Wandlerkabel | M1 Wandler IN+ | Durchgang der Wandler-Zuleitung |
| A9 | Durchgang | 5-V-Quellen-Minus am Wandlerkabel | M2 Wandler IN− | Durchgang der Wandler-Zuleitung |

A8 und A9 prüfen nur die Leitung von der separaten 5-V-Quelle zum Wandler. Zwischen dieser Quelle und ESP32-5V/GND darf kein Durchgang bestehen.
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

Die separate strombegrenzte 5-V-Quelle des Wandlers und das 5-V-USB-C-Netzteil des ESP32 einschalten. Kein USB-Datenkabel am PC anschließen. Beide Versorgungsspannungen und die Signalspannung unter Last prüfen. Mit einem Stahlstück vor der blauen Sensorfläche testen; die Messspitzen bleiben dabei unverändert.

| Messung | Multimeter | Schwarz | Rot | Sollwert |
|---|---|---|---|---|
| C1 | V⎓, 20 V | M6 ESP-GND | M5 ESP-5V | +4,75 bis +5,25 V über USB-C |
| C2 | V⎓, 20 V | M11 Sensor Blau | M10 Sensor Braun | +11,5 bis +12,5 V |
| C3 | V⎓, 20 V | M6 ESP-GND | M7 ESP-3V3 | +3,15 bis +3,45 V; tatsächlichen Wert notieren |
| C4 | V⎓, 20 V | M6 ESP-GND | M8 PC817 Pin 4 | Ohne Metall: mindestens 2,8 V, höchstens gemessene 3V3-Spannung (Messgerätetoleranz beachten) |
| C5 | V⎓, 20 V | M6 ESP-GND | M8 PC817 Pin 4 | Mit Metall: 0 bis 0,5 V |
| C6 | V⎓, 20 V | M6 ESP-GND | M8 PC817 Pin 4 | Metall weg: wie C4; C5/C6 fünfmal wiederholen |

**STOPP:** Bei falschen Pegeln, Hitze, Geruch, Rauch oder Neustarts sofort ausschalten. Auch eine leuchtende Sensor-LED ist kein Beweis für einen korrekten Pegel. 12 V an M8 oder M9 sind ein Verdrahtungsfehler. Ein möglicherweise durch Überspannung beschädigtes oder stark erhitztes ESP32-Board ersetzen und nicht am PC anschließen. R1 = 2,2 kΩ ist nur nach bestandener vollständiger Prüfung eine Alternative zu 1,5 kΩ.

## 5. Stufe D – GPIO4 verbinden und prüfen

Erst A–C vollständig bestehen. Die Firmware sollte bereits nach [Schritt 3 der README](../README.md#3-firmware-installieren-noch-ohne-sensor) installiert sein. Falls nicht, zuerst beide Netzteile abziehen und den ESP32 vollständig vom übrigen Aufbau trennen. Per USB-Datenkabel am PC flashen, dann das Kabel wieder abziehen. Danach den ESP32 stromlos wieder wie im Plan anschließen und die Prüfungen A und C wiederholen. Schalte beide Versorgungen aus und ziehe sie ab. Verbinde das freie Ende von R3 mit GPIO4 (M9). Schalte danach das USB-C-Netzteil des ESP32 und die separate 5-V-Quelle des Wandlers wieder ein.

| Messung | Multimeter | Schwarz | Rot | Sollwert |
|---|---|---|---|---|
| D1 | V⎓, 20 V | M6 ESP-GND | M9 GPIO4 | Ohne Metall: ≥ 2,8 V und nicht über 3V3 |
| D2 | V⎓, 20 V | M6 ESP-GND | M9 GPIO4 | Mit Metall: 0 bis 0,6 V |
| D3 | V⎓, 20 V | M6 ESP-GND | M9 GPIO4 | Metall weg: wie D1; D2/D3 fünfmal wiederholen |

Bei Abweichung beide Versorgungen ausschalten. Erst nach bestandener D1–D3 den Impulszähler in [Home Assistant](../README.md#5-home-assistant-verbinden-und-impulse-testen) prüfen: fünf getrennte Annäherungen ergeben fünf zusätzliche Impulse, Stillstand darf keinen weiteren Impuls ergeben. Das Wandler-Netzteil bleibt ausschließlich am Wandler. Es darf keine Verbindung von dort zu ESP32-5V oder ESP32-GND geben.

## 6. Was tun, wenn eine Messung nicht passt?

| Beobachtung | Mögliche Ursache / nächster Schritt |
|---|---|
| B2 zeigt ungefähr 5 V statt 12 V | Falscher Wandler, falsche Anschlüsse oder nicht eingestellt. Strom trennen und Herstelleranleitung prüfen. |
| C3 zeigt keine 3,3 V oder der ESP wird heiß | Falsche Versorgung, Lötbrücke oder defektes Board. Sofort ausschalten, beschädigtes Board nicht am PC anschließen. |
| M8 zeigt dauerhaft 0 V | Metall entfernen; PC817-Pinbelegung, Kurzschluss oder Sensor-Leckstrom prüfen lassen. |
| M8 zeigt dauerhaft ca. 3,3 V | Sensorversorgung, Zielabstand, R1 und PC817-Eingang prüfen lassen. |
| M8 oder M9 zeigt eine Spannung über 3V3 | Sofort ausschalten, Verdrahtung fachkundig prüfen lassen. Bei möglicher GPIO-Überspannung Board ersetzen. |
| M8 schaltet richtig, aber M9 nicht | R3-Wert, Verbindung und GPIO-Konfiguration prüfen lassen. |
| Sensor-LED leuchtet, aber in HA werden keine Impulse gezählt | Erst C/D prüfen; danach Impulsbreite, Ausrichtung, Firmware und Diagnoseentität kontrollieren. |

Nicht durch höhere Versorgungsspannungen, direkte GPIO-Verbindungen oder blind geänderte Firmwarefilter versuchen, einen Fehler zu beheben.

**Grenze des Multimeters:** Es zeigt vor allem statische Pegel. Kurze Spannungsspitzen und Impulsformen lassen sich damit nicht zuverlässig beurteilen. Für die endgültige Hardwarefreigabe sind zusätzlich eine geeignete Oszilloskopmessung, Neustart-, Temperatur-, Dauer- und Volumenprüfungen erforderlich. Siehe [Hardwareprüfung](hardware-pruefung.md) und [Disclaimer](../DISCLAIMER.md).
