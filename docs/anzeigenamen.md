# Verständliche Anzeigenamen in Home Assistant

Die Firmware-Namen bleiben unverändert, weil ESPHome sie zur Identität und teilweise zur Speicherung von Einstellungen nutzt. Eine Umbenennung in der Firmware könnte neue Entitäten erzeugen. Stattdessen kannst du den Anzeigenamen in Home Assistant ändern, ohne die Entitäts-ID zu ändern. Damit bleiben Automatisierungen, Dashboard-Verweise und Verlaufsdaten erhalten.

## Empfohlen: direkt in Home Assistant

1. Öffne **Einstellungen → Geräte & Dienste → Geräte → Wasserzähler**.
2. Wähle die jeweilige Entität und öffne das Zahnrad. Ändere nur das Feld **Name**, nicht die Entitäts-ID.
3. Wiederhole dies für die folgenden Entitäten. HA kann den Gerätenamen automatisch davor anzeigen.

| Bisher | Neuer Anzeigename |
|---|---|
| Wasserverbrauch aktuell | Wasserdurchfluss aktuell |
| Heartbeat | Letztes Lebenszeichen |
| Wasser Dauerverbrauch | Dauer des laufenden Wasserverbrauchs |
| Wasser Jahresverbrauch Prognose | Voraussichtlicher Wasser-Jahresverbrauch |
| Wasser Nachzahlung Prognose | Voraussichtlicher Wasser-Abrechnungssaldo |
| Wasser empfohlener Abschlag | Empfohlener Betrag je Wasser-Abschlagszahlung |

## Alternative für YAML-Nutzer

Die Datei [customize.example.yaml](../homeassistant/customize.example.yaml) enthält die gleiche Zuordnung als Vorlage für Home Assistant. Die tatsächlichen IDs unterscheiden sich je nach Gerätename und Einrichtung: Kopiere sie einzeln aus den Entitätseinstellungen, ersetze alle Beispiel-IDs und ergänze die Zuordnung in deiner bereits vorhandenen `customize.yaml`. Wenn du keine solche Datei nutzt, verlinke sie unter dem vorhandenen `homeassistant:`-Block mit `customize: !include customize.yaml`.

Prüfe die HA-Konfiguration und lade die Anpassungen neu. Diese Variante setzt das Attribut `friendly_name`; der im Entitätsregister gesetzte Name kann in einzelnen Ansichten Vorrang haben. Die direkte Umbenennung über die Geräteansicht ist daher die zuverlässigere Variante. Die Vorlage ist optional und wird nicht automatisch installiert.

Für das Abrechnungsdatum gilt eine Ausnahme: Die alte `text`-Entität wird durch eine neue echte `date`-Entität ersetzt. Bestehende Automationen für die Eingabe des Datums müssen auf die neue Entität umgestellt werden.
