# Home Assistant Wasserzähler

Mit einem kleinen ESP32 und einem induktiven Sensor kannst du einen geeigneten analogen Wasserzähler auslesen und deinen Wasserverbrauch in Home Assistant überwachen. Du siehst, wie viel Wasser gerade fließt, wie sich dein Verbrauch entwickelt und ob deine Abschläge voraussichtlich ausreichen. Die Auswertung läuft lokal, ohne Cloud und ohne Abo.

**Stand V2:** Die USB-Testfirmware wurde mit einem ESP32-C3 Super Mini und einem NPN-Sensor am Labortest erfolgreich ausgeführt. Die frühere Testverdrahtung ist nach einem Überhitzungsvorfall nicht als sicherer Aufbau anzusehen. Die folgende überarbeitete PC817-Schaltung ist anhand der Datenblätter und rechnerisch geprüft, aber noch nicht am realen Aufbau erprobt. Auch Impulsfaktor und vollständige V2 sind noch nicht im Praxiseinsatz bestätigt. Verwende die alte direkte Verdrahtung nicht mehr.

> **Hinweis zu Sicherheit und Haftung:** DIY-Verbrauchsleser, kein geeichtes Messgerät und keine Sicherheitseinrichtung. Bitte lies vor dem Aufbau die [Haftungshinweise und den Disclaimer](DISCLAIMER.md). Gesetzlich zwingende Ansprüche bleiben unberührt.

## Was bringt mir das?

- Du siehst den aktuellen Durchfluss in Litern pro Minute sowie den Zählerstand und den Verbrauch für heute, den Monat und das Jahr.
- Trinkwasser- und Abwasserpreise kannst du getrennt einstellen. Die Firmware berechnet daraus geschätzte laufende Kosten und zeigt dir, wie viel vom Abschlag noch übrig ist.
- Vergleiche deinen Verbrauch mit gestern, dem Vormonat und den Durchschnittswerten der letzten 7 und 30 erfassten Kalendertage.
- Bei ungewöhnlich hohem oder länger anhaltendem Verbrauch kannst du dich von Home Assistant benachrichtigen lassen, zum Beispiel wenn ein Gartenschlauch vergessen wurde oder eine Toilette dauerhaft Wasser nachlaufen lässt.
- Ein Heartbeat zeigt auch dann die Verbindung an, wenn gerade kein Wasser fließt. Über WLAN- und Betriebszeitdiagnosen lässt sich die Verbindung überprüfen.
- Alle üblichen Einstellungen änderst du direkt in Home Assistant. Nach der ersten Installation sind Updates über WLAN möglich.

## 1. Passt dein Wasserzähler?

Ein induktiver Sensor erkennt eine bewegliche metallische Fläche im Zählwerk. Er zählt deren Vorbeilaufen; ohne geeignetes metallisches Element funktioniert dieses Verfahren nicht. Ein Reedkontakt eignet sich nur für dafür vorgesehene magnetische Impulsgeber.

