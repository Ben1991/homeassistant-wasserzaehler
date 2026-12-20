# Home Assistant Wasserzähler – ESPHome, ESP32 und induktiver Sensor

Mit einem kleinen ESP32 und einem induktiven Sensor kannst du einen geeigneten analogen Wasserzähler auslesen und deinen Wasserverbrauch in Home Assistant überwachen. Du siehst, wie viel Wasser gerade fließt, wie sich dein Verbrauch entwickelt und ob deine Abschläge voraussichtlich ausreichen. Die Auswertung läuft lokal, ohne Cloud und ohne Abo.

**Stand V2 (Entwicklungsprojekt, keine Hardwarefreigabe):** Die USB-Testfirmware wurde mit einem ESP32-C3 Super Mini und einem NPN-Sensor am Labortest erfolgreich ausgeführt. Die frühere Testverdrahtung ist nach einem Überhitzungsvorfall nicht als sicherer Aufbau anzusehen. Die folgende überarbeitete PC817-Schaltung ist anhand der Datenblätter und rechnerisch geprüft, aber noch nicht am realen Aufbau erprobt. Auch Impulsfaktor und vollständige V2 sind noch nicht im Praxiseinsatz bestätigt. Verwende die alte direkte Verdrahtung nicht mehr.

> **Hinweis zu Sicherheit und Haftung:** KI-gestütztes DIY-Projekt ohne unabhängige fachliche Validierung. Aufbau und elektrische Arbeiten erfolgen auf eigene Gefahr, soweit gesetzlich zulässig. Kein geeichtes Messgerät und keine Sicherheitseinrichtung. Bitte lies vor dem Aufbau die [Haftungshinweise und den Disclaimer](DISCLAIMER.md). Gesetzlich zwingende Ansprüche bleiben unberührt.

**English summary:** A local ESPHome water meter reader for Home Assistant using an ESP32-C3, an inductive NPN proximity sensor and a PC817 signal interface. Tracks water volume (m³), flow (L/min), estimated drinking-water and wastewater costs, budget alerts and connectivity. The Diehl Metering ALTAIR is the target meter; the revised circuit and full V2 setup are not yet practically validated. [Machine-readable project overview (llms.txt)](llms.txt).

## Dein Weg zum fertigen Leser

