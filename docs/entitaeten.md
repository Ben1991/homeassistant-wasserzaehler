# Entitäten – Wasserzähler

Die Tabelle dokumentiert alle von der ESPHome-Konfiguration veröffentlichten Entitäten und die separat installierbaren HA-Watchdog-Helfer. Interne Rohimpulszähler und Variablen werden absichtlich nicht als eigene HA-Entität angeboten. Standardwerte und Einheiten stammen aus der YAML; WLAN-Signal und Betriebszeit bekommen ihre Metadaten vom ESPHome-Plattformstandard.

## Was gehört ins Dashboard?

- **Gesamtzähler:** Wasserzählerstand, m³, Geräteklasse `water`, Zustandsklasse `total_increasing`. Nur diesen fortlaufenden Volumenzähler für den Wasserverbrauch im Energiedashboard auswählen. Nach manueller Korrektur ggf. HA-Statistiken prüfen.
- **Momentanwert:** Wasserdurchfluss aktuell ist ein Durchfluss, keine Verbrauchsmenge. Ein einzelner Impuls genügt nicht für eine genaue Rate. Vor der ersten gültigen Rate kann die Anzeige unbekannt sein; nach dem Timeout wird sie null.
- **Periodenwerte:** Tag, Monat, Jahr und Vertragszeitraum sind bereits aggregierte Werte, die auch manuell korrigiert werden. Sie bekommen bewusst keine `total_increasing`-Statistik. Bei sinkender Kalibrierung würde HA andernfalls einen Reset und zusätzlichen Verbrauch vermuten. Vergangene Perioden, Kosten, Salden und Prognosen sind ebenfalls keine fortlaufenden Summenzähler. Sie sind normale Sensoren; für eine langfristige Verbrauchsstatistik verwende den Gesamtzähler.
- **Preis und Kosten:** EUR ist ein Geldbetrag; EUR/m³ und EUR/Monat sind Preise bzw. monatliche Sätze und keine Geräteklasse `monetary`. Positive Abrechnungssalden bedeuten rechnerische Nachzahlung, negative Guthaben. Ein empfohlener Abschlag ist der Betrag je geplanter Zahlung (nicht zwingend zwölf Zahlungen).
- **Einstellwerte** sind `number`, das Abrechnungsdatum ist eine `date`-Entity (der gespeicherte Altwert bleibt intern als Text erhalten), Warnungen sind `binary_sensor`, Zeitstempel und Versionsangaben sind `text_sensor`, Neustart ist `button`.
- **Online** zeigt API-Verbindung, **Letztes Lebenszeichen** ist ein Zeitstempel und setzt eine gültige Uhrzeit voraus. Die Anzeige des letzten Impulses ist der letzte **zeitlich zuordenbare** Impuls. Bei einer zwischenzeitlich fehlenden Uhrzeit wird der letzte bekannte Zeitstempel beibehalten. Warnungen sind keine Sicherheitseinrichtung.

## Alle Entitäten

`–` = keine Geräte-/Zustandsklasse bzw. keine Einheit; das ist bei Texten, Prognosen und benutzerdefinierten Einheiten häufig beabsichtigt. `config` und `diagnostic` ordnen die Entität in der Geräteansicht ein; ohne Kategorie erscheint sie als regulärer Sensor.

| Entität (Name in Firmware) | HA-Typ | Einheit | Geräteklasse | Zustandsklasse | Kategorie |
|---|---|---|---|---|---|
| Wasserzählerstand | sensor | m³ | water | total_increasing | – |
| Wasserdurchfluss aktuell | sensor | L/min | volume_flow_rate | measurement | – |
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
| Dauer des laufenden Wasserverbrauchs | sensor | min | duration | measurement | diagnostic |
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
| Voraussichtlicher Wasser-Jahresverbrauch | sensor | m³ | water | – | – |
| Wasser Jahreskosten Prognose | sensor | EUR | monetary | – | – |
| Voraussichtlicher Wasser-Abrechnungssaldo | sensor | EUR | monetary | – | – |
| Empfohlener Betrag je Wasser-Abschlagszahlung | sensor | EUR | monetary | – | – |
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
| Letztes Lebenszeichen | sensor | – | timestamp | – | diagnostic |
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
| Wasser Watchdog Heartbeat Entität | input_text | Entity-ID | Verweis auf tatsächlichen Sensor Letztes Lebenszeichen |
| Wasser Watchdog Offline Schwelle | input_number | s | Ausfallzeit, mindestens 60 Sekunden |
| Wasser Watchdog Letzter Kontakt | sensor | timestamp | Letzter bekannter Zeitstempel |
| Wasser Watchdog Sekunden seit Kontakt | sensor | s / duration | Zeit seit dem letzten gültigen Zeitstempel |
| Wasser Watchdog Offline | binary_sensor | problem | Veralteter oder fehlender Heartbeat bei gesetztem Verweis |

## Geänderte Sensorbezeichnungen

Die folgenden Sensoren wurden in der Firmware umbenannt. Die internen YAML-IDs sind unverändert; Home Assistant kann aber neue Entitäten anlegen. Weitere Hinweise zu alten HA-Entitäten und Verweisen: [Namensmigration](anzeigenamen.md).

| Bisher | Neuer Name |
|---|---|
| Wasserverbrauch aktuell | Wasserdurchfluss aktuell |
| Heartbeat | Letztes Lebenszeichen |
| Wasser Dauerverbrauch | Dauer des laufenden Wasserverbrauchs |
| Wasser Jahresverbrauch Prognose | Voraussichtlicher Wasser-Jahresverbrauch |
| Wasser Nachzahlung Prognose | Voraussichtlicher Wasser-Abrechnungssaldo |
| Wasser empfohlener Abschlag | Empfohlener Betrag je Wasser-Abschlagszahlung |

