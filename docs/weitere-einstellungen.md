# Weitere Einstellungen

Die vollständige [Entitätenübersicht](entitaeten.md) erklärt Typen, Einheiten, Zustandsklassen, Diagnose und sinnvolle Anzeigenamen. Prüfe bei einem Update die [geänderten Sensornamen](anzeigenamen.md).

## Verbrauch, Kosten und Jahresabrechnung

Ein akzeptierter Impuls entspricht der konfigurierten Literzahl. Der Durchfluss in L/min wird aus der Zeit zwischen Impulsen ermittelt. Ein einzelner Impuls genügt nicht für eine genaue Rate. Nach dem einstellbaren Durchfluss-Timeout wird die Rate null. Das Messwertintervall ist standardmäßig 5 Sekunden; Heartbeat und Basisdiagnose werden unabhängig davon alle 5 Sekunden veröffentlicht.

Der absolute Zählerstand und die historischen Zähler für Tag, Monat und Jahr sind voneinander unabhängig. Eine Korrektur des absoluten Stands erzeugt keinen zusätzlichen Tagesverbrauch. Die Kalibrierung kann trotzdem eine bereits bestehende HA-Langzeitstatistik beeinflussen. Impulsgröße vor Kalibrierung verifizieren und anschließend nicht ohne Migration ändern. Der ESP puffert Flash-Schreibvorgänge für eine Minute. Bei fehlender gültiger Uhrzeit wird die gemessene Menge im Gesamtzähler und einem separaten Diagnosewert erfasst, statt sie einer unbekannten Kalenderperiode zuzuordnen. Vergleiche bei solchen Ausfällen die Periodenwerte manuell.

Die 7-/30-Tage-Durchschnitte werden in m³/Tag (m³/d) dargestellt und beziehen sich auf abgeschlossene, erfasste Kalendertage; sie können teilweise erfasste Tage enthalten. Die Zahl der verfügbaren Tage wird angezeigt. Fehlende Tage werden nicht als Null eingerechnet.

Preis pro m³ = Trinkwasserpreis + Abwasserpreis. Laufende Periodenkosten = gemessene Menge × Preis + anteiliger Grundpreis. Der Grundpreis wird beim Tag und Monat entsprechend dem bisherigen Kalenderzeitraum berücksichtigt. Der Vormonat enthält den vollen monatlichen Grundpreis. Der Tarif-Schalter muss gesetzt sein; eine nachträgliche Preisänderung berechnet alle dargestellten Periodenkosten neu. Separate Abwasserzähler, Gartenwasserbefreiungen, gestaffelte Tarife, Niederschlagswasser und abweichende Abrechnungsregeln sind nicht modelliert. Erfasse geeignete Fixkosten in der monatlichen Grundgebühr.

Die Vertragsabrechnung setzt eine gültige Startangabe (JJJJ-MM-TT) sowie den damaligen Stand voraus. Die Abrechnungsmenge ist die Differenz zum aktuellen Stand, die Jahresfixkosten werden nach Zeitanteil zugerechnet. Die Abrechnungsdauer beträgt ein Jahr; bei Beginn am 29. Februar wird im Folgejahr der 28. Februar verwendet. In den ersten 30 Tagen ab Vertragsbeginn verwendet die Prognose den höheren Wert aus positivem Referenzverbrauch und bisherigem Vertragsverbrauch. Ab 30 verstrichenen Tagen rechnet sie den bisherigen Vertragsverbrauch linear hoch. Sie berücksichtigt weder Saisonalität noch Urlaubs-/Gartenverbrauch; bei Änderungen des Haushalts kann sie abweichen. Bei unbekannter Referenz und weniger als 30 Tagen wird keine Prognose angezeigt.

Die erwartete Abschlagssumme besteht aus aktuell gezahlten Beträgen plus noch offenen Abschlägen zum eingestellten Betrag. Eine manuelle Eingabe ersetzt keine Bankverbindung. Der empfohlene Abschlag verteilt die geschätzten Jahreskosten auf die eingestellte Anzahl Zahlungen. Aktueller Saldo = Abrechnungskosten minus gezahlte Beträge. Prognostizierter Saldo = Jahreskosten minus erwartete Zahlungssumme; positive Beträge bedeuten rechnerische Nachzahlung, negative Guthaben. Aktualisiere bei einer neuen Rechnung Startdatum, Ausgangsstand und geleistete Zahlungen.

## Warnungen und Offline-Erkennung

| Einstellung | Beispiel / Voreinstellung |
|---|---|
| Tagesverbrauchslimit | Mehr als 1 m³ pro Tag |
| Durchfluss-Warnschwelle | Mehr als 30 L/min |
| Dauerverbrauch | Ab 30 Minuten. Eine Pause ab 120 s beendet den Vorgang. |
| WLAN schwach | Unter −80 dBm |
| Abschlag fast erreicht | Ab 80 % des Monatsabschlags |
| Nachzahlungsprognose | mehr als 50 EUR |

