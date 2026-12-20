# Haftungshinweise und Disclaimer

## Zweck und Grenzen

Dieses Projekt stellt Software, Schaltpläne und eine Anleitung für einen selbst aufgebauten Verbrauchsleser bereit. Es dient der privaten Verbrauchsbeobachtung und ist weder ein geeichtes Abrechnungsgerät noch eine Sicherheitseinrichtung. Messwerte, Kostenprognosen und Warnungen können falsch, verzögert oder unvollständig sein, etwa bei einer falschen Kalibrierung, Stromausfall, Netzwerkproblemen oder Softwarefehlern. Prüfe den tatsächlichen Zählerstand regelmäßig.

Die Dokumentation ersetzt keine individuelle Beratung oder Prüfung durch qualifiziertes Fachpersonal. Die Eignung des konkreten Aufbaus, der Bauteile und des Montageorts muss vor der Inbetriebnahme geprüft werden. Angaben zu getesteten Varianten sind keine Freigabe für andere Varianten. Verwende nur geeignete, unbeschädigte Komponenten und sicher getrennte Kleinspannungsnetzteile. Führe keine Arbeiten an Netzspannung durch.

## Gewährleistung und Haftung

Es wird keine freiwillige Garantie für Fehlerfreiheit, Vollständigkeit, Verfügbarkeit, Eignung oder Sicherheit übernommen. Für die bereitgestellte Software gelten die Gewährleistungs- und Haftungsregelungen der [Lizenz](LICENSE), insbesondere deren Abschnitte 15–17, jeweils nur soweit gesetzlich zulässig.

Unberührt bleiben insbesondere die Haftung für Vorsatz und grobe Fahrlässigkeit, für Schäden aus der Verletzung von Leben, Körper oder Gesundheit, die zwingende Produkthaftung sowie sonstige gesetzlich nicht ausschließbare Ansprüche. Gesetzliche Gewährleistungsrechte beim Kauf von Hardware oder Bausätzen bleiben bestehen. Diese Hinweise ersetzen keine gesetzlichen Hersteller-, Händler-, Informations- oder Produktsicherheitspflichten und stellen keine Konformitäts- oder Sicherheitsfreigabe dar.

## Besonderheiten beim Wasserzähler

- Die neue PC817-Schaltung ist rechnerisch und anhand von Datenblättern geprüft, aber noch nicht am konkreten Aufbau praktisch freigegeben. Die alte direkte Sensorverdrahtung nicht verwenden. 12 V dürfen niemals an einen ESP32-GPIO gelangen.
- Montage nur außen, ohne Eingriff in Zählwerk, Plomben oder Wasserleitung und unter Beachtung der Vorgaben des Versorgers bzw. Messstellenbetreibers. Elektronik trocken und geschützt betreiben.
- Verbrauchs- und Leckagehinweise ersetzen keine verlässliche Leckwarnanlage, keinen Wasserschutz und keine automatische Sicherheitsabschaltung.
- Vor Dauerbetrieb die [Hardwareprüfung](docs/hardware-pruefung.md) und die [Messanleitung](docs/messanleitung.md) abarbeiten; bei Abweichungen sofort ausschalten.
