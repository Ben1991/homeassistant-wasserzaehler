# Entitäten – Wasserzähler

Die Tabelle dokumentiert alle von der ESPHome-Konfiguration veröffentlichten Entitäten und die separat installierbaren HA-Watchdog-Helfer. Interne Rohimpulszähler und Variablen werden absichtlich nicht als eigene HA-Entität angeboten. Standardwerte und Einheiten stammen aus der YAML; WLAN-Signal und Betriebszeit bekommen ihre Metadaten vom ESPHome-Plattformstandard.

## Was gehört ins Dashboard?

- **Gesamtzähler:** Wasserzählerstand, m³, Geräteklasse `water`, Zustandsklasse `total_increasing`. Nur diesen fortlaufenden Volumenzähler für den Gas-/Wasserverbrauch im Energiedashboard auswählen. Nach manueller Korrektur ggf. HA-Statistiken prüfen.
- **Momentanwert:** Wasserverbrauch aktuell ist ein Durchfluss, keine Verbrauchsmenge. Ein einzelner Impuls genügt nicht für eine genaue Rate. Vor der ersten gültigen Rate kann die Anzeige unbekannt sein; nach dem Timeout wird sie null.
- **Periodenwerte:** Tag, Monat, Jahr und Vertragszeitraum sind bereits aggregierte Werte, die auch manuell korrigiert werden. Sie bekommen bewusst keine `total_increasing`-Statistik. Bei sinkender Kalibrierung würde HA andernfalls einen Reset und zusätzlichen Verbrauch vermuten. Vergangene Perioden, Kosten, Salden und Prognosen sind ebenfalls keine fortlaufenden Summenzähler. Sie sind normale Sensoren; für eine langfristige Verbrauchsstatistik verwende den Gesamtzähler.
- **Preis und Kosten:** EUR ist ein Geldbetrag; EUR/m³, EUR/kWh und EUR/Monat sind Preise bzw. monatliche Sätze und keine Geräteklasse `monetary`. Positive Abrechnungssalden bedeuten rechnerische Nachzahlung, negative Guthaben. Ein empfohlener Abschlag ist der Betrag je geplanter Zahlung (nicht zwingend zwölf Zahlungen).
- **Einstellwerte** sind `number`, das Datum ist derzeit `text`, Warnungen sind `binary_sensor`, Zeitstempel und Versionsangaben sind `text_sensor`, Neustart ist `button`. Ein Datumsauswahlfeld wäre intuitiver, würde aber die bisherige Text-Entität ersetzen und gespeicherte Vertragsdaten migrieren müssen.
- **Online** zeigt API-Verbindung, **Heartbeat** ist ein Zeitstempel und setzt eine gültige Uhrzeit voraus. Die Anzeige des letzten Impulses ist der letzte **zeitlich zuordenbare** Impuls. Bei einer zwischenzeitlich fehlenden Uhrzeit wird der letzte bekannte Zeitstempel beibehalten. Warnungen sind keine Sicherheitseinrichtung.

## Alle Entitäten

`–` = keine Geräte-/Zustandsklasse bzw. keine Einheit; das ist bei Texten, Prognosen und benutzerdefinierten Einheiten häufig beabsichtigt. `config` und `diagnostic` ordnen die Entität in der Geräteansicht ein; ohne Kategorie erscheint sie als regulärer Sensor.

