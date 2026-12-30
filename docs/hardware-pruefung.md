# Hardwareprüfung – PC817-Schaltung

**Status: Revision C wurde aufgebaut und am Wasserzähler erfolgreich getestet.** Das bestätigt den Funktionstest des konkreten Aufbaus. Es ersetzt nicht die Prüfung der Strombelastbarkeit, des Kurzschlussschutzes und der tatsächlichen Bauteilvarianten bei einem eigenen Aufbau. Die frühere Testverdrahtung führte möglicherweise 12 V auf GPIO4; ein stark erhitztes Board nicht weiterverwenden. Die Ursache ist ohne Messung nicht abschließend belegt.

Beim [Lochrasteraufbau und der KiCad-Platine](../hardware/wz57/README.md) versorgt der 5V-Pin den Wandler. Auf beiden Trägerplatinen fehlt eine eigene Sicherung. Die Prüfung der Strompfade gilt für beide Varianten. Prüfe beim Aufbau zusätzlich die Einbaurichtung des PC817. Der Punkt sitzt von oben gesehen unten rechts auf N15.

## Vor dem ersten Einschalten

Der Plan gilt für den **12-V-Aufbau mit dem genannten NPN-Schließer** und einem nicht isolierten Wandler mit gemeinsamer Masse. Er gilt nicht für einen beliebigen 5-V-Sensor, einen PNP-Ausgang oder ein fertig beschaltetes Optokopplermodul. Die Aderfarben müssen mit dem Schaltbild des gelieferten Sensors übereinstimmen.

| Strompfad | Was im Normalbetrieb passiert | Was vor dem Einschalten feststehen muss |
|---|---|---|
| USB-C → Board → IN+ und IN− | Der Wandler bezieht Strom aus der 5-V-Schiene. Der Sensor wird nicht aus dem 3V3-Regler gespeist. | Der 5V-Pin muss bei USB-Betrieb als Ausgang für die tatsächliche Last geeignet sein. Prüfe Schaltplan, Leiterbahnen, Schutzdiode, Steckverbindungen und Kabel deiner Boardrevision. |
| OUT+ → Braun, Blau → OUT− | Der Sensor wird direkt vom Wandler versorgt. | **Keiner der drei Widerstände begrenzt einen Kurzschluss zwischen Braun und Blau.** Der 12-V-Ausgang und der 5-V-Zuleitungsweg müssen gegen Überstrom geschützt sein. |
| OUT+ → R1 → Pin 1 → Pin 2 → Schwarz | Bei erkanntem Metall zieht der NPN-Ausgang Schwarz gegen Blau. Strom fließt durch die LED des PC817. Ohne Metall kann Schwarz nahe der Sensorspannung liegen. | R1 darf nicht überbrückt sein. Schwarz darf ausschließlich an Pin 2 liegen. Bei vertauschten Pins 1 und 2 kann die LED mehr als die zulässigen 6 V Sperrspannung abbekommen. R1 verhindert das nicht. |
| 3V3 → R2 → Pin 4 → Pin 3 → GND | Der Fototransistor zieht M8 bei erkanntem Metall nach Masse. Sonst zieht R2 M8 auf 3V3. | Pin 4 darf nur über R2 an 3V3 liegen. Eine Brücke über R2 kann beim Schalten die 3V3-Schiene kurzschließen. |
| M8 → R3 → GPIO4 | Der GPIO ist ein hochohmiger Eingang. Im Normalbetrieb liegt M9 praktisch auf dem Pegel von M8. | R3 kann einen falschen 5-V- oder 12-V-Pegel nicht auf sichere 3,3 V begrenzen. Prüfe auch das freie Ende vor dem Anschluss. |

### Stromversorgung und Kurzschlussschutz

Die Angabe **2 A** beschreibt die mögliche Belastung des Beispielnetzteils. Sie sagt nichts darüber aus, welchen Strom ein Boardpin verträgt oder ab welchem Strom ein Schutz abschaltet. Die **200 mA** des Heschen-Sensors beziehen sich auf den Schaltausgang. Den Eigenverbrauch des Sensors muss man separat ermitteln.

Für die Abschätzung gilt `I_Wandler_ein ≈ U_aus × (I_Sensor + I_LED) / (U_ein × Wirkungsgrad)`. Dabei ist `I_Sensor` der Eigenverbrauch ohne externen Laststrom. Bei gemessenem Gesamtstrom am Wandlerausgang ist der LED-Strom schon enthalten. Zum Strom des Wandlers kommt am Netzteil der Bedarf des Boards hinzu. Prüfe auch Einschaltstrom, WLAN-Sendespitzen, Wärmeentwicklung und Spannungsabfall unter Last.

