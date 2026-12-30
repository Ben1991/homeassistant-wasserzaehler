# Wasserzähler mit ESPHome in Home Assistant auslesen

Wie viel Wasser hat die Gartenbewässerung heute verbraucht? Läuft nachts noch Wasser, obwohl alle Hähne zu sind? Mit einem ESP32-C3 und einem induktiven Sensor kannst du das direkt in Home Assistant sehen. Der Sensor sitzt außen an der Wasseruhr. Der ESP32 zählt die Impulse und berechnet daraus den Zählerstand, den Durchfluss und den Verbrauch für Tag, Monat und Jahr. Die Daten bleiben im Heimnetz.

Wenn du deine Preise und Abschläge einträgst, siehst du außerdem, wie viel dich Trinkwasser und Abwasser zusammen kosten und ob am Jahresende voraussichtlich eine Nachzahlung ansteht.

> [!WARNING]
> **Revision C wurde mit der beschriebenen Schaltung aufgebaut und am Wasserzähler erfolgreich getestet.** Beim früheren Direktanschluss wurde ein Board sehr heiß. Verwende weder die frühere Verdrahtung noch ein überhitztes Board weiter und schließe ein beschädigtes Board nicht an den PC an. Verbinde die schwarze Sensorleitung niemals direkt mit einem GPIO. Die 12-V-Versorgung darf an keinen Anschluss des ESP32 gelangen.
>
> Der Praxistest bestätigt den beschriebenen Revision-C-Aufbau am getesteten Zähler. Er ist keine pauschale Freigabe für andere Board-, Wandler- oder Sensorvarianten. Lies vor einem eigenen Aufbau die [Hardwareprüfliste](docs/hardware-pruefung.md) und die [Haftungshinweise](DISCLAIMER.md). Das KI-gestützte DIY-Projekt ist kein geeichtes Messgerät und bietet keinen Schutz vor Wasserschäden. Aufbau und Betrieb erfolgen auf eigene Gefahr, soweit gesetzlich zulässig. Gesetzlich zwingende Ansprüche bleiben unberührt.