| Entität (Name in Firmware) | HA-Typ | Einheit | Geräteklasse | Zustandsklasse | Kategorie |
|---|---|---|---|---|---|
| Wasserzählerstand | sensor | m³ | water | total_increasing | – |
| Wasserverbrauch aktuell | sensor | L/min | volume_flow_rate | measurement | – |
| Wasserverbrauch heute | sensor | m³ | water | – | – |
| Wasserverbrauch Monat | sensor | m³ | water | – | – |
| Wasserverbrauch Jahr | sensor | m³ | water | – | – |
| Wasserverbrauch gestern | sensor | m³ | water | – | – |
| Wasserverbrauch Vormonat | sensor | m³ | water | – | – |
| Wasserkosten heute | sensor | EUR | monetary | – | – |
| Wasserkosten Monat | sensor | EUR | monetary | – | – |
| Wasserkosten Jahr | sensor | EUR | monetary | – | – |
| Wasser Abschlag verbleibend | sensor | EUR | monetary | – | – |
| Wasser Gesamtpreis pro m³ | sensor | EUR/m³ | – | measurement | – |
| Wasser Abschlag ausgeschöpft | sensor | % | – | – | – |
| Wasser erkannte Impulse | sensor | Impulse | – | total_increasing | diagnostic |
| Wasser ohne gültige Uhrzeit erfasst | sensor | m³ | water | total_increasing | diagnostic |
| Wasser Dauerverbrauch | sensor | min | duration | measurement | – |
| Wasser Impulswert | sensor | L/Impuls | – | – | diagnostic |
| Wasser Tagesdurchschnitt 7 Tage | sensor | m³/d | – | – | – |
| Wasser Tagesdurchschnitt 30 Tage | sensor | m³/d | – | – | – |
| Wasser erfasste Tage 7 Tage | sensor | d | – | – | diagnostic |
| Wasser erfasste Tage 30 Tage | sensor | d | – | – | diagnostic |
| Wasserkosten Vormonat | sensor | EUR | monetary | – | – |
| Wasserverbrauch Abrechnungszeitraum | sensor | m³ | water | – | – |
| Wasserkosten Abrechnungszeitraum | sensor | EUR | monetary | – | – |
| Wasser geleistete Abschläge | sensor | EUR | monetary | – | – |
| Wasser geplante Jahresabschläge | sensor | EUR | monetary | – | – |
| Wasser erwartete Abschlagssumme | sensor | EUR | monetary | – | – |
| Wasser aktueller Abrechnungssaldo | sensor | EUR | monetary | – | – |
| Wasser Jahresverbrauch Prognose | sensor | m³ | water | – | – |
| Wasser Jahreskosten Prognose | sensor | EUR | monetary | – | – |
| Wasser Nachzahlung Prognose | sensor | EUR | monetary | – | – |
| Wasser empfohlener Abschlag | sensor | EUR | monetary | – | – |
| Wasser Abrechnungszeitraum Fortschritt | sensor | % | – | – | – |
| Wasser WLAN Signal | sensor | dBm | signal_strength | measurement | diagnostic |
| Wasser Betriebszeit | sensor | s | duration | total_increasing | diagnostic |
| Wasserzählerstand einstellen | number | m³ | water | – | config |
| Wasser Tagesverbrauch einstellen | number | m³ | water | – | config |
| Wasser Monatsverbrauch einstellen | number | m³ | water | – | config |
| Wasser Jahresverbrauch einstellen | number | m³ | water | – | config |
| Wasser Trinkwasserpreis | number | EUR/m³ | – | – | config |
| Wasser Abwasserpreis | number | EUR/m³ | – | – | config |
| Wasser Grundpreis pro Monat | number | EUR/Monat | – | – | config |
| Wasser Abschlag pro Monat | number | EUR/Monat | – | – | config |
| Wasser Abschlag Warnschwelle | number | % | – | – | config |
| Wasser Tageslimit | number | m³ | water | – | config |
| Wasser Durchfluss Warnschwelle | number | L/min | volume_flow_rate | – | config |
| Wasser Dauerverbrauch Warnschwelle | number | min | duration | – | config |
| Wasser maximale Pause für Dauerverbrauch | number | s | duration | – | config |
| Wasser WLAN Warnschwelle | number | dBm | signal_strength | – | config |
| Wasser Zählerstand Abrechnungsbeginn | number | m³ | water | – | config |
| Wasser Abschläge pro Abrechnungsjahr | number | Anzahl | – | – | config |
| Wasser Anzahl bereits gezahlter Abschläge | number | Anzahl | – | – | config |
| Wasser bisher gezahlte Abschläge einstellen | number | EUR | monetary | – | config |
| Wasser Referenz Jahresverbrauch | number | m³ | water | – | config |
| Wasser Prognose Nachzahlung Alarmschwelle | number | EUR | monetary | – | config |
| Wasser Meldeintervall | number | s | duration | – | config |
| Wasser Durchfluss Timeout | number | s | duration | – | config |
| Online | binary_sensor | – | connectivity | – | diagnostic |
| Wasser Uhrzeit synchron | binary_sensor | – | – | – | diagnostic |
| Wasser WLAN schwach | binary_sensor | – | problem | – | – |
| Wasser hoher Tagesverbrauch | binary_sensor | – | problem | – | – |
| Wasser hoher Durchfluss | binary_sensor | – | problem | – | – |
| Wasser Dauerverbrauch auffällig | binary_sensor | – | problem | – | – |
| Wasser Abschlag fast erreicht | binary_sensor | – | problem | – | – |
| Wasser Abschlag überschritten | binary_sensor | – | problem | – | – |
| Wasser Abrechnung konfiguriert | binary_sensor | – | – | – | diagnostic |
| Wasser Prognose aus Messwerten | binary_sensor | – | – | – | diagnostic |
| Wasser Nachzahlung erwartet | binary_sensor | – | problem | – | – |
| Heartbeat | sensor | – | timestamp | – | diagnostic |
| Wasser letzter Impuls | sensor | – | timestamp | – | diagnostic |
| Wasser Firmware Version | sensor | – | – | – | diagnostic |
| Wasser ESPHome Version | sensor | – | – | – | diagnostic |
| Wasser IP-Adresse | sensor | – | – | – | diagnostic |
| Wasser WLAN Name | sensor | – | – | – | diagnostic |
| Wasser Abrechnungsbeginn Datum | date | – | – | – | config |
| Wasser Tarif konfiguriert | switch | – | – | – | config |
| Wasser Neustart | button | – | – | – | diagnostic |