| Zähler | Status |
|---|---|
| Diehl Metering ALTAIR mit beweglicher metallischer Fläche | Zielmodell des Projekts; die Zählung am montierten Zähler ist noch nicht bestätigt. |
| [ALTAIR V3](https://www.diehl.com/metering/de/produkte-loesungen/produkte/wasserzaehler/altair-v3-de/) | Hersteller unterstützt IZAR-Module; Eigenschaften des DIY-Abgriffs müssen an der konkreten Variante geprüft werden. |
| [ALTAIR MCI V5](https://www.diehl.com/metering/de/produkte-loesungen/produkte/wasserzaehler/altair-mci-v5-de/) | Hersteller dokumentiert einen vorbereiteten Impulsausgang mit 1 l/Impuls. Das ist keine Bestätigung der DIY-Sensor-Kompatibilität. |
| Andere mechanische Zähler | Nur bei geeigneter metallischer Zielfläche und einem reproduzierbaren Impulssignal. Nicht getestet. |

Die voreingestellte Impulsgröße von **1 Liter pro Impuls** ist eine Annahme. Kontrolliere sie immer mit dem echten Zählerstand. Ist kein geeignetes Metallziel vorhanden, kommt ein passender Herstellerimpulsgeber, eine optische Lösung oder eine Funkanbindung infrage.

## 2. Was brauche ich?

**Werbung / Affiliate-Hinweis:** Als Amazon-Partner verdiene ich an qualifizierten Verkäufen. Die folgenden Affiliate-Suchlinks führen zu Amazon.de; du kannst die Komponenten auch anderswo kaufen. Prüfe die Beschreibung des konkreten Artikels.

| Bauteil | Worauf achten? |
|---|---|
| [ESP32-C3 Super Mini](https://www.amazon.de/s?k=ESP32-C3+Super+Mini&tag=bema19910e-21) | Die Firmware ist für dieses Board und GPIO4 ausgelegt. |
| [Heschen LJ18A3-8-Z/BX](https://www.amazon.de/s?k=Heschen+LJ18A3-8-Z%2FBX&tag=bema19910e-21) | NPN-Schließer (NO), 10–30 V DC, nominell 8 mm Schaltabstand. |
| [5-V-auf-12-V-Step-up-Wandler](https://www.amazon.de/s?k=5V+12V+Step+Up+DC+Wandler&tag=bema19910e-21) | Prüfe Eingang, Ausgang, Polarität und Belastbarkeit. |
| [PC817 DIP-4](https://www.amazon.de/s?k=PC817+DIP4&tag=bema19910e-21) | Einzelbauteil mit vier Pins, kein beliebiges Modul. Pinbelegung anhand des Herstellerdatenblatts prüfen. |
| [Widerstände 1,5 kΩ, 10 kΩ und 1 kΩ](https://www.amazon.de/s?k=Metallfilm+Widerstand+Sortiment+1%2F4W&tag=bema19910e-21) | Je einer, mindestens 0,25 W: R1 = 1,5 kΩ (LED), R2 = 10 kΩ (Pull-up), R3 = 1 kΩ (Serienwiderstand zum GPIO). R1 = 2,2 kΩ ist nach erfolgreicher Prüfung als Alternative möglich. |
| [Jumperkabel](https://www.amazon.de/s?k=Dupont+Jumperkabel&tag=bema19910e-21), [USB-C-Datenkabel](https://www.amazon.de/s?k=USB-C+Datenkabel&tag=bema19910e-21), [5-V-Netzteil](https://www.amazon.de/s?k=USB+Netzteil+5V&tag=bema19910e-21) | Verwende eine ausreichend belastbare Stromversorgung und ein Datenkabel für das Flashen. |
| [Multimeter](https://www.amazon.de/s?k=Multimeter+Gleichspannung&tag=bema19910e-21), [Lötzubehör](https://www.amazon.de/s?k=L%C3%B6tstation+Elektronik&tag=bema19910e-21), [Schrumpfschlauch](https://www.amazon.de/s?k=Schrumpfschlauch+Sortiment&tag=bema19910e-21) | Zum Prüfen, Verbinden und Isolieren auf der Werkbank. |
| [Kunststoffgehäuse](https://www.amazon.de/s?k=Kunststoff+Elektronikgeh%C3%A4use&tag=bema19910e-21), [Montageband](https://www.amazon.de/s?k=abnehmbares+doppelseitiges+Montageband&tag=bema19910e-21) | Halterung und Gehäuse müssen für den Aufstellort geeignet sein. |

### Sicherheit und Anschluss

**Wichtig: Alte direkte Verdrahtung nicht weiterverwenden.** Wenn ein ESP32 sehr heiß geworden ist oder möglicherweise 12 V an einem GPIO anlagen, trenne alle Stromquellen und ersetze das Board. Es kann auch dann beschädigt sein, wenn es noch startet. Nicht erneut am PC anschließen. Bei Hitze, Geruch oder Rauch sofort ausschalten.

Arbeite stromlos auf einer trockenen Werkbank mit einem geeigneten 5-V-Kleinspannungsnetzteil (z. B. 2 A) und Strombegrenzung für den Ersttest. Keine Netzspannungsarbeiten. Die Schaltung benötigt ein Multimeter. Wenn du noch nie gelötet oder gemessen hast, lass den Erstaufbau von einer erfahrenen Person kontrollieren. Öffne das Zählwerk nicht und entferne keine Plomben. Das System ist keine Sicherheitseinrichtung.

#### Warum brauchen wir drei Spannungen?

- **5 V:** Das Netzteil versorgt den ESP32 über seinen 5-V-Anschluss und gleichzeitig den Eingang des Step-up-Wandlers. Die beiden Verbraucher werden parallel angeschlossen, nicht hintereinander.
- **12 V:** Der Wandler erhöht 5 V auf 12 V, damit der Heschen-Sensor (10–30 V) arbeiten kann. Diese Spannung darf niemals auf ESP32-Pins gelangen.
- **3,3 V:** Der ESP32 stellt für sein digitales Signal 3,3 V bereit. Der Optokoppler überträgt das Signal mittels Licht: Sein Eingang enthält eine kleine LED, sein Ausgang einen lichtgesteuerten Schalter. Der 1,5-kΩ-Widerstand begrenzt den LED-Strom. Der 10-kΩ-Pull-up zieht die Signalleitung auf 3,3 V, wenn der Schalter offen ist. Erkennt der Sensor Metall, zieht der Optokoppler das Signal auf GND (0 V). Das passt zur invertierten GPIO4-Konfiguration. Zwischen dem Messpunkt (PC817 Pin 4) und GPIO4 sitzt zusätzlich R3 = 1 kΩ. Er begrenzt Strom bei versehentlich als Ausgang konfiguriertem GPIO, schützt aber nicht zuverlässig gegen 12 V.

![Vollständiger Anschluss- und Messplan mit M1–M11](docs/messplan-wasserzaehler.svg)

[Anschluss- und Messplan in voller Auflösung öffnen](docs/messplan-wasserzaehler.svg) · [Schritt-für-Schritt-Messanleitung mit Multimeter-Einstellung, Messspitzen und Sollwerten](docs/messanleitung.md)

#### Lötanleitung – eine Verbindung nach der anderen

Alle Verbindungen nur bei ausgeschaltetem Netzteil und abgezogenem USB-Kabel herstellen. Die Grafik zeigt Netze, keine maßstabsgetreue Platinenbelegung. Prüfe die Aufdrucke am tatsächlichen Board und Wandler. Widerstände haben keine Polung.

| Schritt | Verbindung |
|---|---|
| 1 | Netzteil +5 V → Wandler IN+ und ESP32 5V (zwei separate Leitungen vom Netzteil). |
| 2 | Netzteil Minus → Wandler IN− und ESP32 GND. GND bedeutet Bezugspunkt/Minus, nicht +5 V. |
| 3 | ESP32 noch abtrennen. Wandler auf Polarität und Kurzschluss prüfen (Prüfstufe A). Nur den Wandler einschalten, OUT+ gegen OUT− messen und auf 12,0 V einstellen. Bei festem Wandler die Ausgangsspannung kontrollieren. Ausschalten. |
| 4 | Sensor Braun → Wandler OUT+; Sensor Blau → Wandler OUT−. |
| 5 | R1 (1,5 kΩ; alternativ 2,2 kΩ nach erfolgreicher Messprüfung) zwischen Wandler OUT+ und PC817 Pin 1 (Anode) löten. |
| 6 | Sensor Schwarz → PC817 Pin 2 (Kathode). Schwarz niemals direkt an GPIO4 anschließen. |
| 7 | PC817 Pin 3 (Emitter) → ESP32 GND. |
| 8 | PC817 Pin 4 (Kollektor) → ein Ende von R2 (10 kΩ). Das andere Ende → ESP32 3V3. |
| 9 | R3 (1 kΩ) an PC817 Pin 4 löten. Das freie Ende zeigt zum GPIO4, bleibt aber zunächst **unverbunden**. Lötstellen isolieren und auf Kurzschlüsse kontrollieren. |
| 10 | Erst nach der unten beschriebenen Spannungsprüfung das freie Ende von R3 stromlos mit GPIO4 verbinden. |

Beim PC817 bedeutet der Punkt auf der Oberseite Pin 1. Von oben betrachtet befindet sich bei Punkt oben links Pin 2 darunter, Pin 3 unten rechts und Pin 4 oben rechts. Nicht von der Lötseite abzählen. Verwende keinen unbekannten Optokoppler-Modulaufbau als Ersatz.

Der Wandler darf über einen gemeinsamen Minusanschluss verfügen: Dadurch wird er nicht überbrückt, weil er die positive Spannung erhöht. Ausgangsminus ist nicht mit der schwarzen Signalleitung gleichzusetzen. Bei einem nicht isolierten Wandler teilen sich beide Stromkreise GND; der Optokoppler schützt durch die getrennten Signalpfade, aber die gesamte Schaltung ist nicht galvanisch isoliert. Keine separate USB-Stromquelle parallel zur externen 5-V-Versorgung anschließen. Für die Erstinstallation den ESP32 vollständig vom übrigen Aufbau trennen.

#### Prüfung: erst wenn alles stimmt, geht es weiter

**Du brauchst ein Multimeter.** Die [ausführliche Messanleitung mit nummerierten Messpunkten M1–M11](docs/messanleitung.md) ist für jede einzelne Messung verbindlich; der folgende Abschnitt fasst die Prüfstufen zusammen. Lege die Schaltung auf eine trockene, nichtleitende Unterlage. Nutze beim ersten Einschalten eine geeignete strombegrenzte 5-V-Versorgung. Im Zweifel lass dir beim Messen helfen.

**Prüfstufe A – ohne Strom**

- Ziehe Netzteil und USB ab. Warte, bis die Schaltung entladen ist, und prüfe auf Gleichspannung 0 V.
- Widerstände vor dem Einlöten einzeln messen: Multimeter auf Ω stellen, schwarze Leitung in COM, rote in V/Ω. Ein 1,5-kΩ-Widerstand zeigt ca. 1500 Ω; ein 10-kΩ-Widerstand ca. 10000 Ω. 220 Ω (220E) ist nicht 2,2 kΩ. R3 = 1000 Ω. Falls R1 bereits 2,2 kΩ (2200 Ω) ist, zunächst nicht umlöten, sondern die vollständige Prüfung durchführen. R2 bleibt 10 kΩ, R3 bleibt 1 kΩ.
- Sichtkontrolle: Punkt auf dem PC817 = Pin 1. Keine losen Kupferdrähte, keine Lötbrücke zwischen benachbarten Pins. Prüfe jede Leitung anhand der obigen Tabelle, inklusive Plus und Minus des Wandlers.
- Durchgangsprüfung bei stromloser Schaltung: einzelne Leitungsverbindungen müssen Durchgang haben. Prüfe auch, dass zwischen +5 V und GND bzw. OUT+ und OUT− keine dauerhaft niederohmige Verbindung besteht. Kurzes Piepen durch Kondensatoren ist möglich; ein anhaltendes Piepen ist Anlass zur Prüfung, nicht zur Inbetriebnahme. Bauteile können die Messung beeinflussen.
- GPIO4 bleibt abgezogen. USB bleibt abgezogen.

**Prüfstufe B – Wandler allein**

Schwarze Messleitung in COM, rote in V/Ω (niemals A oder mA). Stelle auf Gleichspannung **V DC** (durchgezogene und gestrichelte Linie), bei manueller Bereichswahl zunächst 20 V oder größer. Widerstand und Durchgang nie unter Spannung messen. Halte die Messspitzen so, dass sie nicht zwei Pins gleichzeitig berühren.

| Nummer | Schwarze Messspitze | Rote Messspitze | Erwartung / Weiter? |
|---|---|---|---|
| B1 | M2 Wandler IN− | M1 Wandler IN+ | Ca. +5,0 V (4,75–5,25 V als Prüfkorridor). Negativ oder außerhalb: ausschalten. |
| B2 | M4 Wandler OUT− | M3 Wandler OUT+ | Ca. +12,0 V (11,5–12,5 V als Prüfkorridor). Negativ, 5 V oder zu hoch: ausschalten und Wandler prüfen. Bei einstellbarem Wandler nach Herstelleranleitung einstellen. |

Ausschalten, erst dann Sensor und übrige Verdrahtung anschließen, GPIO4 bleibt abgezogen.

**Prüfstufe C – gesamter Aufbau, GPIO4 noch frei**

Schalte wieder mit Strombegrenzung ein. Wiederhole die Messungen unter Last; bei Geruch, Rauch, Hitze, häufigen Neustarts oder unerwartet hoher Stromaufnahme sofort ausschalten.

| Nummer | Schwarze Messspitze | Rote Messspitze | Sollwert |
|---|---|---|---|
| C1 | M6 ESP32 GND | M5 ESP32 5V | +4,75 bis +5,25 V (wenn Board für 5 V ausgelegt). |
| C2 | M11 Sensor Blau / OUT− | M10 Sensor Braun / OUT+ | +11,5 bis +12,5 V. |
| C3 | M6 ESP32 GND | M7 ESP32 3V3 | Nahe +3,3 V (3,15–3,45 V als Prüfkorridor). |
| C4 | M6 ESP32 GND | M8 PC817 Pin 4 (GPIO4 noch frei) | Ohne Metall mindestens 2,8 V, höchstens die gemessene 3V3-Spannung, abgesehen von Messgeräte-Toleranz. |
| C5 | M6 ESP32 GND | M8 PC817 Pin 4 | Mit einem Stahlstück vor der Sensorfläche: 0 bis 0,5 V. |
| C6 | M6 ESP32 GND | M8 PC817 Pin 4 | Stahlstück weg: wieder nahe 3,3 V. Mindestens fünfmal wiederholen. |

**STOPP:** Eine Messung passt nicht? Schalte aus. Keinen weiteren Draht anschließen. Das gilt auch, wenn die Sensor-LED leuchtet oder der ESP im WLAN ist: Beides beweist nicht, dass der GPIO-Pegel korrekt ist.

| Typischer Fehler | Was du jetzt prüfst (stromlos) |
|---|---|
| Messwert 12 V an Pin 4 / GPIO4 | Falsche Verdrahtung oder falsches Bauteil. Sofort ausschalten. Sensor-Schwarz darf nur an Pin 2. Bei 12 V am ESP-GPIO Board ersetzen. |
| 0 V oder negativer Wert an der Versorgung | Messspitzen, Netzteil, Kabelfarben und Wandlerpolarität prüfen. |
| 3V3 fehlt oder ESP wird sehr heiß | Falsche Versorgung, Lötbrücke oder defektes Board. Nicht am PC anschließen. |
| PC817 Pin 4 immer 0 V | Metall entfernen; falsche Pinorientierung, Kurzschluss oder Sensor-Leckstrom prüfen lassen. |
| PC817 Pin 4 immer ca. 3,3 V | Prüfe Sensorversorgung, Sensor-LED, Position, R1 und PC817 Pins 1/2/3/4. |
| Widerstand falsch / 220E | Wert mit Ω-Messung am losen Widerstand prüfen; 220E = 220 Ω, 1,5 kΩ = 1500 Ω, 10 kΩ = 10000 Ω. |
| Durchgangsprüfer piept zwischen Plus und Minus | Nicht einschalten; starke Lötbrücken/Kurzschluss ausschließen. |
| Sensor-LED schaltet, ESP zählt nicht oder mehrfach | Erst statische Pegel prüfen, dann Impulsbreite, Entprellung, Verdrahtung und Ausrichtung. Keine Spannung erhöhen oder Filter blind verändern. |

**Prüfstufe D – GPIO4 verbinden und Funktion testen**

Nur nach bestandenen Prüfungen A–C: ESP32 zunächst getrennt flashen (siehe Abschnitt 3), Netzteil ausschalten, das freie Ende von R3 an GPIO4 anschließen, wieder einschalten. Wiederhole die Signalprüfung unter tatsächlicher GPIO-Last direkt am GPIO4 (schwarze Spitze M6, rote Spitze M9, V⎓/20 V): ohne Metall nahe 3,3 V (mindestens 2,8 V, nicht oberhalb 3V3), mit Metall höchstens 0,6 V. Bei Abweichung sofort ausschalten. Im Log oder in Home Assistant den Impulszähler beobachten. Metall fünfmal mit deutlichen Pausen annähern und entfernen: fünf zusätzliche Impulse, keine weiteren bei Stillstand. Mehrfach neu starten und danach kontrollieren, dass kein Verbrauch ohne Bewegung hinzugezählt wird. Für Hardwarefreigabe zusätzlich Einschalt-/Ausschaltverhalten und Signalform per Oszilloskop kontrollieren: Ein Multimeter kann kurze Spitzen nicht erfassen. Am echten Zähler mehrere Volumenmessungen und Temperatur-/Langzeittest durchführen.

Weitere technische Hintergründe, Berechnungen und die Prüfliste zur Hardwarefreigabe findest du in [Hardwareprüfung](docs/hardware-pruefung.md). Die neue Schaltung einschließlich R3 ist noch nicht praktisch freigegeben. Verwende ein geeignetes, kurzschlussgeschütztes 5-V-Kleinspannungsnetzteil mit sicherer Netztrennung und einen für die reale Last spezifizierten Wandler. Vor Dauerbetrieb Überstromschutz passend zur Stromaufnahme und Leitungsbelastbarkeit vorsehen; keine offenen Lötstellen oder losen Steckkontakte in feuchter Umgebung.

## 3. Software installieren

Lade [das Projekt als ZIP](https://github.com/Ben1991/homeassistant-wasserzaehler/archive/refs/heads/main.zip) herunter. Du benötigst die Datei `wasserzaehler.yaml` und eine lokale Kopie von `secrets.example.yaml` namens `secrets.yaml`.

In der Firmware steht oben:

```yaml
substitutions:
  liters_per_pulse: "1.0"
  water_pin: GPIO4
  water_filter: 20ms
  report_interval: 5s
  flow_timeout: 60s
```

Lasse die Hardwareeinstellungen zunächst unverändert. Ändere die Impulsgröße erst, nachdem du sie am Zähler gemessen hast, und vor dem Setzen des endgültigen Zählerstands. Bei einer vorhandenen Installation müssen bei einer Änderung bereits gespeicherte Impulswerte migriert werden.

Trage in die lokale `secrets.yaml` den WLAN-Namen und das Passwort sowie einen zufälligen API-Schlüssel (32 Bytes, Base64) und ein starkes OTA-Passwort ein. Bestehende Secrets anderer Geräte dürfen nicht überschrieben werden. Verwende für jeden Leser nach Möglichkeit individuelle Schlüssel und passe bei Namenskollisionen die `!secret`-Verweise in seiner YAML an. Veröffentliche weder die Secrets-Datei noch eigene Firmware-Binaries.

### ESPHome Device Builder in Home Assistant

1. Installiere und starte den ESPHome Device Builder, sofern deine HA-Installationsart ihn unterstützt.
2. Importiere die YAML oder lege sie im ESPHome-Konfigurationsordner ab. Ergänze die Secrets.
3. Trenne den ESP32 vollständig von Sensor, Wandler und externer Stromversorgung. Verbinde ihn über USB, wähle **Install** und die USB-Installation. Alternativ lade die Factory-Firmware herunter und flashe sie über [ESPHome Web](https://web.esphome.io/).
4. Nach dem Flashen zeigen die Logs die Verbindung zum WLAN und die IP-Adresse an.

### Alternativ unter Windows

Installiere Python 3.12 und ESPHome (die CI verwendet die Version aus `requirements.txt`). Öffne PowerShell im entpackten Ordner:

```powershell
py -3.12 -m pip install -r requirements.txt
py -3.12 -m esphome config wasserzaehler.yaml
[System.IO.Ports.SerialPort]::GetPortNames()
py -3.12 -m esphome run wasserzaehler.yaml --device COM5
```

COM5 ist nur ein Beispiel. Wähle den Anschluss des Wasserlesers, nicht den eines anderen Geräts. Du kannst einen neuen Schlüssel und ein OTA-Passwort lokal mit Python erzeugen:

```powershell
py -3.12 -c "import secrets,base64; print(base64.b64encode(secrets.token_bytes(32)).decode()); print(secrets.token_urlsafe(24))"
```

## 4. Sensor am Wasserzähler testen

1. Nach der Spannungsprüfung und stromlosen Verbindung von GPIO4 prüfe zunächst auf der Werkbank, ob der Sensor mit einem Metallstück reproduzierbar schaltet. Der ESP32 muss dabei pro Erkennung einen Impuls zählen.
2. Befestige den Sensor mit einer geeigneten nichtmetallischen Halterung am Zählwerk, ohne dieses zu verändern. Richte ihn so aus, dass er bei einer Umdrehung der metallischen Fläche einmal ein- und ausschaltet.
3. Lies den Zähler ab, lass beispielsweise 10–20 Liter Wasser laufen und vergleiche den neuen mechanischen Zählerstand mit den zusätzlich gezählten Impulsen. Berechne: Liter pro Impuls = gemessene Liter / gezählte Impulse. Wiederhole die Messung bei verschiedenen Durchflüssen.
4. Übernimm den bestätigten Impulsfaktor in der YAML und flashe gegebenenfalls nochmals. Setze danach den digitalen Zählerstand. Die Erkennung einer Bewegung allein bestätigt den korrekten Volumenfaktor nicht.

## 5. Home Assistant einrichten

Öffne **Einstellungen → Geräte & Dienste**. Nimm das automatisch gefundene ESPHome-Gerät an oder füge die ESPHome-Integration über seine IP-Adresse hinzu. Gib den lokalen API-Schlüssel ein.

Öffne anschließend das Gerät und setze folgende Werte:

| Einstellung | Bedeutung |
|---|---|
| Wasserzählerstand einstellen | Aktueller mechanischer Stand in m³ inklusive Nachkommastellen. |
| Wasser Trinkwasserpreis | Bruttopreis in EUR/m³. |
| Wasser Abwasserpreis | Bruttopreis in EUR/m³, soweit pro bezogenem m³ berechnet. |
| Wasser Grundpreis pro Monat | Summe der monatlichen Fixkosten für Wasser und Abwasser. Jahrespreis durch 12 teilen. |
| Wasser Abschlag pro Monat | Betrag einer normalen Abschlagszahlung; 0 deaktiviert Budgetwarnungen. |
| Wasser Tarif konfiguriert | Einschalten, nachdem du die Preise geprüft hast. Bis dahin bleiben die Kostensensoren unbekannt. |
| Wasser Tages-/Monats-/Jahresverbrauch einstellen | Optional: historische Werte, falls du sie zuverlässig kennst. |
| Wasser Abrechnungsbeginn / Zählerstand Abrechnungsbeginn | Beginn (JJJJ-MM-TT) und damaliger Zählerstand laut Rechnung. |
| Wasser Abschläge pro Abrechnungsjahr | Anzahl der Abschlagszahlungen laut Vertrag. |
| Wasser bisher gezahlte Abschläge / Anzahl bereits gezahlter Abschläge | Tatsächlich geleistete Zahlungen manuell nachführen. |
| Wasser Referenz Jahresverbrauch | Erwartete m³ aus der letzten Jahresabrechnung, bis genug eigene Messdaten vorliegen. |

Alle weiteren Schwellenwerte kannst du über die Konfigurationsentitäten ändern. Die Standardwerte sind Beispiele, keine Empfehlung für jeden Haushalt.

### Energiedashboard

Unter **Energie → Konfiguration → Wasser** fügst du den fortlaufenden Sensor **Wasserzählerstand** hinzu. Er hat die Einheit m³, Geräteklasse Wasser und Zustandsklasse total_increasing. Stelle den tatsächlichen Stand vor dem Hinzufügen ein. Der Momentanverbrauch (L/min) und die zurücksetzenden Periodenwerte sind dafür ungeeignet.

### Diagnose und Warnungen

Die Diagnoseentitäten zeigen Online-Status, Heartbeat, Zeitpunkt des letzten Impulses, Betriebszeit, WLAN-Signalstärke, IP-Adresse, ESPHome-/Firmware-Version, Impulswert und die Menge ohne gültige Uhrzeit. Der Heartbeat wird auch ohne Verbrauch alle fünf Sekunden aktualisiert. Der ESP speichert die Messwerte zwischen Neustarts, sofern sie bereits in den Flash geschrieben wurden.

Zur Offline-Erkennung und für Push-Nachrichten findest du fertige Vorlagen im Ordner [homeassistant](homeassistant). Die [weiteren Einstellungen](docs/weitere-einstellungen.md) erklären die Einrichtung und Berechnungen.

## Updates und Fehlerbehebung

Für ein Update sichere zuerst den Zählerstand, die Periodenwerte, den bisherigen Pulsfaktor und deine Einstellungen. Übernimm deine lokalen Secrets und verwende im ESPHome Device Builder die drahtlose Installation oder die IP-Adresse als `--device`. Die erste Installation aus der USB-Testfirmware muss per USB erfolgen, da diese kein WLAN enthält.

| Problem | Prüfen |
|---|---|
| ESP32 wird nicht erkannt | Datenkabel, USB-Anschluss, COM-Port und ggf. Boot-Modus prüfen. |
| ESP32 wird ungewöhnlich heiß | Sofort stromlos machen, nicht am PC anschließen; Verdrahtung und Versorgung prüfen, beschädigtes Board ersetzen. |
| Dauerhaft HIGH/LOW oder keine Impulse | Sensorversorgung, Pegel am getrennten GPIO, Halterung und Metallziel kontrollieren. |
| Verbrauch zu hoch oder zu niedrig | Impulsfaktor real messen; auf doppelte oder fehlende Impulse achten. |
| WLAN-Verbindung fehlt | 2,4-GHz-WLAN, Secrets, Empfang, IP-Adresse kontrollieren. |
| Kein Zugriff aus HA | API-Schlüssel, IP und ESPHome-Integration prüfen. |
| Kosten fehlen | Tarif-Schalter und gespeicherte Preise prüfen. |
| Zeitwerte fehlen | Home Assistant muss die Uhrzeit synchronisieren. |
| Letzte Änderung vor Stunden | Bei Stillstand ist das normal. Prüfe den Heartbeat. |

Bei Stromausfall gehen nicht erfasste Impulse verloren, und bei einem unerwarteten Reset können noch nicht gespeicherte Impulse verloren gehen. Unbekannte Zeitperioden werden nicht nachträglich geraten. Die Kosten sind geschätzt und keine Abrechnung. Abweichende Abwassergebühren, Gartenwasser, Tarifwechsel und Rückfluss werden nicht automatisch berücksichtigt. Prüfe den echten Zählerstand regelmäßig.

## Entwicklung und Lizenz

Die GitHub-Actions-CI validiert und kompiliert die Firmware mit festgelegter ESPHome-Version und fiktiven Secrets. Sie ersetzt keinen echten Hardwaretest. Dependabot schlägt Updates für die CI-Abhängigkeiten vor.

Der Quellcode steht wie beim [Gaszähler](https://github.com/Ben1991/homeassistant-gaszaehler) unter GPL-3.0-only mit Commons Clause v1.0 ([LICENSE](LICENSE)). Wegen der Verkaufsbeschränkung handelt es sich formal um Source Available, nicht um OSI-Open-Source. Kommerzielle Lizenzierung kann mit Ben1991 vereinbart werden; für Code-Beiträge gilt die [CLA](CLA.md).

Bei Fragen oder Kompatibilitätsmeldungen nutze die [Issues](https://github.com/Ben1991/homeassistant-wasserzaehler/issues). Poste keine Zugangsdaten, IP-Adressen, Seriennummern oder persönlichen Rechnungen. Der Leser ist kein geeichter Zähler und keine Sicherheitseinrichtung.