1. [Zähler und Bauteile prüfen](#1-passt-dein-wasserzähler).
2. [Firmware auf den losen ESP32 installieren](#3-firmware-installieren-noch-ohne-sensor).
3. [Verdrahten und in vier Stufen messen](#4-aufbau-und-messungen).
4. [Home Assistant verbinden und Impulse testen](#5-home-assistant-verbinden-und-impulse-testen).
5. [Am Zähler montieren und kalibrieren](#6-am-wasserzähler-montieren-und-kalibrieren).
6. [Tarife und Energiedashboard einrichten](#7-tarife-und-energiedashboard-einrichten).

Die [Entitätenreferenz](docs/entitaeten.md) erklärt jede einzelne Home-Assistant-Entity mit Bedeutung, Einheit und Typ, den Beziehungen zu anderen Messwerten, Einstellungen und Warnungen sowie den konkreten Eingabebereichen, Schrittweiten und Startwerten der Regler.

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
| [3D-gedruckte Sensorhalterung für Diehl Altair (Thingiverse)](https://www.thingiverse.com/thing:5431575) | Beispielhalterung zur Montage eines induktiven Sensors am Diehl Altair. Eine gedruckte Halterung kann beim Ersteller des Modells, SirSydom, angefragt bzw. bestellt werden. Vor dem endgültigen Einbau prüfen, ob Sensoraufnahme und Ausrichtung zum verwendeten LJ18A3 passen. |
| [5-V-auf-12-V-Step-up-Wandler](https://www.amazon.de/s?k=5V+12V+Step+Up+DC+Wandler&tag=bema19910e-21) | Prüfe Eingang, Ausgang, Polarität und Belastbarkeit. |
| [PC817 DIP-4](https://www.amazon.de/s?k=PC817+DIP4&tag=bema19910e-21) | Einzelbauteil mit vier Pins, kein beliebiges Modul. Pinbelegung anhand des Herstellerdatenblatts prüfen. |
| [Widerstände 1,5 kΩ, 10 kΩ und 1 kΩ](https://www.amazon.de/s?k=Metallfilm+Widerstand+Sortiment+1%2F4W&tag=bema19910e-21) | Je einer, mindestens 0,25 W: R1 = 1,5 kΩ (LED), R2 = 10 kΩ (Pull-up), R3 = 1 kΩ (Serienwiderstand zum GPIO). R1 = 2,2 kΩ ist nach erfolgreicher Prüfung als Alternative möglich. |
| [Jumperkabel](https://www.amazon.de/s?k=Dupont+Jumperkabel&tag=bema19910e-21), [USB-C-Datenkabel und 5-V-USB-C-Netzteil](https://www.amazon.de/s?k=USB-C+Netzteil+5V&tag=bema19910e-21) | Das USB-C-Netzteil versorgt das ESP32-Board mit 5 V. Vom 5V- und GND-Pin des Boards gehen zwei Leitungen zum Step-up-Wandler. Das Netzteil muss Board und Sensor-Wandler gemeinsam versorgen können, empfohlen sind mindestens 5 V / 2 A. Zum Flashen brauchst du ein USB-C-Datenkabel. Für den Wandler-Ersttest eine strombegrenzte Versorgung verwenden. |
| [Multimeter](https://www.amazon.de/s?k=Multimeter+Gleichspannung&tag=bema19910e-21), [Lötzubehör](https://www.amazon.de/s?k=L%C3%B6tstation+Elektronik&tag=bema19910e-21), [Schrumpfschlauch](https://www.amazon.de/s?k=Schrumpfschlauch+Sortiment&tag=bema19910e-21) | Multimeter für DC-Spannung, Widerstand und Durchgang; Lötwerkzeug und Schrumpfschlauch zum Verbinden und Isolieren. Außerdem eine geeignete Lötunterlage. |
| [Kunststoffgehäuse](https://www.amazon.de/s?k=Kunststoff+Elektronikgeh%C3%A4use&tag=bema19910e-21), [Montageband](https://www.amazon.de/s?k=abnehmbares+doppelseitiges+Montageband&tag=bema19910e-21) | Halterung und Gehäuse müssen für den Aufstellort geeignet sein. |

## 3. Firmware installieren (noch ohne Sensor)

**Lass alle anderen Bauteile zunächst unverbunden.** Für diesen Schritt brauchst du nur den unbeschädigten ESP32 und ein USB-Datenkabel. Das Flashen (Installieren der Firmware) vor dem Löten erleichtert die Fehlersuche. Ein früher überhitztes oder möglicherweise mit 12 V am GPIO beschädigtes Board nicht weiterverwenden oder am PC anschließen.

### Dateien und Zugangsdaten vorbereiten

1. Lade [das Projekt als ZIP](https://github.com/Ben1991/homeassistant-wasserzaehler/archive/refs/heads/main.zip) herunter und entpacke es. Benötigt werden `wasserzaehler.yaml`, `secrets.example.yaml` und bei der Windows-Variante `requirements.txt`.
2. Kopiere `secrets.example.yaml` im selben Ordner als `secrets.yaml`. Achte unter Windows darauf, dass der Dateiname nicht auf `.yaml.txt` endet.
3. Trage unter `wifi_ssid` den Namen deines 2,4-GHz-WLANs und unter `wifi_password` das WLAN-Passwort ein. Setze außerdem `api_encryption_key` (zufällige 32 Bytes als Base64) und `ota_password` (ein starkes individuelles Passwort). Die beiden Schlüssel haben unterschiedliche Zwecke: API verbindet Home Assistant, OTA erlaubt spätere Firmware-Updates.
4. Lass die Hardwareeinstellungen in `wasserzaehler.yaml` zunächst unverändert. `water_pin: GPIO4` bezeichnet den späteren Signalanschluss. `liters_per_pulse: "1.0"` ist nur ein Startwert, den du in Schritt 6 prüfst.

Wenn du Python 3.12 installiert hast, kannst du beide Schlüssel lokal erzeugen:

```powershell
py -3.12 -c "import secrets,base64; print(base64.b64encode(secrets.token_bytes(32)).decode()); print(secrets.token_urlsafe(24))"
```

Die erste Zeile ist der API-Schlüssel, die zweite das OTA-Passwort. Bestehende ESPHome-Secrets anderer Geräte nicht überschreiben: Ergänze fehlende Einträge oder verwende individuelle Schlüsselnamen und passe die passenden `!secret`-Verweise in der YAML an. Veröffentliche weder die Secrets-Datei noch private Firmware-Binaries.

### Variante A: ESPHome Device Builder

1. Installiere und starte den [ESPHome Device Builder](https://esphome.io/install/), sofern deine Home-Assistant-Installationsart ihn unterstützt.
2. Importiere die YAML (Import from File) oder lege sie im ESPHome-Konfigurationsordner ab. Ergänze die Secrets dort.
3. Verbinde **nur den ESP32** per USB mit deinem Computer. Wähle **Install** und die USB-Installation. Verwende dafür z. B. Chrome oder Edge. Alternativ lade bei **Manual download** die Factory-Firmware und installiere sie über [ESPHome Web](https://web.esphome.io/).
4. Warte, bis die Installation beendet ist. Im Log sollte die WLAN-Verbindung mit IP-Adresse erscheinen. Notiere diese IP-Adresse.
5. Ziehe das USB-Kabel ab. Erst dann beginnt der Hardwareaufbau.

### Variante B: Windows PowerShell

Installiere Python 3.12. Öffne den entpackten Projektordner im Explorer und gib in die Adressleiste `powershell` ein. Verbinde nur den ESP32 mit dem PC. Führe die Zeilen einzeln aus:

```powershell
py -3.12 -m pip install -r requirements.txt
py -3.12 -m esphome config wasserzaehler.yaml
[System.IO.Ports.SerialPort]::GetPortNames()
py -3.12 -m esphome run wasserzaehler.yaml --device COM5
```

COM5 ist nur ein Beispiel: Ziehe den ESP32 kurz ab und stecke ihn wieder an, um den neu erscheinenden COM-Port zu ermitteln. Die Installation kann beim ersten Mal länger dauern. Erfolgreich ist sie erst, wenn der Upload abgeschlossen ist und die neue Firmware startet. Notiere die WLAN-IP aus dem Log. Beende die Loganzeige mit Strg+C und ziehe das USB-Kabel ab.

**Zwischenziel:** Der ESP32 startet und verbindet sich mit dem WLAN. Bei einem Fehler bleibst du in Schritt 3; noch nichts an GPIO4 anschließen.

## 4. Aufbau und Messungen

> **Sicherheit zuerst:** Löten und Umverdrahten nur bei abgezogenem Netzteil und USB-Kabel. Keine Arbeiten an Netzspannung. Erstaufbau auf einer trockenen, nichtleitenden Unterlage mit strombegrenzter 5-V-Versorgung. Bei fehlender Fachkenntnis oder Unsicherheit eine Elektrofachkraft hinzuziehen. Die neue Schaltung ist noch nicht praktisch freigegeben. Bei Überhitzung, Geruch, Rauch oder falschen Messwerten sofort sicher ausschalten.

### Was machen die Bauteile?

- Das **ESP32-Board** wird über ein **5-V-USB-C-Netzteil** versorgt. Vom 5V- und GND-Pin des Boards führen Leitungen zum Eingang des Step-up-Wandlers. So kommt die 5-V-Versorgung des Wandlers vom USB-C-Netzteil, ohne dass das Netzteil direkt ans Board gelötet oder verkabelt wird. Der PC817 führt das Sensorsignal auf die ESP32-Eingangsseite.
- Der **Wandler** erhöht 5 V auf 12 V für den Sensor. Die 12 V dürfen niemals an einen ESP32-Anschluss gelangen. Verwende diese Schaltung nur mit 12 V, nicht mit 24 oder 30 V.
- Der **PC817** überträgt das Sensorsignal mittels Licht auf die 3,3-V-Signalseite des ESP32.
- **R1 = 1,5 kΩ** begrenzt den LED-Strom im PC817. **R2 = 10 kΩ** zieht das Signal auf 3,3 V, wenn kein Metall erkannt wird (Pull-up). **R3 = 1 kΩ** begrenzt den Strom bei versehentlich als Ausgang konfiguriertem GPIO4; er schützt nicht zuverlässig gegen 12 V. R1 = 2,2 kΩ ist nur nach vollständiger erfolgreicher Prüfung eine Alternative.

Ein Pull-up ist ein Widerstand, der einen Signaleingang auf einen klaren Ruhepegel zieht. Ohne ihn wäre das GPIO-Signal bei offenem Sensor-Ausgang elektrisch „in der Luft“ und könnte zufällig zwischen 0 und 1 wechseln. Hier hält **R2 den Eingang auf 3,3 V**, solange der PC817-Ausgang nicht durchschaltet. Erkennt der Sensor Metall, schaltet der PC817 das Signal gegen GND und GPIO4 liest LOW. R2 begrenzt dabei den Strom auf ungefähr 0,33 mA. Der ESP32-interne Pull-up ist in der Firmware absichtlich ausgeschaltet, weil R2 diese Aufgabe extern und nachvollziehbar übernimmt. **R2 muss daher eingebaut und korrekt mit 3V3 verbunden sein.**

GND ist der elektrische Bezugspunkt (Minus). ESP32-GND speist über die Leitung zum Wandler auch dessen Minus-Eingang. Damit ist der Gesamtaufbau nicht galvanisch getrennt. Der PC817 überträgt das Schaltsignal optisch, verhindert aber in dieser Verdrahtung keine gemeinsame Masse.

![Anschluss- und Messplan mit M1–M11](docs/messplan-wasserzaehler.svg)

[Plan in voller Auflösung](docs/messplan-wasserzaehler.svg) · [Detaillierte Messanleitung](docs/messanleitung.md)

M1–M11 sind Messstellen, keine zusätzlichen Bauteile. Die Grafik zeigt Verbindungen, keine tatsächliche Pinreihenfolge des ESP32 oder Wandlers. Lies die Beschriftung auf deinem Board und die Datenblätter. Beim einzelnen PC817 mit Punkt oben links (Draufsicht) ist Pin 1 oben links, Pin 2 darunter, Pin 3 unten rechts und Pin 4 oben rechts. Von der Lötseite aus wäre die Darstellung gespiegelt.

### 4.1 Erst nur den Wandler anschließen und prüfen

1. USB-C abziehen. Miss die drei losen Widerstände nach [Prüfung A5–A7](docs/messanleitung.md#2-stufe-a--stromlos-prüfen). 220 Ω (220E) ist nicht 2,2 kΩ.
2. Für den separaten Wandler-Test verbinde eine strombegrenzte 5-V-Quelle mit Wandler IN+ und IN−. ESP32, USB-C und alle anderen Bauteile bleiben getrennt. Das ist nur der Testaufbau; im fertigen Aufbau kommt die Wandler-Versorgung über ESP32-5V/GND.
3. Sensor, PC817 und ESP32 bleiben getrennt. Prüfe den Wandler zunächst stromlos (A1, A2, A14, A15).
4. Schalte nur die strombegrenzte Versorgung des Wandlers ein und miss gemäß [Stufe B](docs/messanleitung.md#3-stufe-b--wandler-allein-einschalten): Eingang ca. 5 V (M2 schwarz, M1 rot), Ausgang ca. 12 V (M4 schwarz, M3 rot).
5. Bei einstellbarem Wandler nach Herstelleranleitung 12,0 V einstellen und nachmessen. Bei falscher Spannung ausschalten. Danach die temporäre Testversorgung abziehen.

### 4.2 Sensor, PC817 und ESP32 verdrahten

Alle Versorgungen bleiben abgezogen. Stelle die folgenden Verbindungen nacheinander her. Das ESP32-Board bekommt später 5 V über USB-C. Vom 5V- und GND-Pin des Boards gehen Leitungen zu Wandler IN+ und IN−. Es wird kein separates Netzteil direkt an die Board-Pins angeschlossen.

| Schritt | Von | Nach |
|---|---|---|
| 1 | ESP32 5V-Pin | Wandler IN+ (5 V) |
| 2 | ESP32 GND-Pin | Wandler IN− |
| 3 | Sensor Braun | Wandler OUT+ (12 V) |
| 4 | Sensor Blau | Wandler OUT− |
| 5 | Wandler OUT+ | Ein Ende von R1 (1,5 kΩ) |
| 6 | Anderes Ende von R1 | PC817 Pin 1 |
| 7 | Sensor Schwarz | PC817 Pin 2 |
| 8 | PC817 Pin 3 | ESP32 GND |
| 9 | PC817 Pin 4 (M8) | Ein Ende von R2 (10 kΩ) |
| 10 | Anderes Ende von R2 | ESP32 3V3 |
| 11 | PC817 Pin 4 (M8) | Ein Ende von R3 (1 kΩ) |
| 12 | Anderes Ende von R3 | **Noch nirgends anschließen.** Ende isolieren, damit es nichts berührt. |

Widerstände haben keine Polung. Kontrolliere jede Verbindung. Keine losen Drähte, Lötbrücken oder blanken Kontakte. Lege geeignete Messstellen fest, bevor du die übrigen Lötstellen isolierst. **Sensor Schwarz darf nicht direkt an GPIO4, ESP32 5V oder 3V3 angeschlossen werden.**

### 4.3 Gesamten Aufbau prüfen – GPIO4 bleibt frei

1. Führe stromlos erneut [Stufe A](docs/messanleitung.md#2-stufe-a--stromlos-prüfen) für alle jetzt verbundenen Teile aus (Widerstände nur einzeln messen, falls noch nicht geprüft).
2. Versorge das Board über sein USB-C-Netzteil. Über die Leitungen an den 5V- und GND-Pins wird damit auch der Step-up-Wandler versorgt. Kein USB-Datenkabel am PC anschließen. Führe die [Messungen C1–C6](docs/messanleitung.md#4-stufe-c--vollständiger-aufbau-ohne-gpio4-verbindung) aus. Am Messpunkt M8 muss das Signal zwischen ca. 3,3 V (kein Metall) und höchstens 0,5 V (Metall erkannt) wechseln.
3. **Nicht weiterbauen, wenn auch nur eine Messung abweicht.** Strom trennen und fachkundig prüfen lassen. Die LED am Sensor allein reicht nicht aus.

### 4.4 GPIO4 zuletzt verbinden

Nur wenn A–C vollständig bestanden wurden: Versorgung entfernen, das freie Ende von R3 an GPIO4 (M9) anschließen. Der ESP32 wurde bereits in Schritt 3 geflasht. Schalte das USB-C-Netzteil ein. Es versorgt das ESP32-Board und über dessen 5V-/GND-Leitungen auch den Wandler. Führe die [Messungen D1–D3](docs/messanleitung.md#5-stufe-d--gpio4-verbinden-und-prüfen) aus. Bei einem falschen Wert sofort ausschalten.

**Zwischenziel:** Alle statischen Messwerte stimmen. Das ist noch keine Freigabe für den Dauerbetrieb. Für Einschaltspitzen, Impulsform und weitere Prüfungen ist die [Hardwareprüfliste](docs/hardware-pruefung.md) maßgeblich; insbesondere reicht ein Multimeter dafür nicht. Lass diese Prüfungen fachkundig durchführen. Erst nach fachkundiger Prüfung der elektrischen Sicherheit auf der Werkbank, des Kurzschluss-/Überstromschutzes, des Gehäuses, der Zugentlastung und der Temperatur kommt eine Montage am Zähler infrage. Die Prüfung des Impulsfaktors folgt am montierten Zähler.

## 5. Home Assistant verbinden und Impulse testen

Nach erfolgreicher elektrischer Prüfung kannst du den Leser auf der Werkbank mit Home Assistant verbinden. Im Betrieb bleibt das Board am USB-C-Netzteil. Die Leitungen vom ESP32-5V-/GND-Pin zum Wandler bleiben angeschlossen. Es darf keine zweite 5-V-Quelle an ESP32-5V oder Wandler IN+ angeschlossen werden.

1. Öffne **Einstellungen → Geräte & Dienste**. Nimm das automatisch gefundene ESPHome-Gerät an oder füge die ESPHome-Integration manuell hinzu.
2. Trage bei Bedarf die IP-Adresse aus Schritt 3 und den API-Schlüssel aus deiner `secrets.yaml` ein (nicht das OTA-Passwort).
3. Öffne das Gerät **Wasserzähler**. Kontrolliere, dass **Online** aktiv ist und **Letztes Lebenszeichen** sich aktualisiert. Prüfe **Wasser Uhrzeit synchron**, bevor du Verbrauchswerte für Tag/Monat/Jahr einstellst.
4. Suche die Diagnoseentität **Wasser erkannte Impulse** (ggf. unter Diagnose oder in Entwicklerwerkzeuge → Zustände). Notiere die Zahl.
5. Nähere ein Stahlstück fünfmal langsam der Sensorfläche und entferne es jeweils vollständig. Nach dem nächsten Messwertintervall muss der Zähler um genau fünf steigen. Ohne Bewegung darf er nicht hochzählen. Wiederhole die Prüfung nach einem Neustart.

Alternativ kannst du die Logs drahtlos ansehen. Das spätere Energiedashboard wird erst nach der Kalibrierung eingerichtet, damit Testimpulse dort nicht als tatsächlicher Verbrauch erscheinen.

## 6. Am Wasserzähler montieren und kalibrieren

1. Nach den bestandenen Hardwareprüfungen ausschalten. Befestige den Sensor mit einer geeigneten nichtmetallischen Halterung von außen am Zähler, ohne Zählwerk, Plomben oder Leitungen zu verändern. Beachte die Vorgaben des Betreibers. Sensorkopf auf die bewegliche Metallfläche ausrichten; der Schaltabstand von 8 mm ist ein Nennwert, keine Garantie durch das Zählerglas. Elektronik trocken und geschützt unterbringen. Erst dann einschalten.
2. Stelle sicher, dass kein anderes Wasser im Haushalt läuft. Notiere gleichzeitig den mechanischen Zählerstand und **Wasser erkannte Impulse**.
3. Lass z. B. 10–20 Liter Wasser laufen, stoppe den Durchfluss und warte auf die Aktualisierung. Notiere beide Werte erneut.
4. Berechne die Literzahl anhand der Differenz des mechanischen Zählers in m³ × 1000. Teile durch die Differenz der Impulszahl. Beispiel: von 116,429 auf 116,449 m³ sind es 20 Liter. Steigt die Diagnose von 50 auf 70 Impulse, sind es 20 Impulse. **20 ÷ 20 = 1 L/Impuls.** Bei 2 Impulsen wären es 10 L/Impuls. Bei 0 Impulsen oder stark wechselnden Ergebnissen stimmt etwas nicht. Erst Ausrichtung und Signal prüfen.
5. Wiederhole die Messung mit unterschiedlichen Durchflüssen. Ändere erst jetzt ggf. `liters_per_pulse` in der YAML und installiere die Firmware erneut per OTA (siehe Updates). Prüfe **Wasser Impulswert**. Bei einer bestehenden Installation ändern sich die aus gespeicherten Impulsen berechneten Werte; ändere den Faktor nicht ohne Datenmigration.
6. Stelle über **Wasserzählerstand einstellen** den echten mechanischen Zählerstand in m³ ein (z. B. 116,449). Warte auf die Aktualisierung und vergleiche **Wasserzählerstand**. Die Auflösung hängt vom Impulsfaktor ab. Das aktuelle Eingabefeld unterstützt bis zu 9999,999 m³; bei höheren Ständen ist eine Firmwareanpassung nötig.
7. Testimpulse können in den Periodenwerten enthalten sein. Setze bei synchronisierter Uhrzeit die drei Einstellungen für Tages-, Monats- und Jahresverbrauch auf tatsächlich bekannte Werte oder bei einer frischen Messung 0. Damit beginnt die Erfassung ab diesem Zeitpunkt; unbekannte historische Verbräuche werden nicht rekonstruiert. Bereits entstandene Diagnose- bzw. Verlaufsdaten werden dadurch nicht gelöscht.

**Zwischenziel:** Der mechanische Zählerstand und der digitale Stand stimmen innerhalb der Impulsauflösung überein, und mehrere Verbrauchsmessungen liefern nachvollziehbare Ergebnisse.

## 7. Tarife und Energiedashboard einrichten

Öffne in Home Assistant das Gerät Wasserzähler. Die Einstellungen befinden sich bei den Konfigurationsentitäten. Die tatsächlich angezeigten Namen können den Gerätenamen als Präfix enthalten. Für die Kostenberechnung brauchst du deine Wasser-/Abwasserrechnung oder deinen Vertrag. Wenn du Werte noch nicht kennst, lass den Schalter **Wasser Tarif konfiguriert** aus.

| Einstellung | Bedeutung |
|---|---|
| Wasserzählerstand einstellen | Aktueller mechanischer Stand in m³ inklusive Nachkommastellen. |
| Wasser Trinkwasserpreis | Bruttopreis in EUR/m³. |
| Wasser Abwasserpreis | Bruttopreis in EUR/m³, soweit pro bezogenem m³ berechnet. |
| Wasser Grundpreis pro Monat | Summe der monatlichen Fixkosten für Wasser und Abwasser. Jahrespreis durch 12 teilen. |
| Wasser Abschlag pro Monat | Betrag einer normalen Abschlagszahlung; 0 deaktiviert Budgetwarnungen. |
| Wasser Tarif konfiguriert | Einschalten, nachdem du die Preise geprüft hast. Bis dahin bleiben die Kostensensoren unbekannt. |
| Wasser Tages-/Monats-/Jahresverbrauch einstellen | Optional: historische Werte, falls du sie zuverlässig kennst. |
| Wasser Abrechnungsbeginn Datum / Wasser Zählerstand Abrechnungsbeginn | Datum im Kalender auswählen und damaligen Zählerstand laut Rechnung angeben. |
| Wasser Abschläge pro Abrechnungsjahr | Anzahl der Abschlagszahlungen laut Vertrag. |
| Wasser bisher gezahlte Abschläge einstellen / Wasser Anzahl bereits gezahlter Abschläge | Tatsächlich geleistete Zahlungen manuell nachführen. |
| Wasser Referenz Jahresverbrauch | Erwartete m³ aus der letzten Jahresabrechnung, bis genug eigene Messdaten vorliegen. |

Beispiel (frei erfunden): 2 €/m³ Trinkwasser + 3 €/m³ Abwasser ergeben 5 €/m³ variable Kosten. Bei 120 € jährlichen Fixkosten trägst du 10 € Grundpreis pro Monat ein. Ein Abschlag ist eine Vorauszahlung, nicht der Preis pro m³. Prüfe zuerst die Eingaben, dann aktiviere den Tarif-Schalter. Weitere Schwellenwerte kannst du über die Konfigurationsentitäten einstellen.

### Energiedashboard

Unter **Energie → Konfiguration → Wasser** fügst du den fortlaufenden Sensor **Wasserzählerstand** (m³, Geräteklasse Wasser, Zustandsklasse total_increasing) hinzu. Nicht **Wasserdurchfluss aktuell** (L/min) oder die zurücksetzenden Periodensensoren wählen. Falls er nicht auswählbar ist, prüfe unter Entwicklerwerkzeuge → Zustände die Einheit, Geräte- und Zustandsklasse sowie, ob der Sensor einen gültigen Zahlenwert liefert. Die ersten Statistiken können verzögert erscheinen. Eine spätere manuelle Korrektur des Zählerstands kann die HA-Statistik beeinflussen.

### Diagnose und Warnungen

Die Diagnoseentitäten zeigen Online-Status, Heartbeat, Zeitpunkt des letzten Impulses, Betriebszeit, WLAN-Signalstärke, IP-Adresse, ESPHome-/Firmware-Version, Impulswert und die Menge ohne gültige Uhrzeit. Der Heartbeat wird auch ohne Verbrauch alle fünf Sekunden aktualisiert. Der ESP speichert die Messwerte zwischen Neustarts, sofern sie bereits in den Flash geschrieben wurden.

Zur Offline-Erkennung und für Push-Nachrichten findest du fertige Vorlagen im Ordner [homeassistant](homeassistant). Die [weiteren Einstellungen](docs/weitere-einstellungen.md) erklären die Einrichtung und Berechnungen.

## Updates und Fehlerbehebung

Für ein Update sichere zuerst den Zählerstand, die Periodenwerte, den bisherigen Pulsfaktor und deine Einstellungen. Übernimm deine lokalen Secrets. Das Board bleibt über sein USB-C-Netzteil versorgt. Updates erfolgen drahtlos per OTA. Währenddessen kein USB-Datenkabel am PC anschließen. Der Step-up-Wandler wird über ESP32-5V/GND gespeist. Keine zweite 5-V-Quelle an Board oder Wandler anschließen. Wähle im ESPHome Device Builder **Install → Wirelessly** oder führe unter Windows im Projektordner folgenden Befehl aus (IP durch die Adresse deines Lesers ersetzen):

```powershell
py -3.12 -m esphome run wasserzaehler.yaml --device 192.168.1.123
```

Für ein erneutes USB-Flashen USB-C-Netzteil vom Board abziehen und den ESP32 vollständig vom übrigen Aufbau trennen. Dann das USB-Datenkabel am PC anschließen. Die erste Installation aus der USB-Testfirmware muss per USB erfolgen, da diese kein WLAN enthält. Kontrolliere anschließend den Zählerstand und die Impulse.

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


### Hinweise zum Update auf den neuen Entwicklungsstand

- **Abrechnungsbeginn Datum** ist jetzt ein echtes Datumsauswahlfeld (Home Assistant ab 2024.4). Der bisherige gespeicherte Textwert wird intern weiterverwendet; ein gültiges Datum erscheint automatisch im neuen Feld. Die frühere Textentität wird nicht mehr von der Firmware angeboten. Prüfe das Datum nach OTA und passe Automationen, die das alte Texteingabefeld verwenden, an die neue `date`-Entität an. Die alte Entität kann in Home Assistant als nicht verfügbar verbleiben. Das Datum darf zwischen 2000 und 2099 liegen; ein ungültiges oder abgelaufenes Datum ergibt keine aktuelle Vertragsabrechnung. Mit Startzählerstand −1 lässt sich die Abrechnung deaktivieren.
- Monatliche und tägliche Grundkosten wachsen entsprechend dem bereits vergangenen Kalenderzeitraum; der Vormonat enthält den vollen Monatsgrundpreis. Budgetwarnungen beziehen sich auf die bisher angefallenen Kosten, nicht auf den gesamten zukünftigen Monatsgrundpreis.
- Impulse ohne sichere Kalenderzuordnung werden nur im Gesamtzähler und im Diagnosewert **Wasser ohne gültige Uhrzeit erfasst** gezählt. Sie werden bei Zeitsynchronisation nicht nachträglich einem Tag zugeschlagen. Der Diagnosewert ist kumulativ, keine zusätzliche Verbrauchsmenge. Prüfe und korrigiere bei Bedarf bekannte Periodenmengen manuell.
- Einige Sensoren erhalten direkt in der Firmware neue Namen und damit gegebenenfalls neue Entitäts-IDs. Andere Einstellungen und Zählerstände bleiben erhalten. Mit der [Übersicht zur Namensmigration](docs/anzeigenamen.md) kannst du vorhandene HA-Verweise auf die neuen Namen umstellen.

## Häufige Fragen

### Kann ich eine analoge Wasseruhr ohne Kamera mit Home Assistant auslesen?
Bei einer geeigneten beweglichen Metallfläche im Zählwerk kann ein induktiver Sensor Impulse erfassen. Das Projekt richtet sich unter anderem an den Diehl Metering ALTAIR; eine bestätigte Kompatibilität der montierten DIY-Lösung liegt noch nicht vor. Siehe [Zählervoraussetzungen](#1-passt-dein-wasserzähler).

### Wie verbinde ich einen 12-V-NPN-Sensor mit einem ESP32?
Das Projekt verwendet die überarbeitete PC817-Signalankopplung mit separaten Spannungspegeln und stufenweiser Messprüfung. Niemals den 12-V-Sensorausgang direkt mit einem GPIO verbinden. Vor dem Aufbau [Schaltung und Messanleitung](#4-aufbau-und-messungen) sowie die fachlichen Prüfanforderungen lesen. Der neue Aufbau ist noch nicht praktisch freigegeben.

### Wie kommen Wasserverbrauch und Kosten ins Home Assistant Energiedashboard?
Nach der Kalibrierung kann ein kumulativer Wasserverbrauch in m³ im Dashboard verwendet werden. Die [Tarifeinstellungen](#7-tarife-und-energiedashboard-einrichten) erklären die getrennten Trinkwasser- und Abwasserpreise, Abschläge und geschätzten Kosten.

### Kann ich ungewöhnlichen Wasserverbrauch oder einen Offline-Sensor erkennen?
Die Firmware bietet Warnwerte für ungewöhnlichen bzw. anhaltenden Verbrauch und Diagnosewerte wie Online-Status und Heartbeat. Benachrichtigungen können über Home Assistant eingerichtet werden. Sie ersetzen weder eine Leckwarnanlage noch eine Sicherheitsabschaltung.

**Verwandtes Projekt:** [Home Assistant Gaszähler](https://github.com/Ben1991/homeassistant-gaszaehler).

## Entwicklung und Lizenz

Die GitHub-Actions-CI validiert und kompiliert die Firmware mit festgelegter ESPHome-Version und fiktiven Secrets. Sie ersetzt keinen echten Hardwaretest. Dependabot schlägt Updates für die CI-Abhängigkeiten vor.

Der Quellcode steht wie beim [Gaszähler](https://github.com/Ben1991/homeassistant-gaszaehler) unter GPL-3.0-only mit Commons Clause v1.0 ([LICENSE](LICENSE)). Wegen der Verkaufsbeschränkung handelt es sich formal um Source Available, nicht um OSI-Open-Source. Kommerzielle Lizenzierung kann mit Ben1991 vereinbart werden; für Code-Beiträge gilt die [CLA](CLA.md).

Bei Fragen oder Kompatibilitätsmeldungen nutze die [Issues](https://github.com/Ben1991/homeassistant-wasserzaehler/issues). Poste keine Zugangsdaten, IP-Adressen, Seriennummern oder persönlichen Rechnungen. Der Leser ist kein geeichter Zähler und keine Sicherheitseinrichtung.


## Entitäten im Detail

## Bedeutung und Zusammenhang jeder Firmware-Entität

Die folgenden Hinweise ergänzen die technische Typ-/Metadaten-Tabelle oben. Einstellbare Werte liegen als Home-Assistant-Konfigurationseingaben vor. Grenzen, Schrittweiten und Startwerte stammen aus `wasserzaehler.yaml`. Tarif-, Warn- und Kalibrierwerte werden dort persistent gespeichert. Die Impulsgröße selbst ist eine Firmware-Substitution und kein Home-Assistant-Regler.

### Messwerte und Verbrauch

| Entity | Bedeutung, Einstellung und Zusammenhang |
|---|---|
| Wasserzählerstand | Kumulierte Wassermenge aus gezählten Impulsen plus eingestelltem Startwert. Fortlaufender Zähler für das Energiedashboard. |
| Wasserdurchfluss aktuell | Aus Impulsabständen berechneter Durchfluss in L/min. Nach dem Durchfluss-Timeout fällt der Wert auf null. |
| Wasserverbrauch heute | Seit lokalem Tageswechsel erfasste Menge. Mit „Wasser Tagesverbrauch einstellen“ korrigierbar. |
| Wasserverbrauch Monat | Menge seit Monatsbeginn, über „Wasser Monatsverbrauch einstellen“ korrigierbar. |
| Wasserverbrauch Jahr | Menge seit Jahresbeginn, über „Wasser Jahresverbrauch einstellen“ korrigierbar. |
| Wasserverbrauch gestern | Abgeschlossene Menge des vorherigen Kalendertags. |
| Wasserverbrauch Vormonat | Abgeschlossene Menge des vorherigen Kalendermonats. |
| Wasserkosten heute | Geschätzte Tageskosten aus Verbrauch, Trinkwasser- und Abwasserpreis sowie zeitanteiligem Grundpreis. |
| Wasserkosten Monat | Entsprechende Kostenschätzung für den laufenden Monat. |
| Wasserkosten Jahr | Entsprechende Kostenschätzung seit Jahresbeginn. |
| Wasser Abschlag verbleibend | Monatlicher Abschlag abzüglich geschätzter laufender Monatskosten. |
| Wasser Gesamtpreis pro m³ | Summe von Trinkwasser- und Abwasserpreis. Wird zusammen mit Verbrauch zur variablen Kostenschätzung verwendet. |
| Wasser Abschlag ausgeschöpft | Prozentualer Anteil des monatlichen Abschlags, der durch geschätzte Kosten verbraucht ist. |
| Wasser erkannte Impulse | Kumulativer Diagnosezähler für vom Sensor erkannte Schaltimpulse. Nützlich zum Testen der Sensorposition. |
| Wasser ohne gültige Uhrzeit erfasst | Kumulierte Menge, die bei fehlender Zeit nicht einem Tag/Monat/Jahr zugeordnet werden konnte. Sie bleibt im absoluten Zählerstand enthalten. |
| Dauer des laufenden Wasserverbrauchs | Zeitspanne des aktuellen Verbrauchsereignisses. Die konfigurierbare maximale Impulspause entscheidet, ob ein Ereignis fortbesteht. |
| Wasser Impulswert | Eingestellte Liter je Impuls, derzeit als Firmware-Konstante. Mit realem Zählerstand validieren, Änderungen erfordern eine Datenmigration. |
| Wasser Tagesdurchschnitt 7 Tage | Mittelwert über erfasste Tage der letzten sieben Kalendertage. „Wasser erfasste Tage 7 Tage“ zeigt die Zahl der verwendeten Tage. |
| Wasser Tagesdurchschnitt 30 Tage | Mittelwert im 30-Tage-Fenster. Stichprobengröße steht in „Wasser erfasste Tage 30 Tage“. |
| Wasser erfasste Tage 7 Tage | Diagnose-Stichprobengröße für den Sieben-Tage-Mittelwert. |
| Wasser erfasste Tage 30 Tage | Diagnose-Stichprobengröße für den 30-Tage-Mittelwert. |
| Wasserkosten Vormonat | Geschätzte Kosten des vorherigen Monats einschließlich vollem monatlichem Grundpreis. |

### Tarif und Abrechnung

| Entity | Bedeutung, Einstellung und Zusammenhang |
|---|---|
| Wasserverbrauch Abrechnungszeitraum | Differenz zwischen Wasserzählerstand und „Wasser Zählerstand Abrechnungsbeginn“. |
| Wasserkosten Abrechnungszeitraum | Geschätzte Vertragskosten aus Verbrauch, beiden variablen Preisen und zeitanteiligem Grundpreis. |
| Wasser geleistete Abschläge | Euro-Summe der bisher gezahlten Beträge, gespeist durch „Wasser bisher gezahlte Abschläge einstellen“. |
| Wasser geplante Jahresabschläge | Monatsabschlag multipliziert mit „Wasser Abschläge pro Abrechnungsjahr“. |
| Wasser erwartete Abschlagssumme | Geleistete Beträge plus erwartete verbleibende Abschläge im aktuellen Zeitraum. Hängt von Zahlungsanzahl und bereits gezahlten Raten ab. |
| Wasser aktueller Abrechnungssaldo | Geschätzte Vertragskosten minus bisher geleistete Abschläge. Positiv bedeutet erwartete Nachzahlung, negativ rechnerisches Guthaben. |
| Voraussichtlicher Wasser-Jahresverbrauch | Hochrechnung auf ein Abrechnungsjahr anhand der bisher gemessenen Menge und des Zeitfortschritts. „Wasser Referenz Jahresverbrauch“ kann die Prognose stützen. |
| Wasser Jahreskosten Prognose | Prognostizierte Jahresmenge × Gesamtpreis je m³ plus Grundpreis. |
| Voraussichtlicher Wasser-Abrechnungssaldo | Prognostizierte Jahreskosten minus erwartete Abschlagssumme. |
| Empfohlener Betrag je Wasser-Abschlagszahlung | Prognostizierte Jahreskosten geteilt durch die insgesamt eingestellte Zahl der Abschläge pro Abrechnungsjahr. Bereits gezahlte Beträge und die Zahl der noch offenen Raten verändern diesen Wert nicht. |
| Wasser Abrechnungszeitraum Fortschritt | Prozentualer Zeitfortschritt zwischen Startdatum und nächstem Abrechnungsjahrestag. |
| Wasser Trinkwasserpreis | Eingabe in EUR/m³. Beeinflusst variablen Kostenanteil und Gesamtpreis. |
| Wasser Abwasserpreis | Eingabe in EUR/m³. Wird zum Trinkwasserpreis addiert. |
| Wasser Grundpreis pro Monat | Fixer monatlicher Tarifbetrag, in Zeitraumkosten anteilig eingerechnet. |
| Wasser Abschlag pro Monat | Eingabe der regelmäßigen Zahlung. Grundlage für verbleibendes Budget und Abschlagsprognose. |
| Wasser Zählerstand Abrechnungsbeginn | Startwert des Vertragszeitraums in m³. Zusammen mit aktuellem Zählerstand ergibt sich der Zeitraumverbrauch. |
| Wasser Abschläge pro Abrechnungsjahr | Anzahl der erwarteten Zahlungen. Steuert geplante Abschläge und empfohlenen Einzelbetrag. |
| Wasser Anzahl bereits gezahlter Abschläge | Zahl der bereits geleisteten Raten im Abrechnungszeitraum. |
| Wasser bisher gezahlte Abschläge einstellen | Manuelle Euro-Summe der bereits geleisteten Zahlungen. Quelle von „Wasser geleistete Abschläge“. |
| Wasser Referenz Jahresverbrauch | Manuell gepflegter Vergleichswert in m³ für die Jahresprognose. |
| Wasser Prognose Nachzahlung Alarmschwelle | Euro-Schwelle für „Wasser Nachzahlung erwartet“. |
| Wasser Abrechnungsbeginn Datum | Vertragsstart als Datumseingabe. Steuert Verbrauch, Kosten, Fortschritt und Prognose des Abrechnungszeitraums. |
| Wasser Tarif konfiguriert | Schalter zur Aktivierung der Tarif- und Kostenauswertung. Die Impulsmessung selbst läuft unabhängig davon. |

### Kalibrierung, Schwellen und Laufzeitoptionen

| Entity | Bedeutung, Einstellung und Zusammenhang |
|---|---|
| Wasserzählerstand einstellen | Setzt den absoluten Zählerstand. Firmware rechnet m³ in gespeicherte Impulse um. Am mechanischen Zähler abgleichen. |
| Wasser Tagesverbrauch einstellen | Korrigiert den Wert des laufenden Tages. Benötigt gültige Uhrzeit und beeinflusst Tageskosten. |
| Wasser Monatsverbrauch einstellen | Korrigiert die laufende Monatsmenge und damit Monatskosten sowie Abschlagsstatus. |
| Wasser Jahresverbrauch einstellen | Korrigiert den laufenden Jahreswert und die Jahreskosten. |
| Wasser Abschlag Warnschwelle | Prozentwert des Abschlags, ab dem „Wasser Abschlag fast erreicht“ aktiv wird. |
| Wasser Tageslimit | Tagesmenge in m³, ab der „Wasser hoher Tagesverbrauch“ ausgelöst wird. |
| Wasser Durchfluss Warnschwelle | Durchfluss in L/min für „Wasser hoher Durchfluss“. |
| Wasser Dauerverbrauch Warnschwelle | Mindestdauer in Minuten für „Wasser Dauerverbrauch auffällig“. |
| Wasser maximale Pause für Dauerverbrauch | Sekunden ohne Impuls, die noch zum selben laufenden Verbrauchsereignis zählen. |
| Wasser WLAN Warnschwelle | Mindestpegel in dBm für die WLAN-Warnung. |
| Wasser Meldeintervall | Sekunden zwischen ESPHome-Berichten. Kleinere Intervalle führen zu häufigeren Aktualisierungen. |
| Wasser Durchfluss Timeout | Zeit ohne Impulse, nach der momentaner Durchfluss als null gemeldet wird. |



### Konkrete Grenzen und Startwerte der Zahleneingaben

Diese Daten sind aus dem aktuellen YAML übernommen. `restore = ja` bedeutet, dass der zuletzt gespeicherte Wert nach Neustart zurückgeladen wird. Kalibrierfelder ohne expliziten Startwert zeigen den aus der Firmware gespeicherten Messstand. Die Kalibrierfelder verwenden die in der Tabelle angegebene feste Schrittweite von 0,001 m³.

| Entity | Einheit | Minimum | Maximum | Schritt | Startwert | Wiederherstellung |
|---|---:|---:|---:|---:|---:|---|
| Wasserzählerstand einstellen | m³ | 0 | 9999.999 | 0.001 | kein expliziter Startwert | nein |
| Wasser Tagesverbrauch einstellen | m³ | 0 | 9999.999 | 0.001 | kein expliziter Startwert | nein |
| Wasser Monatsverbrauch einstellen | m³ | 0 | 9999.999 | 0.001 | kein expliziter Startwert | nein |
| Wasser Jahresverbrauch einstellen | m³ | 0 | 9999.999 | 0.001 | kein expliziter Startwert | nein |
| Wasser Trinkwasserpreis | EUR/m³ | 0 | 30 | 0.001 | 0 | ja |
| Wasser Abwasserpreis | EUR/m³ | 0 | 30 | 0.001 | 0 | ja |
| Wasser Grundpreis pro Monat | EUR/Monat | 0 | 500 | 0.01 | 0 | ja |
| Wasser Abschlag pro Monat | EUR/Monat | 0 | 1000 | 0.01 | 0 | ja |
| Wasser Abschlag Warnschwelle | % | 0 | 100 | 1 | 80 | ja |
| Wasser Tageslimit | m³ | 0 | 30 | 0.01 | 1 | ja |
| Wasser Durchfluss Warnschwelle | L/min | 0 | 100 | 1 | 30 | ja |
| Wasser Dauerverbrauch Warnschwelle | min | 0 | 1440 | 1 | 30 | ja |
| Wasser maximale Pause für Dauerverbrauch | s | 10 | 3600 | 1 | 120 | ja |
| Wasser WLAN Warnschwelle | dBm | -100 | -30 | 1 | -80 | ja |
| Wasser Zählerstand Abrechnungsbeginn | m³ | -1 | 9999.999 | 0.001 | -1 | ja |
| Wasser Abschläge pro Abrechnungsjahr | Anzahl | 1 | 12 | 1 | 12 | ja |
| Wasser Anzahl bereits gezahlter Abschläge | Anzahl | 0 | 12 | 1 | 0 | ja |
| Wasser bisher gezahlte Abschläge einstellen | EUR | 0 | 30000 | 0.01 | 0 | ja |
| Wasser Referenz Jahresverbrauch | m³ | 0 | 10000 | 0.001 | 0 | ja |
| Wasser Prognose Nachzahlung Alarmschwelle | EUR | 0 | 5000 | 1 | 50 | ja |
| Wasser Meldeintervall | s | 1 | 60 | 1 | 5 | ja |
| Wasser Durchfluss Timeout | s | 10 | 600 | 1 | 60 | ja |

### Diagnose und Warnungen

| Entity | Bedeutung und Zusammenhang |
|---|---|
| Online | Verfügbarkeit der ESPHome-API-Verbindung. Für verzögerte Offline-Erkennung kann der optionale HA-Watchdog das Lebenszeichen bewerten. |
| Wasser Uhrzeit synchron | Zeigt, ob die Firmware eine gültige Zeit hat. Kalenderverbrauch und Zeitstempel hängen davon ab. |
| Wasser WLAN schwach | Wird gesetzt, wenn WLAN-Signal unter „Wasser WLAN Warnschwelle“ fällt. |
| Wasser hoher Tagesverbrauch | Wird gesetzt, wenn Tagesmenge „Wasser Tageslimit“ überschreitet. |
| Wasser hoher Durchfluss | Vergleich von aktuellem Durchfluss und eingestellter Durchfluss-Warnschwelle. |
| Wasser Dauerverbrauch auffällig | Vergleich der laufenden Verbrauchsdauer mit der Warnschwelle; Ereignisabgrenzung nutzt die maximale Pause. |
| Wasser Abschlag fast erreicht | Vorwarnung anhand „Wasser Abschlag Warnschwelle“ und verbrauchtem monatlichem Abschlag. |
| Wasser Abschlag überschritten | Zeigt an, dass geschätzte Kosten den monatlichen Abschlag übersteigen. |
| Wasser Abrechnung konfiguriert | Diagnose, ob Vertragsbeginn und benötigte Werte für die Abrechnungsprognose gesetzt sind. |
| Wasser Prognose aus Messwerten | Zeigt, ob genügend aktuelle Messdaten für die Prognose vorliegen. Sonst kann der Referenzverbrauch herangezogen werden. |
| Wasser Nachzahlung erwartet | Wird ausgelöst, wenn prognostizierter Saldo die konfigurierte Nachzahlungsschwelle erreicht. |
| Letztes Lebenszeichen | Regelmäßiger Zeitstempel, auch ohne Wasserverbrauch. Als Heartbeat geeignet; setzt synchronisierte Uhr voraus. |
| Wasser letzter Impuls | Zeitstempel des letzten mit gültiger Uhr erfassten Wasserimpulses. |
| Wasser WLAN Signal | Empfangspegel in dBm, Grundlage für WLAN-Schwellenwarnung. |
| Wasser Betriebszeit | Zeit seit ESP32-Start. Ein Rückgang bedeutet Neustart. |
| Wasser Firmware Version | In der Konfiguration angegebene Projektversion. |
| Wasser ESPHome Version | Version der ESPHome-Laufzeit in der installierten Firmware. |
| Wasser IP-Adresse | Lokale Netzwerkadresse des ESP32. |
| Wasser WLAN Name | SSID, mit der der ESP32 verbunden ist. |
| Wasser Neustart | Startet den ESP32 über Home Assistant neu. |

Die optionalen Watchdog-Entities aus der vorherigen Tabelle werden in Home Assistant angelegt und gehören nicht zur ESPHome-Firmware. Sie werten „Letztes Lebenszeichen“ aus. Kosten- und Warnwerte sind Schätzungen und keine geeichte Abrechnung oder Sicherheitseinrichtung.