Setze die Verbrauchswarnschwellen passend zu eurem Haushalt. 0 deaktiviert die jeweilige Verbrauchs-/Nachzahlungswarnung (nicht WLAN); auch die Abschlag-Vorwarnung kann mit 0 deaktiviert werden. Dauerverbrauch ist ein Hinweis auf wiederkehrende Impulse, kein verlässlicher Leckdetektor. Besonders langsam tropfende Entnahmestellen können unerkannt bleiben. Ein Offline-Gerät kann selbst keine Warnung senden.

Für den separaten HA-Watchdog kopiere `homeassistant/packages/wasserzaehler_watchdog.yaml` in den HA-Paketordner (Pakete müssen in deiner HA-Konfiguration eingebunden sein). Prüfe die Konfiguration, lade die betroffenen Integrationen neu oder starte HA neu. Setze die Helfer-Entität **Wasser Watchdog Heartbeat Entität** auf die tatsächliche Entity-ID des Sensors „Letztes Lebenszeichen“ (aus Entwicklerwerkzeuge → Zustände). Die Offline-Schwelle ist als Helfer ab 60 s einstellbar. Der Watchdog merkt sich den zuletzt bekannten Zeitstempel und meldet veraltete oder fehlende Heartbeats. Wenn auch HA ausfällt, sind Warnungen nicht möglich.

Kopiere `homeassistant/blueprints/automation/wasserzaehler_alarm_blueprint.yaml` in deinen HA-Blueprint-Ordner. Erstelle eine Automatisierung aus der Vorlage. Wähle die gewünschten Warn-Binärsensoren einschließlich des Watchdogs und den Benachrichtigungsdienst deines Handys. Teste die Benachrichtigung zunächst kontrolliert.

## Updates und Debugging

`esphome logs wasserzaehler.yaml --device <IP>` zeigt die Logs über WLAN, sofern API und Netzwerk erreichbar sind. Per USB kannst du stattdessen den COM-Port angeben. OTA: `esphome run wasserzaehler.yaml --device <IP>`. Auf Windows mit der bisherigen Installation jeweils `py -3.12 -m` vor `esphome` setzen.

Überprüfe bei jedem Firmware-Update die Impulsgröße, Zählerstand, Kalenderperioden, Preise, Abschläge, Heartbeat und die Warnschwellen. Die standardmäßige Logstufe DEBUG dient der Fehlersuche; sie kann bei Bedarf in der YAML reduziert werden. Bei einem Problem protokolliere Zählertyp, Sensor, Pulsgröße und ESPHome-Version sowie anonymisierte Logs. Niemals echte Zugangsdaten oder Tarifunterlagen öffentlich posten.


### Hinweise zum Update auf den neuen Entwicklungsstand

- **Abrechnungsbeginn Datum** ist jetzt ein echtes Datumsauswahlfeld (Home Assistant ab 2024.4). Der bisherige gespeicherte Textwert wird intern weiterverwendet; ein gültiges Datum erscheint automatisch im neuen Feld. Die frühere Textentität wird nicht mehr von der Firmware angeboten. Prüfe das Datum nach OTA und passe Automationen, die das alte Texteingabefeld verwenden, an die neue `date`-Entität an. Die alte Entität kann in Home Assistant als nicht verfügbar verbleiben. Das Datum darf zwischen 2000 und 2099 liegen; ein ungültiges oder abgelaufenes Datum ergibt keine aktuelle Vertragsabrechnung. Mit Startzählerstand −1 lässt sich die Abrechnung deaktivieren.
- Monatliche und tägliche Grundkosten wachsen entsprechend dem bereits vergangenen Kalenderzeitraum; der Vormonat enthält den vollen Monatsgrundpreis. Budgetwarnungen beziehen sich auf die bisher angefallenen Kosten, nicht auf den gesamten zukünftigen Monatsgrundpreis.
- Impulse ohne sichere Kalenderzuordnung werden nur im Gesamtzähler und im Diagnosewert **Wasser ohne gültige Uhrzeit erfasst** gezählt. Sie werden bei Zeitsynchronisation nicht nachträglich einem Tag zugeschlagen. Der Diagnosewert ist kumulativ, keine zusätzliche Verbrauchsmenge. Prüfe und korrigiere bei Bedarf bekannte Periodenmengen manuell.
- Einige Sensoren erhalten direkt in der Firmware neue Namen und damit gegebenenfalls neue Entitäts-IDs. Andere Einstellungen und Zählerstände bleiben erhalten. Mit der [Übersicht zur Namensmigration](anzeigenamen.md) kannst du vorhandene HA-Verweise auf die neuen Namen umstellen.