Ein gewöhnlicher Step-up-Wandler kann bei einem Kurzschluss am Ausgang Strom direkt vom Eingang über Spule und Diode leiten. Eine interne Schalterstrombegrenzung reicht dafür unter Umständen nicht aus. Siehe [Texas Instruments, Working with Boost Converters](https://www.ti.com/lit/an/snva731/snva731.pdf). Verwende einen Wandler mit dokumentiertem Ausgangskurzschlussschutz und eine zum schwächsten Teil der Zuleitung passende Strombegrenzung oder Absicherung. Prüfe die Abschaltkennlinie und die maximal zulässige Last des gesamten Strompfads. **Ohne diese Angaben den Wandler nicht über das Board betreiben.** Ein pauschaler Sicherungswert wäre ohne konkrete Bauteile und Einschaltstrom nicht belastbar. Keinen Kurzschluss zum Testen erzeugen.

### Welcher Wandler passt?

Maßgeblich ist die Schnittmenge aus dem Prüfbereich des Projekts (4,75 bis 5,25 V), dem zulässigen Betriebsbereich des Boards und dem des Wandlers. Die 5,25 V sind weder eine gemessene Spannung noch ein Sollwert, den der Wandler erreichen muss. Prüfe vor dem Anschließen die Quelle inklusive Toleranz und Einschaltverhalten. Verwende für den Sensor ausschließlich den 12-V-Ausgang. Auch unter Last muss er im Prüfbereich von 11,5 bis 12,5 V bleiben.

Für den **GTIWUNG Mini Boost 3,7 V auf 5/8/9/12 V** im Zehnerpack nennen [Händlerangaben zum T775](https://www.grelly.de/itm/10x-mini-boost-modul-dc-dc-step-up-wandler-37v-auf-5v-8v-9v-12v-880082204122) einen Eingang von 2,5 bis 5,0 V. **5,0 V am Eingang sind damit zulässig.** Die vier wählbaren Spannungen beschreiben den Ausgang. Bei 5,25 V am Eingang läge diese Variante bereits 0,25 V über der genannten Obergrenze. Die Angebotsbeschreibung belegt weder einen Schutz gegen einen Ausgangskurzschluss noch die zulässige Dauerlast für unsere Anwendung. Für diese Variante gilt deshalb bei B1, C1 und C8 **4,75 bis 5,00 V**, sofern auch das Board diesen Bereich unterstützt. Die Obergrenze muss bereits vor Anschluss des Wandlers durch die Eigenschaften der Quelle abgesichert sein. Plane Reserve für Toleranzen und Messunsicherheit ein. Eine Anzeige von genau 5,00 V am Multimeter belegt das allein nicht. Kann die Quelle mehr liefern, verwende einen Wandler, der den gesamten tatsächlichen Spannungsbereich abdeckt. Prüfe unabhängig davon Dauerlast, Überstromschutz und Ausgangskurzschlussschutz vor dem Betrieb.

Beim ESP32-C3 Super Mini geben Flashgröße, CPU-Takt und vorbestückte Stiftleisten keinen Aufschluss über die Belastbarkeit der USB-Zuleitung. Auch die Bezeichnung PC817 DIP-4 allein identifiziert keinen Hersteller. Die folgenden Grenzwerte beziehen sich auf das verlinkte Sharp-Bauteil. Prüfe bei anderen Fabrikaten Pinbelegung, Stromübertragung und Grenzwerte im jeweiligen Datenblatt.

## Datenblattabgleich

- [Heschen LJ18A3-8-Z/BX](https://heschen.com/de/products/lj18a3-8-z-bx): NPN NO, 10–30 V DC, 200 mA maximaler Ausgangsstrom, Nennschaltabstand 8 mm ± 10 % (Hersteller-Einstellbereich 0–7 mm). Die Abdeckung vergrößert den Abstand. Zielgröße und Metallart beeinflussen die Reichweite. Halte die aktive Fläche des nicht bündig einbaubaren Sensors gemäß Herstellerangaben von umgebendem Metall frei. Die Produktseite nennt keine garantierten Leckstrom- und Restspannungswerte. Daher reale Messung erforderlich.
- [Sharp PC817XxNSZ1B](https://global.sharp/products/device/lineup/data/pdf/datasheet/PC817XxNSZ1B_e.pdf), DIP-4: Pin 1 Anode, 2 Kathode, 3 Emitter, 4 Kollektor. Stromübertragungsverhältnis mindestens 50 % bei 5 mA LED-Strom, 5 V Kollektor-Emitter-Spannung und 25 °C. Die maximale Sättigungsspannung von 0,2 V ist bei 20 mA LED-Strom und 1 mA Kollektorstrom spezifiziert. Dieser Prüfpunkt entspricht nicht der Schaltung hier. Deshalb ist die Messung an M8 erforderlich.
- [ESP32-C3 Datenblatt](https://www.espressif.com/sites/default/files/documentation/esp32-c3_datasheet_en.pdf), DC Characteristics: bei VDD = 3,3 V ist HIGH ab 2,475 V und LOW bis 0,825 V spezifiziert. Eingangsspannung maximal VDD + 0,3 V unter diesen Bedingungen; kein 5-V- oder 12-V-toleranter Eingang. Für das Projekt verwenden wir engere Prüfgrenzen. Selbst wenn die Versorgung zwischen 3,15 und 3,45 V liegt, ergibt die Rechnung für HIGH höchstens 0,75 × 3,45 V = 2,5875 V als erforderliche Mindestspannung und für LOW mindestens 0,25 × 3,15 V = 0,7875 V als zulässige Obergrenze. Daher prüfen wir an GPIO4 auf mindestens 2,8 V bis zur gemessenen 3V3-Spannung bzw. auf 0 bis 0,6 V. Die Super-Mini-Boardvarianten können unterschiedliche Regler und Pinbeschriftungen haben. Prüfe, ob der 5V-Pin unter USB-Versorgung für die Wandlerlast ausgelegt ist.
- ESPHome-Konfiguration: GPIO4 als Eingang, interner Pull-up deaktiviert, invertiert. Der externe R2 = 10 kΩ stellt den HIGH-Ruhepegel her; PULSE-Filter 20 ms, 60 s Timeout als Startwert (einstellbar von 10 bis 600 s). Ein ausreichend langer LOW-Impuls wird als Erkennung ausgewertet. Kurze Impulse bei hohem Durchfluss können gefiltert werden; tatsächliche Pulsbreite und Zählung überprüfen.

## Dimensionierung bei stabilen 12 V

R1 = 1,5 kΩ / 0,25 W in Reihe zur LED. Bei beispielhaften 1,2 V LED-Spannung und idealem Sensorausgang fließen (12 − 1,2) / 1500 = 7,2 mA. Bei 1,5 V Restspannung wären es etwa 6,2 mA. Wenn die vollen 12 V nur über R1 abfallen, ergibt das 8 mA und 0,096 W am Widerstand. Das gilt ausschließlich für diesen Zweig. Am oberen Prüfwert von 12,5 V und bei 5 % Widerstandstoleranz ergibt sich selbst bei voller Spannung an R1 rechnerisch höchstens 12,5² / 1425 ≈ 0,110 W. Die Rechnung gilt für statische Spannung. Die Beispielspannungen sind Annahmen, keine gemessenen Sensorwerte. Nicht an 24 oder 30 V betreiben. Alternativ R1 = 2,2 kΩ: bei den gleichen Annahmen ca. 4,9 mA bzw. bei 1,5 V Restspannung 4,2 mA. Damit liegt die LED-Ansteuerung ggf. unter dem Datenblatt-Prüfpunkt von 5 mA; nur nach bestandener Pegel-, Impuls- und Temperaturprüfung am konkreten Aufbau verwenden.

Mit 12,5 V und 1 425 Ω liegt der Strom durch R1 selbst bei 0 V Spannungsabfall über LED und Sensorausgang bei höchstens **8,78 mA**. Bei gleicher Versorgung ist die Verlustleistung der LED im Vorwärtsbetrieb durch `U² / (4 × R1)` auf rund 27,5 mW begrenzt. Sharp nennt als absolute Grenzwerte bei 25 °C 50 mA und 70 mW. Beachte die temperaturabhängigen Grenzwerte im Datenblatt. Die Rechnung deckt weder eine vertauschte LED noch einen defekten Wandler ab.

R2 = 10 kΩ / 0,25 W von PC817 Pin 4 an 3V3. Bei 3,3 V beträgt der Pull-up-Strom durch R2 maximal etwa 0,33 mA (bei angenommener LOW-Spannung nahe 0 V). Dadurch ist wenig Kollektorstrom nötig. Der PC817 muss trotzdem bei tatsächlicher LED-Ansteuerung einen LOW-Pegel unter 0,5 V liefern und ausgeschaltet nahe 3,3 V bleiben. Leckstrom des Sensors kann den Optokoppler unerwünscht ansteuern; bei nicht korrekten Pegeln nicht improvisieren, sondern den konkreten Sensor prüfen.

R3 = 1 kΩ / 0,25 W zwischen PC817-Kollektor (Messpunkt mit R2) und GPIO4. Bei versehentlich HIGH geschaltetem GPIO und leitendem Optokoppler begrenzt R3 den Konfliktstrom auf ca. 3,3 mA; er ist kein 12-V-Überspannungsschutz. Der interne Pull-up ist deaktiviert, daher entfällt dessen zusätzlicher Strom. GPIO4 unter Last nachmessen: LOW ≤ 0,6 V, HIGH nahe 3,3 V und ≥ 2,8 V, nicht über 3V3.

Bei 3,45 V und jeweils −5 % Widerstandstoleranz fließen durch R2 höchstens 0,364 mA (1,26 mW). Bei einem irrtümlich HIGH treibenden GPIO und leitendem PC817 kommen über R3 höchstens 3,64 mA (12,6 mW) hinzu. Diese Abschätzung gilt nur für die 3V3-Seite. Bei einer Lötbrücke zur Versorgung des Sensors gelten diese Stromwerte nicht mehr.

Nur der PC817-Ausgang über R3 hängt am GPIO. Kein Spannungsteiler und kein direkter NPN-Anschluss werden hier unterstützt. Das ESP32-Board wird über USB-C mit 5 V versorgt. Seine 5V- und GND-Pins speisen den Step-up-Wandler. Dadurch besteht eine gemeinsame Masse und die Gesamtanlage ist nicht galvanisch isoliert. 12 V dürfen nicht am ESP32 anliegen. Die USB-C-Versorgung muss für Board und Sensor-Wandler ausreichend dimensioniert sein.

## Freigabecheckliste (noch offen)

Für die Reihenfolge der Arbeiten siehe [Aufbauanleitung](../README.md#4-aufbau-und-messungen) und die [Messanleitung](messanleitung.md). Die statischen Multimeterprüfungen sind nur ein Zwischenschritt.

- [ ] Exakte Bauteile, Schaltplan, Polarität, Pinbelegung, Wandlerlast und Versorgung kontrollieren; nur unbeschädigte Boards.
- [ ] Belastbarkeit der 5-V-Zuleitung und Ausgangskurzschlussschutz des Wandlers anhand konkreter Daten prüfen. Leitungen und Widerstandspfade stromlos messen, danach nur strombegrenzt einschalten.
- [ ] 5 V / 12 V / 3,3 V unter Last messen; GPIO4 zunächst getrennt.
- [ ] PC817 Pin 4 und freies R3-Ende vor Anschluss an GPIO4 prüfen. Ohne Metall nahe 3,3 V (≥ 2,8 V), mit Metall < 0,5 V; keine Spannung oberhalb der 3V3-Schiene.
- [ ] R3 eingebaut; Firmware schon vor dem Aufbau separat per USB installiert; GPIO4 nach Anschluss erneut messen (LOW ≤ 0,6 V, HIGH ≥ 2,8 V und nicht über 3V3).
- [ ] Vor dem GPIO-Anschluss M8 und das freie R3-Ende beim Ein- und Ausschalten sowie beim Reset gegen GND mit der gleichzeitig gemessenen 3V3-Schiene vergleichen. Nach Anschluss an M9 wiederholen. Auch 5 V und 12 V bei Lastwechsel prüfen. Geeignete Oszilloskoptechnik verwenden und die Masseverbindung der Tastköpfe vorab klären. Keine Masseklemme an eine Plusleitung legen.
- [ ] Bei metallischem Ziel reproduzierbare Impulse, keine Fehlzählung bei Stillstand oder Neustart.
- [ ] Am Zähler mehrere Volumenmessungen bei verschiedenen Durchflüssen, Impulsfaktor und Filter prüfen.
- [ ] Temperatur und Versorgung bei längerer Laufzeit prüfen, Gehäuse, Feuchte- und Zugentlastung beurteilen.
- [ ] Vollständige V2 inklusive Offline/Neustart/OTA und HA-Verbrauchsstatistik praktisch testen.
- [ ] Vor Verkauf: konkretes Set inklusive Anleitung und aller anwendbaren Produkt-/Sicherheitsanforderungen separat prüfen.

Bei Abweichungen die Schaltung ausschalten und Fehler beheben, nicht veröffentlichen oder verkaufen, als wäre sie getestet.
