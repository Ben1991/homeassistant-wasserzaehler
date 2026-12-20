# Home Assistant Wasserzähler

Mit einem kleinen ESP32 und einem induktiven Sensor kannst du einen geeigneten analogen Wasserzähler auslesen und deinen Wasserverbrauch in Home Assistant überwachen. Du siehst, wie viel Wasser gerade fließt, wie sich dein Verbrauch entwickelt und ob deine Abschläge voraussichtlich ausreichen. Die Auswertung läuft lokal, ohne Cloud und ohne Abo.

**Stand V2:** Die USB-Testfirmware wurde mit einem ESP32-C3 Super Mini und einem NPN-Sensor am Labortest erfolgreich ausgeführt. Die Impulserkennung funktioniert. Die endgültige Montage, der Impulsfaktor am echten Wasserzähler und die vollständige V2 müssen noch im Praxiseinsatz bestätigt werden.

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
| Diehl Metering ALTAIR mit beweglicher metallischer Fläche | Zielmodell des Projekts; der Sensortest ist bestanden, die Zählung am montierten Zähler noch nicht bestätigt. |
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
| [Optokoppler-Eingangsmodul](https://www.amazon.de/s?k=Optokoppler+12V+Eingang+3.3V+Ausgang&tag=bema19910e-21) | Empfohlen: ein für NPN-Signale geeigneter 12-V-Eingang und ein passiver Open-Collector-Ausgang mit 3,3-V-Pull-up. |
| [2,2-kΩ-Widerstand](https://www.amazon.de/s?k=2.2k+Ohm+Metallfilm+Widerstand&tag=bema19910e-21) | Pull-up für einen geeigneten Open-Collector-Ausgang. |
| [Jumperkabel](https://www.amazon.de/s?k=Dupont+Jumperkabel&tag=bema19910e-21), [USB-C-Datenkabel](https://www.amazon.de/s?k=USB-C+Datenkabel&tag=bema19910e-21), [5-V-Netzteil](https://www.amazon.de/s?k=USB+Netzteil+5V&tag=bema19910e-21) | Verwende eine ausreichend belastbare Stromversorgung und ein Datenkabel für das Flashen. |
| [Multimeter](https://www.amazon.de/s?k=Multimeter+Gleichspannung&tag=bema19910e-21), [Lötzubehör](https://www.amazon.de/s?k=L%C3%B6tstation+Elektronik&tag=bema19910e-21), [Schrumpfschlauch](https://www.amazon.de/s?k=Schrumpfschlauch+Sortiment&tag=bema19910e-21) | Zum Prüfen, Verbinden und Isolieren auf der Werkbank. |
| [Kunststoffgehäuse](https://www.amazon.de/s?k=Kunststoff+Elektronikgeh%C3%A4use&tag=bema19910e-21), [Montageband](https://www.amazon.de/s?k=abnehmbares+doppelseitiges+Montageband&tag=bema19910e-21) | Halterung und Gehäuse müssen für den Aufstellort geeignet sein. |

### Sicherheit und Anschluss

Arbeite stromlos auf einer trockenen Werkbank. Öffne das Zählwerk nicht, entferne keine Plomben und belaste keine wasserführenden Leitungen. Verwende eine zulässige, abnehmbare Halterung. Das Gerät ist keine Sicherheitseinrichtung und kann einen Wasserschaden nicht zuverlässig verhindern. Verwende es nicht als alleinige Steuerung einer Wasserabsperrung.

Der [Heschen-Sensor](https://heschen.com/de/products/lj18a3-8-z-bx) benötigt eine höhere Spannung als der ESP32. Verbinde niemals 12 V mit GPIO4 oder 3V3. Empfohlen wird eine geeignete Signaltrennung:

![Lötplan Wasserzähler: 5-V- und 12-V-Versorgung, NPN-Sensor, Optokoppler, 2,2-kΩ-Pull-up und GPIO4](docs/loetplan-wasserzaehler.png)

[Anschlussplan in voller Auflösung öffnen](docs/loetplan-wasserzaehler.png)

Die braune Sensorader kommt an 12 V (OUT+), die blaue an OUT− und die schwarze an den Signaleingang des Optokopplers. Dessen Ausgang verbindet GPIO4 bei erkanntem Metall mit GND. Der Widerstand liegt zwischen **3V3 und GPIO4**, nicht zwischen 12 V und dem ESP32. Die Grafik stellt die Anschlüsse schematisch dar, nicht die tatsächliche Pin-Anordnung der Platinen.

Der Plan setzt ein fertiges, für 12 V ausgelegtes Optokoppler-Eingangsmodul mit passivem Kollektor-/Emitter-Ausgang voraus, nicht eine nackte Optokoppler-LED. Prüfe die Anschlussbezeichnungen und die NPN-Kompatibilität anhand seines Datenblatts. Bei gemeinsamer Stromversorgung mit nicht isoliertem Wandler besteht keine vollständige galvanische Trennung der Stromkreise. Spannungswandler-Ausgänge vor dem Anschluss messen. Ein direkter Anschluss ohne Optokoppler ist nur bei einem nachweislich 3,3-V-kompatiblen Open-Collector-Signal zulässig; NPN allein garantiert das nicht. Bei einem nicht isolierten Wandler sind die Minusanschlüsse üblicherweise intern verbunden. Prüfe das im stromlosen Zustand.

Lasse GPIO4 zunächst getrennt und prüfe das Ausgangssignal mit Pull-up gegen ESP32-GND: ohne Metall ungefähr 3,3 V, bei Metall ungefähr 0 V. Die Schaltung darf nie eine höhere Spannung an den GPIO abgeben. Ist die Ausgangsschaltung unklar, verwende Signaltrennung statt zu experimentieren.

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
3. Verbinde den ESP32 über USB, wähle **Install** und die USB-Installation. Alternativ lade die Factory-Firmware herunter und flashe sie über [ESPHome Web](https://web.esphome.io/).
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

1. Prüfe zunächst auf der Werkbank, ob der Sensor mit einem Metallstück reproduzierbar schaltet. Der ESP32 muss dabei pro Erkennung einen Impuls zählen.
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