[Zähler prüfen](#1-passt-dein-wasserzähler) · [Bauteile](#2-was-brauche-ich) · [Firmware](#3-firmware-installieren-noch-ohne-sensor) · [Anschlussplan](#4-aufbau-und-messungen) · [Lötplan](hardware/wz57/README.md) · [Impulstest](#5-home-assistant-verbinden-und-impulse-testen) · [Kalibrierung](#6-am-wasserzähler-montieren-und-kalibrieren) · [Kosten und Dashboard](#7-tarife-und-energiedashboard-einrichten)

## 1. Passt dein Wasserzähler?

Schau dir das Zählwerk an, während Wasser läuft. Der Sensor muss eine bewegliche Metallfläche durch die Abdeckung hindurch erkennen und beim Weiterdrehen wieder freigeben. Ein sichtbarer Zeiger allein sagt wenig darüber aus. Fehlt ein geeignetes Metallziel, kommen je nach Zähler ein passendes Herstellermodul, ein optischer Leser oder Funk infrage.

Das Projekt ist für den **Diehl Metering ALTAIR** gedacht. Beim [ALTAIR V3](https://www.diehl.com/metering/de/produkte-loesungen/produkte/wasserzaehler/altair-v3-de/) beschreibt Diehl den Anschluss von IZAR-Modulen. Beim [ALTAIR MCI V5](https://www.diehl.com/cms/files/ALTAIR-MCI-V5-5.pdf?download=1) nennt der Hersteller **1 Liter pro Impuls** für den vorbereiteten Pulsausgang. Wie viele Liter der außen montierte Sensor tatsächlich pro Impuls erfasst, misst du in [Schritt 6](#6-am-wasserzähler-montieren-und-kalibrieren). Das gilt auch für andere mechanische Wasseruhren.

## 2. Was brauche ich?

**Werbung und Affiliate-Links**

Als Amazon-Partner verdiene ich an qualifizierten Verkäufen. Die Amazon-Links öffnen eine Suche. Vergleiche deshalb vor der Bestellung die genaue Typbezeichnung und die elektrischen Daten.

| Bauteil | Worauf achten? |
|---|---|
| [ESP32-C3 Super Mini](https://www.amazon.de/s?k=ESP32-C3+Super+Mini&tag=bema19910e-21) | Prüfe am Schaltplan deiner Boardvariante, ob der 5V-Pin bei USB-Betrieb den Wandler mitversorgen darf. Der Signaleingang ist GPIO4. |
| [Heschen LJ18A3-8-Z/BX](https://www.amazon.de/s?k=Heschen+LJ18A3-8-Z%2FBX&tag=bema19910e-21) | Wähle die [M18-Variante mit drei Adern](https://heschen.com/de/products/lj18a3-8-z-bx) und NPN-Schließer (NO) für 10–30 V DC. Hier wird er mit 12 V betrieben. |
| [3D-gedruckte Sensorhalterung für Diehl Altair (Thingiverse)](https://www.thingiverse.com/thing:5431575) | Das Modell von SirSydom ist ein Beispiel. Prüfe vor dem Druck, ob die Aufnahme zu deinem M18-Sensor passt. Eine gedruckte Halterung kannst du beim Ersteller des Modells anfragen. |
| [5-V-auf-12-V-Step-up-Wandler](https://www.amazon.de/s?k=5V+12V+Step+Up+DC+Wandler&tag=bema19910e-21) | Der Wandler muss zur tatsächlichen Versorgung einschließlich ihrer Toleranzen passen und auch unter Last stabile 12 V liefern. Wähle ein Modell mit dokumentiertem Schutz bei einem Kurzschluss am Ausgang. |
| [PC817 DIP-4](https://www.amazon.de/s?k=PC817+DIP4&tag=bema19910e-21) | Verwende einen einzelnen Optokoppler mit vier Beinen. Fertige Module können anders beschaltet sein. |
| [Widerstände 1,5 kΩ, 10 kΩ und 1 kΩ](https://www.amazon.de/s?k=Metallfilm+Widerstand+Sortiment+1%2F4W&tag=bema19910e-21) | Du brauchst je einen Widerstand mit mindestens 0,25 W. R1 begrenzt den LED-Strom, R2 hält den Eingang im Ruhezustand auf 3,3 V und R3 liegt in Reihe zu GPIO4. |
| [Lochrasterset mit mehreren Größen bei Amazon](https://www.amazon.de/s?k=Lochrasterplatine+2x8+3x7+4x6+5x7+12+St%C3%BCck+2%2C54&tag=bema19910e-21) oder [BerryBase PBS-DS-57](https://www.berrybase.de/lochrasterplatine-doppelseitig-5x7cm-10-stueck) | Revision A und B verwenden 5 × 7 cm mit 18 × 24 Lötaugen. Revision C passt auf 4 × 6 cm mit 14 × 20 Lötaugen. In allen Fällen müssen die einzelnen Lötaugen durchkontaktiert und voneinander isoliert sein. Zähle das Lochfeld vor dem Kauf. |
| [Jumperkabel](https://www.amazon.de/s?k=Dupont+Jumperkabel&tag=bema19910e-21), [USB-C-Datenkabel und 5-V-USB-C-Netzteil](https://www.amazon.de/s?k=USB-C+Netzteil+5V&tag=bema19910e-21) | Zum Flashen brauchst du ein Datenkabel. Für den Betrieb ist ein 5-V-Netzteil mit 2 A ein Richtwert. Prüfe die Belastbarkeit von Kabel, Board und Wandler separat. |
| [Multimeter](https://www.amazon.de/s?k=Multimeter+Gleichspannung&tag=bema19910e-21), [Lötzubehör](https://www.amazon.de/s?k=L%C3%B6tstation+Elektronik&tag=bema19910e-21), [Schrumpfschlauch](https://www.amazon.de/s?k=Schrumpfschlauch+Sortiment&tag=bema19910e-21) | Für die Tests brauchst du eine geeignete Strombegrenzung für 5 V, eine trockene, nichtleitende Unterlage und isolierte Messspitzen. |
| [Kunststoffgehäuse](https://www.amazon.de/s?k=Kunststoff+Elektronikgeh%C3%A4use&tag=bema19910e-21), [Montageband](https://www.amazon.de/s?k=abnehmbares+doppelseitiges+Montageband&tag=bema19910e-21) | Schütze die Elektronik vor Feuchte und sichere die Kabel gegen Zug. |

Der Heschen-Sensor hat einen Nennschaltabstand von **8 mm ± 10 %**. Als Einstellbereich gibt Heschen **0 bis 7 mm** an. Die Abdeckung zählt zum Abstand dazu. Bei einer kleinen Metallfläche kann die Reichweite deutlich geringer ausfallen.

## 3. Firmware installieren (noch ohne Sensor)

Verbinde zunächst nur den unbeschädigten ESP32 mit dem PC. So kannst du WLAN und Firmware testen, bevor du den Wandler anschließt.

Lade [das Projekt als ZIP](https://github.com/Ben1991/homeassistant-wasserzaehler/archive/refs/heads/main.zip) herunter und entpacke es. Kopiere [secrets.example.yaml](secrets.example.yaml) als `secrets.yaml` in den Ordner mit [wasserzaehler.yaml](wasserzaehler.yaml). Falls dort schon eine Secrets-Datei liegt, ergänze nur die fehlenden Einträge. Verwende bei Namenskonflikten eigene Schlüssel und passe die zugehörigen `!secret`-Verweise an.

Trage unter `wifi_ssid` und `wifi_password` die Zugangsdaten deines 2,4-GHz-WLANs ein. Mit Python 3.12 kannst du die beiden übrigen Werte lokal erzeugen.

```powershell
py -3.12 -c "import secrets,base64; print(base64.b64encode(secrets.token_bytes(32)).decode()); print(secrets.token_urlsafe(24))"
```

Die erste Zeile kommt als `api_encryption_key` in die Datei. Mit diesem [Schlüssel](https://esphome.io/components/api/) verbindet sich Home Assistant. Die zweite Zeile ist das `ota_password` für spätere Updates über WLAN. Bewahre beide Werte privat auf. Auch die kompilierte Firmware enthält Zugangsdaten.

### Installation mit dem ESPHome Device Builder

Öffne den [ESPHome Device Builder](https://esphome.io/install/) und importiere die YAML. Ergänze dort auch die Secrets. Wähle **Install** und die USB-Installation in Chrome oder Edge. Alternativ kannst du über **Manual download** die Factory-Firmware herunterladen und mit [ESPHome Web](https://web.esphome.io/) installieren.

<details>
<summary>Alternativ unter Windows mit PowerShell installieren</summary>

Öffne den entpackten Ordner im Explorer und gib in die Adresszeile `powershell` ein. Die Befehle nutzen Python 3.12 und die ESPHome-Version aus [requirements.txt](requirements.txt). Führe die ersten drei Zeilen einzeln aus. Vergleiche die Anschlussliste vor und nach dem Einstecken des Boards und ersetze `COM5` in der letzten Zeile durch deinen Anschluss.

```powershell
py -3.12 -m pip install -r requirements.txt
py -3.12 -m esphome config wasserzaehler.yaml
[System.IO.Ports.SerialPort]::GetPortNames()
py -3.12 -m esphome run wasserzaehler.yaml --device COM5
```

</details>

Warte, bis die Firmware startet und im Log die WLAN-Verbindung erscheint. Notiere die IP-Adresse für Home Assistant. Beende die Loganzeige in PowerShell mit **Strg+C** und ziehe das USB-Kabel ab.

## 4. Aufbau und Messungen

**Ziehe vor jeder Änderung der Verdrahtung alle Stromquellen ab.** Arbeite nur an Kleinspannung und auf einer trockenen, nichtleitenden Unterlage. Lass den Aufbau bei fehlender Erfahrung von einer Elektrofachkraft prüfen. Bei Hitze, Geruch, Rauch, Neustarts oder abweichenden Messwerten sofort sicher ausschalten und den Fehler klären.

![Anschlussplan mit den Messpunkten M1 bis M11. Den Sensor über den PC817 anschließen und R3 erst nach den Prüfungen A bis C mit GPIO4 verbinden.](docs/messplan-wasserzaehler.svg)

[Plan vergrößern](docs/messplan-wasserzaehler.svg) · [Alle Messungen mit Position der Messspitzen](docs/messanleitung.md) · [Datenblätter und Berechnungen](docs/hardware-pruefung.md)

Die violetten Markierungen zeigen, wo du misst. Die Anschlüsse am Board und am Wandler sind schematisch angeordnet. Im Anschlussplan liegt beim **PC817 in Draufsicht** die Markierung an Pin 1 oben links. Darunter liegt Pin 2, unten rechts Pin 3 und oben rechts Pin 4. Von der Lötseite siehst du die Pins spiegelverkehrt.

### Lochraster-Alternativen

Es gibt drei Lochrasterpläne mit derselben elektrischen Schaltung. Die Koordinaten und Drahtwege sind je Revision unterschiedlich. Nutze für deinen Aufbau nur die zu deiner Grafik gehörende Anleitung.

| Revision | Platine und Lochfeld | Schwerpunkt | Anleitung |
|---|---|---|---|
| A | 5 × 7 cm, 18 × 24 Löcher | Ursprünglicher Plan mit Wandler auf der Trägerplatine | [Revision A und Lötanleitung](hardware/wz57/README.md) |
| B | 5 × 7 cm, 18 × 24 Löcher | Kürzere Drahtwege und mindestens ein freies Loch zwischen getrennten Lötpunkten | [Revision B](hardware/wz57/Revision-B.md) |
| C | 4 × 6 cm, 14 × 20 Löcher | Kompakter Aufbau; Wandler separat und isoliert befestigt | [Revision C](hardware/wz57/Revision-C-4x6.md) |

Die Lochrasterpläne sind rechnerisch auf ihre Rasterpositionen geprüft. Revision C wurde auf einer realen Platine aufgebaut und am Wasserzähler erfolgreich getestet; Revision A und B sind nicht als praktisch getestet dokumentiert. Der Test gilt für den beschriebenen Aufbau und die dabei verwendeten Komponenten. Revision C lässt ein freies Loch zwischen unterschiedlichen Lötpunkten, auch diagonal. Die engen Bauteilpins am ESP32 und PC817 sind konstruktive Ausnahmen.

### Revision C auf 4 × 6 cm

Die Grafik zeigt die Bestückungsseite von oben und die gespiegelte Lötseite. USB-C bleibt beim Umdrehen oben. Rechts sind der externe GTIWUNG-Wandler und der Heschen-Sensor mit ihren Adern separat gezeichnet.

[![Revision C für 4 × 6 cm mit Bestückungsseite, gespiegelter Lötseite, externem Wandler und Heschen-Sensor](hardware/wz57/WZ57-RevC-4x6.svg)](hardware/wz57/WZ57-RevC-4x6.svg)

[Revision C in voller Größe](hardware/wz57/WZ57-RevC-4x6.svg) · [Revision B als PNG](hardware/wz57/WZ57-RevB-Loetplan.png) · [Revision A als PNG](hardware/wz57/WZ57-Loetplan.png) · [Lochpositionen und Lötanleitung](hardware/wz57/README.md)

### Wie verbinde ich Lötpunkte ohne Bauteil?

Die farbigen Linien in den Plänen sind isolierte Drähte. Löte nur die blanken Enden an die angegebenen Lötaugen. Die Isolierung bleibt auf dem Draht und an Kreuzungen erhalten. USB-C muss vor jeder Lötänderung abgezogen sein.

An gemeinsamen Punkten dürfen mehrere Drahtenden nebeneinander am Ring des Lötauges verlötet werden, wenn sie sich ohne Druck sauber unterbringen lassen. Bei Revision C kommen an I3 zwei GND-Drähte zum selben Ring, während der ESP32-Pin bereits im Loch sitzt. Die beiden Drahtenden werden auf der Lötseite nebeneinander angelötet und nicht zusätzlich durch das belegte Loch gesteckt. Prüfe mit Lupe, dass kein Zinn I2 oder I4 berührt. Wenn ein Pad für mehrere Enden zu eng ist, nutze nur die im jeweiligen Revisionsplan beschriebene isolierte Abzweigung oder das vorgesehene Hilfsloch.

### Darf der Wandler an den 5V-Pin?

Prüfe **vor dem Einschalten** die [Stromversorgung und den Kurzschlussschutz](docs/hardware-pruefung.md#stromversorgung-und-kurzschlussschutz). Die 2 A auf dem Netzteil sagen nichts darüber aus, wie viel Strom über dein Board fließen darf. Bei einem Kurzschluss zwischen Braun und Blau hilft keiner der Widerstände. Solange die Belastbarkeit des 5V-Pins, die Absicherung der Zuleitung oder der Kurzschlussschutz des Wandlerausgangs unklar sind, **betreibe den Wandler nicht über das Board**. Überbrücke zum Testen niemals Plus und Minus.

**Der GTIWUNG Mini Boost kann mit 5 V betrieben werden.** Für die Variante mit 2,5 bis 5,0 V Eingang liegt 5,0 V genau an der oberen Grenze. Für diesen Aufbau gilt damit an B1, C1 und C8 ein engerer Prüfbereich von **4,75 bis 5,00 V**. Prüfe vor dem Anschließen, dass die Quelle auch beim Einschalten und bei Lastwechseln innerhalb der zulässigen Grenzen bleibt. Eine einzelne Messung reicht dafür nicht. Der Kurzschlussschutz ist separat zu klären. [Details zur Wandlerauswahl](docs/hardware-pruefung.md#welcher-wandler-passt).

### Zuerst den Wandler allein testen

Miss die drei losen Widerstände nach [A5 bis A7](docs/messanleitung.md#2-stufe-a--stromlos-prüfen). Für R1 ist **1,5 kΩ** vorgesehen. Die [Alternative mit 2,2 kΩ](docs/hardware-pruefung.md#dimensionierung-bei-stabilen-12-v) erfordert eine eigene Prüfung. Ein Aufdruck von `220E` bedeutet nur 220 Ω.

Verbinde ausschließlich den Wandler mit der noch ausgeschalteten, strombegrenzten 5-V-Quelle. Prüfe A1, A2, A14 und A15. Schalte dann die Quelle ein und miss gemäß [Stufe B](docs/messanleitung.md#3-stufe-b--wandler-allein-einschalten) die Spannung an Ein- und Ausgang. Stelle einen regelbaren Wandler nach Herstelleranleitung auf **12,0 V** ein. Trenne die Testversorgung anschließend vollständig.

### Jetzt alles bis auf GPIO4 verdrahten

Im fertigen Aufbau versorgt ein einziges USB-C-Netzteil das Board. Dessen 5V- und GND-Pins speisen den Wandler. Schließe keine zweite Spannungsquelle an. Verwende den gezeigten Sensorzweig nur mit **12 V**. Die höhere zulässige Betriebsspannung des Sensors gilt nicht für die gesamte Schaltung.

| Anschluss | Verbindung |
|---|---|
| ESP32 5V und GND | Verbinde 5V mit IN+ und GND mit IN− am Wandler. |
| Sensor | Braun kommt an OUT+, Blau an OUT− und Schwarz an Pin 2 des PC817. Prüfe die Aderfarben am Aufdruck deines Sensors. |
| PC817 Pin 1 (Anode) | Verbinde OUT+ über **R1 mit 1,5 kΩ** mit Pin 1. |
| PC817 Pin 3 (Emitter) | Verbinde Pin 3 mit GND des ESP32. |
| PC817 Pin 4 (Kollektor, M8) | Verbinde Pin 4 über **R2 mit 10 kΩ** mit 3V3. An denselben Pin 4 kommt ein Ende von **R3 mit 1 kΩ**. |
| Freies Ende von R3 | **Lass es bis Stufe D offen und isoliere es.** |

Ohne Metall hält R2 den Eingang auf 3,3 V. Erkennt der Sensor Metall, leuchtet die LED im PC817 und sein Ausgang zieht das Signal gegen GND. Der interne Pull-up des ESP32 ist ausgeschaltet, deshalb brauchst du R2. Der PC817 überträgt das Signal optisch. Durch die gemeinsame Masse ist der Gesamtaufbau nicht galvanisch getrennt. R3 schützt den Eingang nicht vor 12 V.

### Erst an M8 messen, dann GPIO4 anschließen

Prüfe nach dem Löten [Stufe A](docs/messanleitung.md#2-stufe-a--stromlos-prüfen) bis einschließlich A22. Suche insbesondere nach Brücken zwischen 12 V, 5 V, 3V3 und dem Signal. Schalte erst danach die strombegrenzte 5-V-Versorgung über USB-C ein. Verwende für die Messungen am aufgebauten Gerät keinen PC-Anschluss. Die Tabelle zeigt die Prüfbereiche für den GTIWUNG mit höchstens 5,0 V Eingang. Bei anderen Wandlern beachte die [Grenzen der gesamten Versorgung](docs/hardware-pruefung.md#welcher-wandler-passt).

| Stufe | Schwarz | Rot | Erwartete Gleichspannung |
|---|---|---|---|
| B1, Wandler allein, Eingang | M2 | M1 | 4,75 bis 5,00 V für die genannte GTIWUNG-Variante |
| B2, Wandler allein, Ausgang | M4 | M3 | 11,5 bis 12,5 V |
| C1, Board unter Last | M6 | M5 | 4,75 bis 5,00 V für die genannte GTIWUNG-Variante |
| C2, Sensor | M11 | M10 | 11,5 bis 12,5 V |
| C3, Logikversorgung | M6 | M7 | 3,15 bis 3,45 V. Notiere den Messwert. |
| C4 bis C6, GPIO4 frei | M6 | M8 | Ohne Metall mindestens 2,8 V und höchstens der Wert aus C3. Mit Metall 0 V bis unter 0,5 V. |
| C7, GPIO4 frei | M6 | Freies Ende von R3 | Gleiche Grenzen wie an M8, mit und ohne Metall. |
| C8, Wandlereingang unter Last | M2 | M1 | 4,75 bis 5,00 V für die genannte GTIWUNG-Variante |
| D1 bis D3, GPIO4 verbunden | M6 | M9 | Ohne Metall wie bei M8. Mit Metall 0 bis einschließlich 0,6 V. |

Prüfe in [Stufe C](docs/messanleitung.md#4-stufe-c--vollständiger-aufbau-ohne-gpio4-verbindung) fünfmal mit einem Stück Stahl, ob M8 und das freie Ende von R3 beim Annähern und Entfernen zuverlässig umschalten. Lass noch vor dem Anschluss an GPIO4 mit einem Oszilloskop kontrollieren, dass das Signal auch beim Ein- und Ausschalten und beim Reset zwischen GND und der jeweils anliegenden 3V3-Spannung bleibt. **Erst wenn A bis C bestanden sind**, ziehe das Netzteil ab, prüfe die Spannungsfreiheit und verbinde das freie Ende von R3 mit GPIO4. Prüfe die neue Lötstelle auf Brücken. Schalte wieder ein und wiederhole den Test an M9 gemäß [Stufe D](docs/messanleitung.md#5-stufe-d--gpio4-verbinden-und-prüfen).

Ein Multimeter zeigt kurze Spannungsspitzen und die Form der Impulse nicht zuverlässig. Lass vor der Montage auch das Ein- und Ausschalten, den Überstromschutz, die Temperatur und den mechanischen Schutz nach der [Hardwareprüfliste](docs/hardware-pruefung.md) fachkundig prüfen.

## 5. Home Assistant verbinden und Impulse testen

Öffne nach der elektrischen Prüfung auf der Werkbank **Einstellungen → Geräte & Dienste**. Richte das gefundene ESPHome-Gerät ein. Falls es nicht erscheint, füge die ESPHome-Integration manuell mit der IP-Adresse aus Schritt 3 hinzu. Für die Verbindung brauchst du den API-Schlüssel.

Öffne das Gerät **Wasserzähler**. Prüfe, ob **Online** und **Wasser Uhrzeit synchron** aktiv sind. **Letztes Lebenszeichen** sollte sich bei gültiger Uhrzeit alle fünf Sekunden ändern, auch wenn gerade kein Wasser fließt.

Notiere den Wert von **Wasser erkannte Impulse** unter Diagnose. Führe ein Stück Stahl fünfmal langsam an den Sensor heran und entferne es jeweils vollständig. Nach dem nächsten Messintervall muss der Wert **um genau fünf** gestiegen sein. Bei Stillstand muss er gleich bleiben. Wiederhole den Test nach einem Neustart.

## 6. Am Wasserzähler montieren und kalibrieren

Schalte nach den Prüfungen auf der Werkbank die Versorgung aus. Befestige den Sensor mit einer nichtmetallischen Halterung von außen und richte ihn auf die bewegliche Metallfläche aus. Beachte die Vorgaben des Betreibers. Lass Zählwerk, Plomben und Leitungen unverändert. Schütze die Elektronik vor Feuchte und schalte erst dann wieder ein.

### Wie viele Liter zählt ein Impuls?

Sorge dafür, dass im Haus niemand sonst Wasser verbraucht. Notiere den Stand der Wasseruhr und **Wasser erkannte Impulse**. Lass etwa 20 Liter laufen, drehe den Hahn zu und warte, bis Home Assistant die Werte aktualisiert hat. Lies beide Stände erneut ab.

| Beispiel | Vorher | Nachher | Differenz |
|---|---:|---:|---:|
| Mechanische Wasseruhr | 116,429 m³ | 116,449 m³ | 0,020 m³ = 20 L |
| Wasser erkannte Impulse | 50 | 70 | 20 Impulse |

Teile die gemessenen Liter durch die zusätzlichen Impulse. Im Beispiel ergeben **20 L ÷ 20 Impulse = 1 L pro Impuls**. Bei nur zwei Impulsen wären es rechnerisch 10 L pro Impuls. Wiederhole den Versuch dann mit einer größeren Menge, damit ein einzelner Impuls das Ergebnis weniger stark beeinflusst. Prüfe auch bei langsamem und schnellem Durchfluss. Bleiben die Impulse aus oder schwankt das Ergebnis, kontrolliere zuerst Ausrichtung, Abstand und Signal.

In der YAML steht anfangs `liters_per_pulse: "1.0"`. Weicht dein Ergebnis reproduzierbar ab, passe den Wert bei der Ersteinrichtung vor der endgültigen Kalibrierung an, installiere die Firmware [über WLAN](#updates-und-fehlerbehebung) und kontrolliere **Wasser Impulswert**. Bei einer laufenden Installation würde ein neuer Faktor auch die bereits gespeicherten Impulse anders bewerten. Ändere ihn dann nur mit einer passenden Datenmigration.

### Welchen Stand trage ich ein?

Trage bei **Wasserzählerstand einstellen** den aktuellen mechanischen Stand in m³ ein, im Beispiel **116,449**. Vergleiche anschließend **Wasserzählerstand** mit der Wasseruhr. Das Feld reicht bis 9.999,999 m³ und hat eine Schrittweite von 0,001 m³. Die Firmware rundet auf ganze Impulse.

Eine Korrektur des Gesamtstands ändert die Verbrauchswerte für Tag, Monat und Jahr nicht. Entferne deshalb bei der Ersteinrichtung auch die Testmengen aus diesen drei Werten. Bei synchronisierter Uhr kannst du bekannte Verbräuche eintragen oder mit 0 ab jetzt beginnen. Bereits aufgezeichnete Verlaufsdaten und Diagnosezähler bleiben erhalten.

## 7. Tarife und Energiedashboard einrichten

### Wasserverbrauch anzeigen

Öffne [**Einstellungen → Dashboards → Energie**](https://www.home-assistant.io/docs/energy/water) und füge unter Wasser den Sensor **Wasserzählerstand** hinzu. Er liefert die fortlaufende Menge in m³ mit Geräteklasse `water` und Zustandsklasse `total_increasing`. Für die aktuelle Entnahme eignet sich **Wasserdurchfluss aktuell** in L/min auf deinem eigenen Dashboard.

Richte die Statistik erst nach der Kalibrierung ein. Eine spätere Korrektur kann in der Statistik wie zusätzlicher Verbrauch oder ein Zählerwechsel aussehen.

### Was kostet das Wasser?

Für die Verbrauchsanzeige kannst du **Wasser Tarif konfiguriert** ausgeschaltet lassen. Für eine Kostenschätzung übernimmst du die Bruttopreise aus deiner Rechnung. Die folgenden Beträge sind ein Rechenbeispiel. Alle vier Felder starten bei 0.

| Einstellung in Home Assistant | Beispiel | Was trägst du ein? |
|---|---:|---|
| Wasser Trinkwasserpreis | 2 €/m³ | Den Preis für einen Kubikmeter Trinkwasser. |
| Wasser Abwasserpreis | 3 €/m³ | Die Gebühr je bezogenem Kubikmeter, sofern so abgerechnet wird. |
| Wasser Grundpreis pro Monat | 10 € | Die Summe der monatlichen Fixkosten. Bei 120 € im Jahr teilst du durch zwölf. |
| Wasser Abschlag pro Monat | 60 € | Den Betrag einer regulären Abschlagszahlung. Bei 0 bleiben die Budgetwarnungen aus. |

Aktiviere danach **Wasser Tarif konfiguriert**. Bei 8 m³ in einem abgeschlossenen Monat ergeben sich im Beispiel 8 × 5 € plus 10 € Grundpreis, also **50 €**. Vom Abschlag bleiben 10 € übrig. Für den laufenden Tag, Monat und das Jahr zählt der Grundpreis zeitanteilig. Eine Preisänderung berechnet die angezeigten Periodenkosten neu. Sonderfälle wie Gartenwasserabzüge und gestaffelte Preise berücksichtigt die Firmware nicht.

### Reichen die Abschläge bis zur nächsten Rechnung?

Trage unter **Wasser Abrechnungsbeginn Datum** den Beginn des laufenden Abrechnungsjahres ein und unter **Wasser Zählerstand Abrechnungsbeginn** den damaligen Stand. Der Startwert −1 deaktiviert die Vertragsberechnung. Prüfe **Wasser Abschläge pro Abrechnungsjahr**. Voreingestellt sind zwölf, möglich sind eine bis zwölf Zahlungen. Pflege die Anzahl und die Gesamtsumme der schon gezahlten Abschläge getrennt.

In den ersten 30 Tagen ab Abrechnungsbeginn braucht die Prognose einen positiven **Wasser Referenz Jahresverbrauch**, zum Beispiel aus der letzten Rechnung. Danach rechnet die Firmware den bisherigen Vertragsverbrauch linear hoch. Zeigt **Voraussichtlicher Wasser-Abrechnungssaldo** einen positiven Betrag an, musst du voraussichtlich nachzahlen. Ein negativer Betrag steht für ein Guthaben. Aktualisiere zu jedem neuen Abrechnungsjahr das Datum, den Anfangsstand und beide Angaben zu den Zahlungen.

## Voreinstellungen und Warnungen

| Einstellung | Verhalten mit den Startwerten |
|---|---|
| Sensor | GPIO4 ist invertiert. Der [Impulsfilter](https://esphome.io/components/sensor/pulse_meter/) im Modus `PULSE` verlangt mindestens 20 ms LOW am Eingang. |
| Messwerte | Die Firmware meldet Messwerte standardmäßig alle 5 s. Das Intervall lässt sich von 1 bis 60 s ändern. Das Lebenszeichen bleibt bei 5 s. |
| Durchfluss | Nach 60 s ohne Impuls fällt die Rate auf null. Die Warnung greift bei mehr als 30 L/min. |
| Dauerverbrauch | Die Warnung greift ab 30 Minuten. Eine Pause von mindestens 120 s beendet den laufenden Vorgang. |
| Tagesverbrauch | Die Warnung greift bei mehr als 1 m³ am Tag, also über 1.000 Litern. |
| WLAN | Die Warnung greift unter −80 dBm. |
| Abschlag | Die Vorwarnung greift ab 80 % des Monatsabschlags. Erst über 100 % gilt er als überschritten. |
| Nachzahlung | Bei aktivem Tarif und positivem Abschlag warnt die Firmware, wenn die Prognose mehr als 50 € Nachzahlung ergibt. |

Die [Entitätenreferenz](docs/entitaeten.md) erklärt alle Messwerte und enthält die [Grenzen, Schrittweiten und Startwerte aller 22 Zahleneingaben](docs/entitaeten.md#konkrete-grenzen-und-startwerte-der-zahleneingaben). Wie du bei auffälligem Verbrauch oder ausbleibendem Lebenszeichen eine Nachricht aufs Handy bekommst, steht unter [Warnungen und Offline-Erkennung](docs/weitere-einstellungen.md#warnungen-und-offline-erkennung).

## Updates und Fehlerbehebung

Sichere vor einem Update den Impulsfaktor, den Zählerstand, die Periodenwerte, deine Einstellungen und die lokalen Secrets. Lass den aufgebauten Leser am USB-C-Netzteil und wähle im Device Builder **Install → Wirelessly**. In PowerShell kannst du stattdessen den folgenden Befehl verwenden. Ersetze den Beispielnamen bei Bedarf durch die lokale IP-Adresse deines Lesers.

```powershell
py -3.12 -m esphome run wasserzaehler.yaml --device wasserzaehler.local
```

Die alte USB-Testfirmware hat kein WLAN. Trenne für jede USB-Installation zuerst das Netzteil und den gesamten übrigen Aufbau vom ESP32. Verbinde erst dann das Board mit dem PC.

Kontrolliere nach einem Update den Zählerstand, die Impulse und das Abrechnungsdatum. Das [Datumsfeld](https://esphome.io/components/datetime/) benötigt Home Assistant ab 2024.4 und akzeptiert Jahre von 2000 bis 2099. Der bisherige Textwert bleibt intern erhalten. Prüfe in Automationen und Dashboards den Wechsel von `text` zu `date` und die [geänderten Sensornamen](docs/anzeigenamen.md).

| Beobachtung | Was du prüfen kannst |
|---|---|
| Das Board wird heiß. | Schalte sofort ab. Verwende ein überhitztes Board nicht weiter und schließe es nicht an den PC an. |
| Der PC findet den ESP32 nicht. | Prüfe am losen Board das USB-Datenkabel, den COM-Port und den Boot-Modus. |
| Home Assistant findet das Gerät nicht. | Prüfe WLAN, IP-Adresse und API-Schlüssel. Das OTA-Passwort dient nur den Updates. |
| Der Sensor leuchtet, aber es fehlen Impulse. | Prüfe [M8 und M9](docs/messanleitung.md), den Abstand und die Impulsdauer. Die Sensor-LED allein sagt nichts über den Pegel an GPIO4 aus. |
| Der Zählerstand steigt, der Tagesverbrauch bleibt gleich. | Prüfe **Wasser Uhrzeit synchron** und **Wasser ohne gültige Uhrzeit erfasst**. Die Firmware ordnet solche Mengen später keinem Kalendertag zu. Sie sind im Gesamtstand bereits enthalten. |
| Die Kosten oder die Prognose fehlen. | Kontrolliere Tarifschalter, Uhrzeit, Vertragsbeginn, Anfangsstand und bei einem neuen Abrechnungsjahr den Referenzverbrauch. |

Die Firmware puffert Schreibvorgänge für eine Minute. Bei einem Stromausfall können noch ungespeicherte Impulse verloren gehen. Solange der ESP32 aus ist, zählt er gar nicht. Gleiche den Stand anschließend mit der Wasseruhr ab.

## Häufige Fragen

### Muss ich eine Platine fertigen lassen?

Nein. Du kannst einen der [drei Lochrasterpläne](#lochraster-alternativen) verwenden. Revision A und B brauchen 5 × 7 cm mit 18 × 24 Lötaugen. Die kompakte Revision C braucht 4 × 6 cm mit 14 × 20 Lötaugen und einen separat befestigten Wandler. Zähle die Lötaugen und prüfe den Pinabstand deines ESP32 vor dem Löten.

### Funktioniert das auch ohne Kamera?

Ja, wenn der induktive Sensor die bewegliche Metallfläche zuverlässig erkennt. Ob das an deiner Wasseruhr klappt, zeigt der [Vergleich mit dem mechanischen Zähler](#6-am-wasserzähler-montieren-und-kalibrieren).

### Reicht es, wenn der Wandler im Leerlauf 12 V liefert?

Nein. Prüfe vor dem Anschließen die zulässige Eingangsspannung, den [Kurzschlussschutz](docs/hardware-pruefung.md#stromversorgung-und-kurzschlussschutz) und die Belastbarkeit der 5-V-Zuleitung. Ein einmaliger Messwert sagt nichts über das Verhalten beim Einschalten und unter Last aus.

### Kann ich den Sensor direkt an GPIO4 anschließen?

Nein. Verwende für den beschriebenen 12-V-Sensor die [Schaltung mit PC817](#4-aufbau-und-messungen). Auch ein zusätzlicher Widerstand allein schützt den Eingang nicht vor 12 V.

### Warum steht der Durchfluss auf null, obwohl Wasser läuft?

Die Rate hängt vom Abstand zweier Impulse ab. Bei 1 L pro Impuls und 0,5 L/min kommt nur alle zwei Minuten ein Impuls. Der voreingestellte Timeout läuft schon nach einer Minute ab. Sehr langsamer Verbrauch kann deshalb auch der Dauerwarnung entgehen.

### Welche Werte eignen sich für den Vergleich?

Im Energiedashboard verwendest du den fortlaufenden Zählerstand. Für einen schnellen Vergleich siehst du den Verbrauch von gestern und vom Vormonat sowie Durchschnittswerte über 7 und 30 Tage. Der Mittelwert berücksichtigt nur erfasste, abgeschlossene Kalendertage. Die Zahl der einbezogenen Tage findest du in der Diagnose.

## Entwicklung und Lizenz

Die [GitHub Actions](.github/workflows/ci.yml) prüfen und kompilieren die Firmware für 1 und 10 L pro Impuls mit fiktiven Zugangsdaten. Die Tests laden nichts auf dein Board. Melde Fragen oder Erfahrungen mit deinem Zählermodell gern in den [Issues](https://github.com/Ben1991/homeassistant-wasserzaehler/issues). Lass Zugangsdaten, IP-Adressen, Seriennummern und persönliche Rechnungen weg.

Der Quellcode steht wie beim [Gaszähler](https://github.com/Ben1991/homeassistant-gaszaehler) unter [GPL-3.0-only mit Commons Clause v1.0](LICENSE). Wegen der Verkaufsbeschränkung gilt das Projekt als Source Available. Eine kommerzielle Lizenz kannst du mit Ben1991 vereinbaren. Für Code-Beiträge gilt die [CLA](CLA.md).

**English summary.** This local ESPHome reader uses an ESP32-C3, an inductive NPN sensor and a PC817 to track water use, flow and estimated costs in Home Assistant. The Revision C perfboard build has been assembled and successfully tested on a water meter. The result applies to the tested components and setup; it does not certify other board or converter variants. The design uses the USB-powered board’s 5V pin without an onboard fuse on the carrier. Check the board’s load capability, the full supply range including startup transients, and output short-circuit protection for your own build. The Diehl ALTAIR is the target meter. See the [project overview](llms.txt).
