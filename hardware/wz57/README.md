# Wasserzähler auf Lochraster

In diesem Ordner liegen drei Lochrasterpläne für dieselbe Schaltung. Wähle die passende Platine und folge nur den Lochkoordinaten der dazugehörigen Revision. Die Koordinaten sind zwischen den Plänen nicht austauschbar.

| Revision | Lochrasterplatine | Besondere Merkmale | Anleitung |
|---|---|---|---|
| A | 5 × 7 cm, 18 × 24 einzelne Lötaugen | Ursprünglicher Aufbau, Wandler auf isolierter Unterlage | Diese Seite |
| B | 5 × 7 cm, 18 × 24 einzelne Lötaugen | Kürzere Drahtwege, Abstand zwischen getrennten Lötpunkten | [Revision B](Revision-B.md) |
| C | 4 × 6 cm, 14 × 20 einzelne Lötaugen | Mindestens ein freies Loch zwischen unterschiedlichen Lötpunkten; Wandler separat befestigt | [Revision C](Revision-C-4x6.md) |

Alle Varianten benötigen einzeln isolierte, durchkontaktierte Lötaugen im 2,54-mm-Raster. Revision C wurde auf einer realen Platine aufgebaut und am Wasserzähler erfolgreich getestet. Revision A und B sind nicht als praktisch getestet dokumentiert. Das Testergebnis gilt für den konkreten Revision-C-Aufbau und die verwendeten Komponenten. Prüfe Bauteile und Versorgung vor dem Einschalten entsprechend der [Hardwareprüfung](../../docs/hardware-pruefung.md).

[Revision C mit Sensor und externem Wandler ansehen](WZ57-RevC-4x6.svg)
## Revision A auf einer 5 × 7 cm großen Platine

Dieser Abschnitt beschreibt Revision A. Für kürzere Drahtwege nutze [Revision B](Revision-B.md). Für 4 × 6 cm gibt es [Revision C](Revision-C-4x6.md), deren Wandler separat montiert wird. Die KiCad-Platine und der folgende Aufbau gehören zu Revision A.

Nimm aus dem gemischten Lochrasterset die **5 × 7 cm** große Platine. Der ESP32 sitzt oben links, damit du das USB-C-Kabel von oben einstecken kannst. Rechts daneben sitzt der Wandler. Unten kommen die drei Adern des Sensors an. Für diese Variante brauchst du keine Leiterplatte fertigen zu lassen.