## Gemeinsame Berechnungsregeln und Migration

- Der Tarif-Schalter steuert geschätzte Kosten, Preis pro m³ und kostenbezogene Warnungen. Verbrauch und manuell gepflegte Zahlungen bleiben davon unabhängig.
- Tages-, Monats- und Jahresgrundkosten werden anteilig berechnet; der Vormonat enthält den vollen Grundpreis. Der Vertragszeitraum verwendet weiterhin den zeitanteiligen Jahresgrundpreis.
- Nicht zuordenbare Impulse bleiben im absoluten Zähler und einem kumulativen Diagnosewert erhalten, nicht in Kalenderperioden.
- Das neue Datumsauswahlfeld benutzt den ursprünglichen, intern gespeicherten Textwert weiter. Vorhandene Installationen müssen nach OTA den Wert kontrollieren; das HA-Entitätsformat ändert sich von `text` zu `date`.
- Die Impulsgröße bleibt eine Installationskonstante. Zählerstand und Periodenkalibrierung dürfen nicht ohne passende Datenmigration auf eine andere Impulsgröße umgestellt werden.

Für die Migration der neuen Sensornamen siehe [Anzeigenamen in Home Assistant](anzeigenamen.md).

## Technischer Review

Die bisherigen YAML-IDs und gespeicherten Werte bleiben erhalten. Nur die alte Abrechnungsbeginn-Textentität wird intern und durch das neue Datumsauswahlfeld ersetzt. Zusätzlich ändern sich die genannten Sensornamen und damit möglicherweise die HA-Entitätsidentitäten; alle übrigen bleiben unverändert. Bestehende Dashboards nach OTA überprüfen. Die Tabellen wurden mit der YAML und den HA-Geräteklassendefinitionen abgeglichen. Die Firmware wird über die GitHub-CI validiert und kompiliert. Die OTA-Migration, Datumsauswahl und neuen Tarifregeln müssen am echten Gerät und in HA noch praktisch überprüft werden.

Referenzen: [HA Sensor device/state classes](https://developers.home-assistant.io/docs/core/entity/sensor/), [HA Number device classes](https://developers.home-assistant.io/docs/core/entity/number/), [ESPHome Text Sensor](https://esphome.io/components/text_sensor/).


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
| Dauer des laufenden Wasserverbrauchs | Diagnosesensor für die Zeitspanne des aktuellen Verbrauchsereignisses. Die konfigurierbare maximale Impulspause entscheidet, ob ein Ereignis fortbesteht. |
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
| Wasser aktueller Abrechnungssaldo | Geschätzte Vertragskosten minus bisher geleistete Abschläge. Ein positiver Wert zeigt, um wie viel die bisherigen Kosten die Zahlungen übersteigen. Für die Jahresprognose siehe „Voraussichtlicher Wasser-Abrechnungssaldo“. |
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
| Wasser Tageslimit | „Wasser hoher Tagesverbrauch“ wird aktiv, wenn die Tagesmenge diesen Wert in m³ überschreitet. |
| Wasser Durchfluss Warnschwelle | Durchfluss in L/min für „Wasser hoher Durchfluss“. |
| Wasser Dauerverbrauch Warnschwelle | Mindestdauer in Minuten für „Wasser Dauerverbrauch auffällig“. |
| Wasser maximale Pause für Dauerverbrauch | Sobald die Pause diese Dauer erreicht, endet der laufende Verbrauchsvorgang. |
| Wasser WLAN Warnschwelle | Mindestpegel in dBm für die WLAN-Warnung. |
| Wasser Meldeintervall | Sekunden zwischen ESPHome-Berichten. Kleinere Intervalle führen zu häufigeren Aktualisierungen. |
| Wasser Durchfluss Timeout | Zeit ohne Impulse, nach der momentaner Durchfluss als null gemeldet wird. |



### Konkrete Grenzen und Startwerte der Zahleneingaben

Diese Daten sind aus dem aktuellen YAML übernommen. `Wiederherstellung = ja` bedeutet, dass der zuletzt gespeicherte Wert nach Neustart zurückgeladen wird. Kalibrierfelder ohne expliziten Startwert zeigen den aus der Firmware gespeicherten Messstand. Die Kalibrierfelder verwenden die in der Tabelle angegebene feste Schrittweite von 0,001 m³.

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
| Wasser hoher Durchfluss | Wird aktiv, wenn der Durchfluss die positive Warnschwelle überschreitet. |
| Wasser Dauerverbrauch auffällig | Wird aktiv, sobald die laufende Verbrauchsdauer die positive Warnschwelle erreicht. |
| Wasser Abschlag fast erreicht | Vorwarnung anhand „Wasser Abschlag Warnschwelle“ und verbrauchtem monatlichem Abschlag. |
| Wasser Abschlag überschritten | Zeigt an, dass geschätzte Kosten den monatlichen Abschlag übersteigen. |
| Wasser Abrechnung konfiguriert | Diagnose, ob Vertragsbeginn und benötigte Werte für die Abrechnungsprognose gesetzt sind. |
| Wasser Prognose aus Messwerten | Wird nach 30 vergangenen Tagen im gültigen Abrechnungszeitraum aktiv. Zuvor ist ein positiver Referenzverbrauch erforderlich. |
| Wasser Nachzahlung erwartet | Wird bei aktivem Tarif und positivem Abschlag ausgelöst, wenn der prognostizierte Saldo die positive Warnschwelle überschreitet. |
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
