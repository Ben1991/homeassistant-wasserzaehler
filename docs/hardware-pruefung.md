# Hardwareprüfung – PC817-Schaltung

**Status: Datenblatt- und Schaltungsreview, kein bestandener Hardwaretest.** Die frühere Testverdrahtung führte möglicherweise 12 V auf GPIO4; ein stark erhitztes Board nicht weiterverwenden. Die Ursache ist ohne Messung nicht abschließend belegt. Die neue Schaltung muss mit den konkreten Teilen geprüft werden.

## Datenblattabgleich

- [Heschen LJ18A3-8-Z/BX](https://heschen.com/de/products/lj18a3-8-z-bx): NPN NO, 10–30 V DC, 200 mA maximaler Ausgangsstrom, Nennschaltabstand 8 mm ± 10 % (Hersteller-Einstellbereich 0–7 mm). Glas, Abstand, Zielgröße und Metallart reduzieren die Reichweite. Die Produktseite nennt keine garantierten Leckstrom- und Restspannungswerte. Daher reale Messung erforderlich.
- [Sharp PC817XxNSZ1B](https://global.sharp/products/device/lineup/data/pdf/datasheet/PC817XxNSZ1B_e.pdf), DIP-4: Pin 1 Anode, 2 Kathode, 3 Emitter, 4 Kollektor. Stromübertragungsverhältnis mindestens 50 % bei 5 mA LED-Strom, 5 V Kollektor-Emitter-Spannung und 25 °C. Die maximale Sättigungsspannung von 0,2 V ist bei 20 mA LED-Strom und 1 mA Kollektorstrom spezifiziert. Dieser Prüfpunkt entspricht nicht der Schaltung hier. Deshalb ist die Messung an M8 erforderlich.
- [ESP32-C3 Datenblatt](https://www.espressif.com/sites/default/files/documentation/esp32-c3_datasheet_en.pdf), DC Characteristics: bei VDD = 3,3 V ist HIGH ab 2,475 V und LOW bis 0,825 V spezifiziert. Eingangsspannung maximal VDD + 0,3 V unter diesen Bedingungen; kein 5-V- oder 12-V-toleranter Eingang. Für das Projekt verwenden wir engere Prüfgrenzen. Selbst wenn die Versorgung zwischen 3,15 und 3,45 V liegt, ergibt die Rechnung für HIGH höchstens 0,75 × 3,45 V = 2,5875 V als erforderliche Mindestspannung und für LOW mindestens 0,25 × 3,15 V = 0,7875 V als zulässige Obergrenze. Daher prüfen wir an GPIO4 auf mindestens 2,8 V bis zur gemessenen 3V3-Spannung bzw. auf 0 bis 0,6 V. Die Super-Mini-Boardvarianten können unterschiedliche Regler und Pinbeschriftungen haben. Prüfe, ob der 5V-Pin unter USB-Versorgung für die Wandlerlast ausgelegt ist.
- ESPHome-Konfiguration: GPIO4 als Eingang, interner Pull-up deaktiviert, invertiert. Der externe R2 = 10 kΩ stellt den HIGH-Ruhepegel her; PULSE-Filter 20 ms, 60 s Timeout als Startwert (einstellbar von 10 bis 600 s). Ein ausreichend langer LOW-Impuls wird als Erkennung ausgewertet. Kurze Impulse bei hohem Durchfluss können gefiltert werden; tatsächliche Pulsbreite und Zählung überprüfen.

## Dimensionierung bei stabilen 12 V

R1 = 1,5 kΩ / 0,25 W in Reihe zur LED. Bei beispielhaften 1,2 V LED-Spannung und idealem Sensorausgang fließen (12 − 1,2) / 1500 = 7,2 mA. Bei 1,5 V Restspannung wären es etwa 6,2 mA. Ein theoretischer Kurzschluss statt LED und Sensor ergibt 8 mA und 0,096 W am Widerstand. Am oberen Prüfwert von 12,5 V und bei 5 % Widerstandstoleranz ergibt sich selbst bei voller Spannung an R1 rechnerisch höchstens 12,5² / 1425 ≈ 0,110 W. Die Rechnung gilt für statische Spannung. Die Beispielspannungen sind Annahmen, keine gemessenen Sensorwerte. Nicht an 24 oder 30 V betreiben. Alternativ R1 = 2,2 kΩ: bei den gleichen Annahmen ca. 4,9 mA bzw. bei 1,5 V Restspannung 4,2 mA. Damit liegt die LED-Ansteuerung ggf. unter dem Datenblatt-Prüfpunkt von 5 mA; nur nach bestandener Pegel-, Impuls- und Temperaturprüfung am konkreten Aufbau verwenden.

R2 = 10 kΩ / 0,25 W von PC817 Pin 4 an 3V3. Bei 3,3 V beträgt der Pull-up-Strom durch R2 maximal etwa 0,33 mA (bei angenommener LOW-Spannung nahe 0 V). Dadurch ist wenig Kollektorstrom nötig. Der PC817 muss trotzdem bei tatsächlicher LED-Ansteuerung einen LOW-Pegel unter 0,5 V liefern und ausgeschaltet nahe 3,3 V bleiben. Leckstrom des Sensors kann den Optokoppler unerwünscht ansteuern; bei nicht korrekten Pegeln nicht improvisieren, sondern den konkreten Sensor prüfen.

R3 = 1 kΩ / 0,25 W zwischen PC817-Kollektor (Messpunkt mit R2) und GPIO4. Bei versehentlich HIGH geschaltetem GPIO und leitendem Optokoppler begrenzt R3 den Konfliktstrom auf ca. 3,3 mA; er ist kein 12-V-Überspannungsschutz. Der interne Pull-up ist deaktiviert, daher entfällt dessen zusätzlicher Strom. GPIO4 unter Last nachmessen: LOW ≤ 0,6 V, HIGH nahe 3,3 V und ≥ 2,8 V, nicht über 3V3.

Nur der PC817-Ausgang über R3 hängt am GPIO. Kein Spannungsteiler und kein direkter NPN-Anschluss werden hier unterstützt. Das ESP32-Board wird über USB-C mit 5 V versorgt. Seine 5V- und GND-Pins speisen den Step-up-Wandler. Dadurch besteht eine gemeinsame Masse und die Gesamtanlage ist nicht galvanisch isoliert. 12 V dürfen nicht am ESP32 anliegen. Die USB-C-Versorgung muss für Board und Sensor-Wandler ausreichend dimensioniert sein.

## Freigabecheckliste (noch offen)

Für die Reihenfolge der Arbeiten siehe [Aufbauanleitung](../README.md#4-aufbau-und-messungen) und die [Messanleitung](messanleitung.md). Die statischen Multimeterprüfungen sind nur ein Zwischenschritt.

- [ ] Exakte Bauteile, Schaltplan, Polarität, Pinbelegung, Wandlerlast und Versorgung kontrollieren; nur unbeschädigte Boards.
- [ ] Durchgangs- und Kurzschlussprüfung stromlos, dann strombegrenzte Versorgung.
- [ ] 5 V / 12 V / 3,3 V unter Last messen; GPIO4 zunächst getrennt.
- [ ] PC817 Pin 4: ohne Metall nahe 3,3 V (≥ 2,8 V), mit Metall < 0,5 V; keine Spannung oberhalb der 3V3-Schiene.
- [ ] R3 eingebaut; Firmware schon vor dem Aufbau separat per USB installiert; GPIO4 nach Anschluss erneut messen (LOW ≤ 0,6 V, HIGH ≥ 2,8 V und nicht über 3V3).
- [ ] Einschalt-/Ausschaltverhalten und Impulsform per Oszilloskop prüfen, keine unzulässigen Pegel.
- [ ] Bei metallischem Ziel reproduzierbare Impulse, keine Fehlzählung bei Stillstand oder Neustart.
- [ ] Am Zähler mehrere Volumenmessungen bei verschiedenen Durchflüssen, Impulsfaktor und Filter prüfen.
- [ ] Temperatur und Versorgung bei längerer Laufzeit prüfen, Gehäuse, Feuchte- und Zugentlastung beurteilen.
- [ ] Vollständige V2 inklusive Offline/Neustart/OTA und HA-Verbrauchsstatistik praktisch testen.
- [ ] Vor Verkauf: konkretes Set inklusive Anleitung und aller anwendbaren Produkt-/Sicherheitsanforderungen separat prüfen.

Bei Abweichungen die Schaltung ausschalten und Fehler beheben, nicht veröffentlichen oder verkaufen, als wäre sie getestet.