## Optionale Home-Assistant-Entitäten

Diese Entitäten entstehen erst nach Installation des Watchdog-Pakets; sie sind unabhängig von der ESPHome-Firmware.

| Name | HA-Typ | Einheit / Klasse | Zweck |
|---|---|---|---|
| Wasser Watchdog Heartbeat Entität | input_text | Entity-ID | Verweis auf tatsächlichen Heartbeat-Sensor |
| Wasser Watchdog Offline Schwelle | input_number | s | Ausfallzeit, mindestens 60 Sekunden |
| Wasser Watchdog Letzter Kontakt | sensor | timestamp | Letzter bekannter Zeitstempel |
| Wasser Watchdog Sekunden seit Kontakt | sensor | s / duration | Zeit seit dem letzten gültigen Zeitstempel |
| Wasser Watchdog Offline | binary_sensor | problem | Veralteter oder fehlender Heartbeat bei gesetztem Verweis |

## Verständliche Anzeigenamen ohne Identitätswechsel

ESPHome nutzt den Namen für die Entitätsidentität; eine firmwareseitige Umbenennung kann neue HA-Entitäten erzeugen und bei gespeicherten Komponenten die Zuordnung beeinflussen. Die bisherigen Namen bleiben deshalb erhalten. Bei Bedarf ändere in Home Assistant nur den **Anzeigenamen**, nicht die Entitäts-ID. Empfehlenswerte Präzisierungen:

| Bisher | Vorschlag |
|---|---|
| Wasserverbrauch aktuell | Wasserdurchfluss aktuell |
| Heartbeat | Letzter Lebenszeichen-Zeitstempel |
| Wasser erwartete Abschlagssumme | Wasser erwartete Abschlagssumme im Abrechnungsjahr |
| Wasser Nachzahlung Prognose | Wasser prognostizierter Abrechnungssaldo |
| Wasser empfohlener Abschlag | Wasser empfohlener Betrag je Abschlagszahlung |
| Wasser Abschlag pro Monat | Wasser vereinbarter Abschlagsbetrag je Zahlung |
| Wasserverbrauch Monat | Wasserverbrauch diesen Monat |
| Wasserverbrauch Jahr | Wasserverbrauch dieses Jahr |
| Wasserkosten Monat | Wasserkosten diesen Monat |
| Wasserkosten Jahr | Wasserkosten dieses Jahr |
| Wasser Gesamtpreis pro m³ | Wasser variabler Trink- und Abwasserpreis pro m³ |
| Wasser Dauerverbrauch | Wasser Dauer laufender Impulsserie |
| Wasser letzter Impuls | Wasser letzter zeitlich zuordenbarer Impuls |

## Gemeinsame Berechnungsregeln und Migration

- Der Tarif-Schalter steuert geschätzte Kosten, Preis pro m³ und kostenbezogene Warnungen. Verbrauch und manuell gepflegte Zahlungen bleiben davon unabhängig.
- Tages-, Monats- und Jahresgrundkosten werden anteilig berechnet; der Vormonat enthält den vollen Grundpreis. Der Vertragszeitraum verwendet weiterhin den zeitanteiligen Jahresgrundpreis.
- Nicht zuordenbare Impulse bleiben im absoluten Zähler und einem kumulativen Diagnosewert erhalten, nicht in Kalenderperioden.
- Das neue Datumsauswahlfeld benutzt den ursprünglichen, intern gespeicherten Textwert weiter. Vorhandene Installationen müssen nach OTA den Wert kontrollieren; das HA-Entitätsformat ändert sich von `text` zu `date`.
- Die Impulsgröße bleibt eine Installationskonstante. Zählerstand und Periodenkalibrierung dürfen nicht ohne passende Datenmigration auf eine andere Impulsgröße umgestellt werden.

Für die Anwendung der empfohlenen Anzeigenamen siehe [Anzeigenamen in Home Assistant](anzeigenamen.md).

## Technischer Review

Die bisherigen YAML-IDs und gespeicherten Werte bleiben erhalten. Nur die alte Abrechnungsbeginn-Textentität wird intern und durch das neue Datumsauswahlfeld ersetzt. Die übrigen Entitätsidentitäten bleiben unverändert. Bestehende Dashboards nach OTA überprüfen. Die Tabellen wurden mit der YAML und den HA-Geräteklassendefinitionen abgeglichen. Die Firmware wird über die GitHub-CI validiert und kompiliert. Die OTA-Migration, Datumsauswahl und neuen Tarifregeln müssen am echten Gerät und in HA noch praktisch überprüft werden.

Referenzen: [HA Sensor device/state classes](https://developers.home-assistant.io/docs/core/entity/sensor/), [HA Number device classes](https://developers.home-assistant.io/docs/core/entity/number/), [ESPHome Text Sensor](https://esphome.io/components/text_sensor/).
