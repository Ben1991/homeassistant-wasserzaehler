# AGENTS.md

Dieses Repository enthält die ESPHome-Firmware für einen lokalen Wasserzählerleser. Die maßgebliche Konfiguration ist `wasserzaehler.yaml`. Die README dient Anwendern; `docs/weitere-einstellungen.md` erläutert Entitäten und Berechnungen. Optionale HA-Erweiterungen liegen unter `homeassistant/`.

- Verstehe vor einer Änderung die vorhandenen IDs, Kalibrierung und persistierten Impulszähler. Der Impulsfaktor ist eine Installationskonstante; ändere ihn nicht ohne passende Datenmigration.
- Trenne absolute Zählerkorrekturen von gemessenem Verbrauch. Verwende eindeutige Einheiten (L/Impuls, L/min, m³, EUR/m³ und EUR/Monat). Trinkwasser- und Abwasserpreise bleiben getrennt. Jahreskosten sind Schätzungen, keine Abrechnung.
- Berücksichtige Neustart, Stromausfall, fehlende Uhrzeit, Schaltjahr, Monats-/Jahreswechsel, Nullverbrauch und separate Abschlagszahlungen. Heartbeat und Diagnose müssen auch ohne Durchfluss funktionieren.
- Keine Eingriffe in Zählwerke, Plomben oder Wasserleitungen. 12-V-Sensorsignale dürfen nicht direkt an GPIOs angeschlossen werden. PC817-Schaltung, Pinbelegung und Widerstandswerte in README, Grafik und Hardwareprüfliste konsistent halten. Hardwarefreigabe erst nach Messung am konkreten Aufbau. Warnungen sind keine Sicherheitseinrichtung.
- Veröffentliche niemals echte Secrets, IP-Adressen, private Rechnungen oder individuelle Firmware-Binaries. Nutze fiktive Zugangsdaten in der CI.
- Verändere nur die nötigen Dateien. Bewahre die Lizenz und CLA. Behaupte keine bestandenen Hardwaretests, die nicht durchgeführt wurden.
- Prüfe YAML, ESPHome-Konfiguration und Kompilierung mit der Version aus requirements.txt. Die CI compiliert ohne Upload. Bei Änderungen der Logik prüfe repräsentative Berechnungen und dokumentiere die Testgrenzen.
- Erkläre neue Entitäten und Änderungen in verständlichem Deutsch. Halte die README und die Hinweise für Updates aktuell.

## Auffindbarkeit und Projektübersicht

Halte `llms.txt`, den englischen Kurzüberblick und die FAQ der README bei Änderungen an Funktionen, Kompatibilität, Hardwarefreigabe oder Lizenz konsistent. Die Übersicht dient der Orientierung, nicht als Ersatz für die Firmware, die vollständige Anleitung oder die Sicherheitsprüfung. Verwende natürliche Suchbegriffe und unterscheide bestätigte Tests von Annahmen.

Die ursprüngliche interne Textkomponente für den Abrechnungsbeginn ist der persistente Speicher der Datumsentität: Name, ID, Restore-Einstellung und Datentyp nicht ändern. Kein automatisches Aktivieren eines unbekannten Tarifs. Unzuordenbare Impulse nicht auf Kalenderperioden verteilen. Grundkosten in beiden Projekten zeitanteilig berechnen. Die in docs/anzeigenamen.md dokumentierten Sensorumbenennungen wurden ausdrücklich freigegeben. Keine weiteren Entitätsnamen ohne dokumentierte Migrationsentscheidung ändern.