[Gesamtbild](WZ57-Loetplan.png) · [Lötanleitung zum Ausdrucken](WZ57-Loetanleitung.pdf) · [Stückliste](Stueckliste.csv) · [Messanleitung](../../docs/messanleitung.md) · [KiCad und Gehäuse](#alternative-mit-gefertigter-leiterplatte)

![Lochraster von oben und von der Lötseite. USB-C bleibt oben. Die gestrichelte Leitung 12 bleibt bis zum bestandenen Signaltest offen.](WZ57-Loetplan.png)

> [!WARNING]
> **Dieser Prototyp hat keine eigene Sicherung.** Das USB-C-Kabel versorgt den ESP32. Dessen 5V-Pin speist den Wandler. Ein Kurzschluss am Sensor kann deshalb auch die 5-V-Leitung auf dem Board überlasten. Die Widerstände verhindern das nicht. Kläre vor dem Einschalten die [Belastbarkeit und den Kurzschlussschutz](../../docs/hardware-pruefung.md#stromversorgung-und-kurzschlussschutz) für deine konkrete Board- und Wandlerversion. Solange das offen ist, lass den Wandler vom Board getrennt. Verwende kein zuvor überhitztes Board. Der Aufbau ist noch nicht praktisch erprobt.

## 1. Erst auflegen und vergleichen

Lege die Platine hochkant vor dich. Du brauchst ein Feld aus **18 Spalten und 24 Reihen** runder Einzellötaugen im Raster 2,54 mm. Zähle ab dem ersten runden Lötauge oben links (A1). Die vier Befestigungslöcher und die länglichen Kontakte am Rand bleiben frei. Markiere A1 auf beiden Seiten. Die Buchstaben A bis R und Zeilen 1 bis 24 gelten für diesen Plan, auch wenn auf der Platine andere Zeichen stehen.

Prüfe an der leeren Platine mit dem Multimeter, dass jedes Lötauge zur Rückseite durchkontaktiert und von seinen Nachbarn getrennt ist. Bei verbundenen Lochreihen oder falschem Raster passt der Plan nicht. Stecke den ESP32 probeweise ein. Die beiden Reihen mit je acht Pins müssen 15,24 mm auseinanderliegen. Prüfe, ob der USB-Stecker Platz hat und der Aufdruck rechts von oben nach unten mit **5V, GND, 3V3, 4** beginnt. Bei Abweichungen hier aufhören.

[Installiere die Firmware](../../README.md#3-firmware-installieren-noch-ohne-sensor) auf dem losen ESP32. Ziehe danach das USB-Kabel ab. Miss R1 bis R3 einzeln und prüfe den Wandler vor dem Einbau allein nach [Stufe A und B](../../docs/messanleitung.md). Wähle die 12-V-Einstellung anhand der Angaben zu deinem Modul und miss die Ausgangsspannung nach. Trenne dann die Prüfquelle vollständig. Ändere die Verdrahtung immer erst, wenn alle Versorgungen abgezogen und die Spannungen abgefallen sind.

## 2. Bauteile einsetzen

[Bestückungsseite vergrößern](Bestueckung.svg)

Löte zuerst die Widerstände ein. Biege die Beine mit etwas Abstand zum Gehäuse auf vier Rasterabstände (10,16 mm). Die Widerstände haben keine Polung. Beim PC817 ist die Richtung entscheidend. Im Vergleich zum [elektrischen Anschlussplan](../../docs/messplan-wasserzaehler.svg) ist er auf dieser Platine um 180° gedreht. **Von oben gesehen sitzt der Punkt unten rechts an N15.**

| Bauteil | Position von oben | Anschluss |
|---|---|---|
| R1, 1,5 kΩ | P11 und P15 | Begrenzt den Strom durch die LED im PC817. |
| R2, 10 kΩ | G10 und G14 | Zieht das Signal bei freiem Sensor auf 3,3 V. |
| R3, 1 kΩ | K17 und K21 | Auf Lochraster bleibt K21 zunächst ohne Draht. Bei der KiCad-Platine bleibt das zweite Bein ganz außerhalb des Lochs. |
| U1, PC817 DIP-4 | 1 an N15, 2 an N14, 3 an K14, 4 an K15 | 1 ist die Anode, 2 die Kathode, 3 der Emitter und 4 der Kollektor. |
| U2, ESP32-C3 Super Mini | B1 bis B8 und H1 bis H8 | H1 ist 5V, H2 GND, H3 3V3 und H4 GPIO4. Die übrigen Pins bleiben ohne Draht. |
| J2, vier Lötpunkte zum GTIWUNG | K7, M7, O7, Q7 | K7 an IN+, M7 an IN−, O7 an OUT−, Q7 an OUT+. |
| J3, drei Adern vom Heschen LJ18A3-8-Z/BX | M22, O22, Q22 | Schwarz an M22, Blau an O22, Braun an Q22. Vergleiche die Farben mit dem Sensoraufdruck. |

Löte zunächst zwei gegenüberliegende Pins des ESP32 an. Prüfe, ob das Board gerade sitzt, und löte dann die übrigen Pins. Halte die Antenne möglichst frei von Metall und Leitungen. Befestige den Wandler oben rechts mit elektrisch isolierender Unterlage. J2 zeigt die Lötpunkte auf der **Trägerplatine**. Verbinde sie über vier kurze isolierte Litzen mit den beschrifteten Anschlüssen deines Wandlers. Deren Reihenfolge am Modul kann abweichen. Sichere das Sensorkabel gegen Zug, bevor du die Adern direkt an J3 lötest. Es sind keine Steckverbinder vorgesehen.

## 3. Die Unterseite verdrahten

[Drahtplan von unten vergrößern](Loetseite.svg)

Drehe die Platine seitlich um, wie eine Buchseite. USB-C bleibt oben, A1 liegt jetzt rechts. **Nur bei Lochraster** lötest du die folgenden isolierten Drähte auf die Unterseite. Löte zunächst 01 bis 11. Die Farben helfen beim Verfolgen der Leitungen. An Kreuzungen bleibt die Isolierung intakt.

| Draht | Von | Nach | Funktion |
|---|---|---|---|
| 01 | H1 | K7 | 5 V vom ESP32 an den Wandler |
| 02 | H2 | M7 | Masse zum Wandlereingang |
| 03 | M7 | K14 | Masse an PC817 Pin 3 |
| 04 | O7 | O22 | Rückleitung zum blauen Sensoranschluss |
| 05 | Q7 | P11 | 12 V an R1 |
| 06 | Q7 | Q22 | 12 V an Braun |
| 07 | P15 | N15 | R1 an PC817 Pin 1 |
| 08 | M22 | N14 | Schwarz an PC817 Pin 2 |
| 09 | H3 | G10 | 3,3 V an R2 |
| 10 | G14 | K15 | R2 an PC817 Pin 4 |
| 11 | K15 | K17 | PC817 Pin 4 an R3 |
| **12** | **H4** | **K21** | **Erst nach den Prüfungen A bis C** |

### Lötpunkte ohne Bauteil verbinden

Für Draht 01 von H1 nach K7 schneidest du ein Stück isolierten Draht passend zu. Entferne an beiden Enden etwa 2 bis 3 mm Isolierung. Bei Jumperkabeln kannst du die Stecker abschneiden. Stecke je ein Ende durch H1 und K7 und verlöte es auf der Unterseite mit dem jeweiligen Lötauge. Dazwischen bleibt die Isolierung am Draht. Bei Kreuzungen müssen sich die blanken Stellen fernbleiben.

Erwärme Draht und Lötauge zusammen und gib etwas Elektroniklot an die Kontaktstelle. Halte den Draht ruhig, bis das Lot fest ist. Kürze überstehende Enden und prüfe mit einer Lupe, ob einzelne Litzen oder Lot das nächste Lötauge berühren. Prüfe bei abgezogenem USB-Kabel den Durchgang zwischen H1 und K7 mit dem Multimeter. Löte die übrigen Verbindungen ebenso.

### Dürfen zwei Drähte in ein Loch?

Zwei dünne Drahtenden können in ein Loch passen, wenn beide ohne Druck hineingehen und sich sauber mit demselben Lötauge verlöten lassen. Bei Litzen müssen alle Einzeldrähte in der Lötstelle bleiben. Für diesen Aufbau ist **ein Draht oder Bauteilbein pro Loch** die bessere Wahl. Stopfe keine zwei Drähte hinein. An einem belegten Loch kannst du den Draht auf der Lötseite an das vorhandene Lötauge anlöten, sofern dort genug Platz bleibt und die Verbindung mechanisch gesichert ist.

M7, Q7 und K15 sind im Plan gemeinsame Lötpunkte. An K15 steckt bereits ein Bein des PC817. Wenn die Drahtenden dort zu eng werden, nutze ein freies Nachbarloch und verbinde dessen Lötauge mit einem kurzen isolierten Draht mit dem vorgesehenen Punkt. Beispielsweise kannst du bei M7 das freie Loch L7, bei Q7 das Loch P7 und bei K15 das Loch J15 nutzen. Die zusätzlichen Drahtbrücken sind im Bild nicht eingezeichnet. Prüfe, dass die Hilfslöcher frei sind und ausschließlich mit dem jeweils vorgesehenen Punkt verbunden sind. Die übrigen Lötaugen sind auf Lochraster einzeln und haben untereinander keine Verbindung.

Arbeite immer bei abgezogener Versorgung. Prüfe nach dem Löten den Durchgang jeder Verbindung und ob benachbarte, getrennt geplante Lötaugen frei von Lötbrücken sind.

## 4. Messen und erst danach GPIO4 verbinden

Die Nummern M1 bis M11 im [Messplan](../../docs/messanleitung.md) bezeichnen Messpunkte. Die Lochkoordinaten bezeichnen dagegen Positionen auf der Platine. **Messpunkt M7 liegt an H3 (3V3). Das Loch M7 ist IN−.**

| Messpunkt | Loch | Messpunkt | Loch |
|---|---|---|---|
| M1 Eingang + | K7 | M2 Eingang − | M7 |
| M3 Ausgang + | Q7 | M4 Ausgang − | O7 |
| M5 Board 5V | H1 | M6 Board GND | H2 |
| M7 Board 3V3 | H3 | M8 PC817 Pin 4 | K15 |
| M9 GPIO4 | H4 | C7 am freien Ende von R3 | K21 auf Lochraster, loses Bein bei KiCad |
| M10 Braun | Q22 | M11 Blau | O22 |

Prüfe stromlos die Leitungen und alle Trennstellen nach A1 bis A22. Kontrolliere zusätzlich, dass H4 weder mit K21 (Lochraster) noch mit dem freien R3-Bein verbunden ist und keine Brücke zu 12 V, 5 V oder 3V3 hat. Zwischen IN− und OUT− kann im Wandler bereits eine Verbindung bestehen. Setze dort keine zusätzliche Brücke. Schwarz darf nur zu PC817 Pin 2 führen.

Verwende für Stufe C ausschließlich eine geeignete strombegrenzte Versorgung über USB-C am ESP32. Schließe weder eine zweite Quelle noch den PC an. Die Messleitungen gehören in COM und V/Ω. Miss Gleichspannung, niemals Strom quer über zwei Versorgungspins. Schalte zum Umsetzen der Messklemmen ab.

| Messung | Schwarze Spitze | Rote Spitze | Prüfbereich |
|---|---|---|---|
| Board und Wandlereingang | H2 bzw. M7 | H1 bzw. K7 | 4,75 bis 5,00 V beim GTIWUNG mit höchstens 5,0 V Eingang, auch beim Einschalten |
| Wandler und Sensor | O7 bzw. O22 | Q7 bzw. Q22 | 11,5 bis 12,5 V, Zielwert 12,0 V |
| Logik | H2 | H3 | 3,15 bis 3,45 V |
| Ohne Metall | H2 | K15 und danach freies R3-Ende | 2,8 V bis höchstens zum Messwert von H3 |
| Mit Metall | H2 | K15 und danach freies R3-Ende | 0 V bis unter 0,5 V |

Wiederhole den Wechsel mit einem Stück Stahl fünfmal. Lass die Pegel beim Ein- und Ausschalten sowie beim Reset mit dem Oszilloskop prüfen. Das Signal muss zwischen GND und der jeweils anliegenden 3V3-Spannung bleiben. Ein Multimeter kann kurze Spitzen übersehen. Bei unklaren Werten, Erwärmung, Geruch oder Neustarts sofort abschalten.

Erst nach bestandener Prüfung A bis C ziehst du USB-C ab, prüfst die Spannungsfreiheit und lötest auf Lochraster **Draht 12 zwischen H4 und K21** ein. Kontrolliere die Lötstelle, bevor du wieder einschaltest. Prüfe in Stufe D H4 gegen H2. Ohne Metall gilt derselbe obere und untere Wert wie zuvor. Mit Metall sind 0 bis einschließlich 0,6 V vorgesehen. Danach folgt der [Impulstest](../../README.md#5-home-assistant-verbinden-und-impulse-testen).

## Alternative mit gefertigter Leiterplatte

![Leiterbahnen der zweilagigen Platine von oben. Rot zeigt die Vorderseite und Blau die Rückseite.](Leiterbahnen.svg)

Die Leiterplatte WZ57 Revision A hat dieselben Bauteilpositionen. Die Kupferbahnen ersetzen **alle zwölf** Drähte. Die vier Litzen zum Wandler und die drei Sensoradern bleiben erforderlich.

**K21 ist hier schon mit GPIO4 verbunden.** Löte R3 zunächst nur an K17 an. Halte das zweite Bein von K21 und allen anderen Kontakten fern und isoliere es. Miss bei C7 direkt an diesem freien Bein. Erst nach bestandener Prüfung und bei Spannungsfreiheit steckst du es in K21 und lötest es fest. Prüfe danach wie oben beschrieben Stufe D.

Öffne [WZ57.kicad_pro](WZ57.kicad_pro) mit dem gesamten Ordner in KiCad 9. [Schaltplan](WZ57.kicad_sch), [Layout](WZ57.kicad_pcb), Symbole und Footprints liegen zusammen. Das [Fertigungspaket](WZ57-Gerber.zip) enthält beide Kupferlagen, Lötstoppmasken, oberen Bestückungsdruck, Kontur und Bohrdaten. Prüfe vor einer Bestellung die Maße deiner Teile und die Bohrungen in der Fertigungsvorschau. Der Entwurf wurde softwareseitig geprüft, aber noch nicht gefertigt.

## Gehäuse drucken

[Boden](Boden.stl) und [Deckel](Deckel.stl) sind für die gefertigte Platine ausgelegt. Lege zum Drucken jeweils die geschlossene Außenseite flach aufs Druckbett. Das [OpenSCAD-Modell](Gehaeuse.scad) sieht vier Sockel für die Eckbohrungen der Platine vor. Die Bohrungen haben 2,7 mm Durchmesser, ihre Mittelpunkte liegen je 2,6 mm von beiden Kanten entfernt. Miss bei Lochraster zuerst die Bohrungen und passe bei Bedarf die Sockel im Modell an.

Prüfe beim Einbau die Höhe der Lötstellen, den Abstand zum Deckel, den USB-Stecker und den Kabelausgang. Der Deckel liegt auf. Das Gehäuse hat offene Ausschnitte, ist nicht wasserdicht und bietet keine Zugentlastung. Montiere die Elektronik trocken und abseits möglicher Tropfstellen.
