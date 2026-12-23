import html
from pathlib import Path

COLS = "ABCDEFGHIJKLMNOPQR"
WIRES = [
    ("H1", "K7", "5 V", ["H1", "I1", "K7"]),
    ("H2", "M7", "GND", ["H2", "M7"]),
    ("M7", "L11", "GND", ["M7", "L11"]),
    ("O7", "R9", "Sensor blau", ["O7", "O8", "R8", "R9"]),
    ("Q7", "R13", "12 V", ["Q7", "Q13", "R13"]),
    ("R13", "R15", "Sensor braun", ["R13", "R15"]),
    ("N15", "O12", "PC817 Pin 1", ["N15", "O12"]),
    ("R11", "O11", "Sensor schwarz", ["R11", "O11"]),
    ("H3", "H10", "3,3 V", ["H3", "I3", "I10", "H10"]),
    ("H14", "J13", "Signal", ["H14", "J13"]),
    ("J13", "L12", "Signal", ["J13", "L12"]),
    ("J9", "H4", "GPIO4 zuletzt", ["J9", "J4", "H4"]),
]
COLORS = ["#d63e49", "#2966a4", "#2966a4", "#2775b8", "#a35824",
          "#a35824", "#a35824", "#263846", "#7644b7", "#007d73",
          "#007d73", "#b12670"]

def coord(p, mirror=False):
    x, y = COLS.index(p[0]), int(p[1:])-1
    return (35 + (17-x if mirror else x)*29, 35+y*29)

def esc(s):
    return html.escape(str(s))

def txt(x, y, s, size=17, color="#183349", weight=400, anchor="start", extra=""):
    return (f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" '
            f'font-weight="{weight}" text-anchor="{anchor}" {extra}>{esc(s)}</text>')

def rect(x,y,w,h,fill,stroke="none",r=0):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}" stroke-width="2"/>'

def circ(x,y,r,fill,stroke="none",sw=2):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'

def board(mirror):
    out = [rect(0,0,563,737,"#e1ece9" if mirror else "#176757","#42877d",15)]
    for i,c in enumerate(COLS[::-1] if mirror else COLS):
        x=35+i*29
        out += [txt(x,18,c,13,"#426573" if mirror else "#e2f1e9",600,"middle"),
                txt(x,729,c,13,"#426573" if mirror else "#e2f1e9",600,"middle")]
    for i in range(24):
        y=35+i*29
        out += [txt(8,y+5,i+1,13,"#426573" if mirror else "#e2f1e9",600),
                txt(555,y+5,i+1,13,"#426573" if mirror else "#e2f1e9",600,"end")]
        for j in range(18):
            x=35+j*29
            out += [circ(x,y,6,"#96b6ad" if mirror else "#79b6a4"),
                    circ(x,y,2.4,"#e1ece9" if mirror else "#176757")]
    for x,y in [(14,14),(549,14),(14,716),(549,716)]:
        out.append(circ(x,y,7,"#f2f6f7"))
    if mirror:
        for i,(_,_,_,path) in enumerate(WIRES):
            pts=" ".join(f"{coord(p,True)[0]},{coord(p,True)[1]}" for p in path)
            dash=' stroke-dasharray="10 7"' if i==11 else ""
            for col,sw in [("#f4f8f7",13),(COLORS[i],8)]:
                out.append(f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round"{dash}/>')
        for i,(a,b,_,_) in enumerate(WIRES):
            for p in [a,b]:
                x,y=coord(p,True); out += [circ(x,y,8,COLORS[i],"#ffffff",2),circ(x,y,2.6,"#fff")]
        return "".join(out)
    def body(a,b,label):
        x,y=coord(a); u,v=coord(b); cx,cy=(x+u)/2,(y+v)/2
        angle=90 if x==u else 0
        return (f'<g transform="translate({cx} {cy}) rotate({angle})">'
                +rect(-34,-13,68,26,"#f7e4b7","#9c763b",5)
                +txt(0,5,label,14,"#49351d",700,"middle")+'</g>')
    x,y=coord("B1");u,v=coord("H8")
    out += [rect(x-9,y-9,u-x+18,v-y+18,"#203949","#84aaad",9),
            rect((x+u)/2-36,y-15,72,29,"#c7dce2","#73929d",5),
            txt((x+u)/2,y+5,"USB-C",14,"#183349",700,"middle"),
            txt((x+u)/2,(y+v)/2-7,"ESP32-C3",18,"#ffffff",700,"middle"),
            txt((x+u)/2,(y+v)/2+17,"Super Mini",14,"#c7dce2",400,"middle")]
    x,y=coord("K2");u,v=coord("Q6")
    out += [rect(x-9,y-9,u-x+18,v-y+18,"#c9e2d9","#71aa9a",8),
            txt((x+u)/2,(y+v)/2-7,"GTIWUNG",19,"#174d43",700,"middle"),
            txt((x+u)/2,(y+v)/2+16,"isoliert befestigen",13,"#174d43",400,"middle")]
    out += [body("N15","R15","R1"),body("H10","H14","R2"),body("J9","J13","R3")]
    x,y=coord("L11");u,v=coord("O12")
    out += [rect(x-10,y-10,u-x+20,v-y+20,"#203949","#799b9c",5),
            txt((x+u)/2,(y+v)/2+5,"PC817",13,"#ffffff",700,"middle")]
    pads=["K7","M7","O7","Q7","N15","R15","H10","H14","J9","J13",
          "L11","L12","O11","O12","R9","R11","R13"]
    for p in pads:
        x,y=coord(p);out += [circ(x,y,7,"#f4be56","#795a2d",1.5),circ(x,y,2.5,"#183349")]
    for j in range(8):
        for c in ["B","H"]:
            x,y=coord(c+str(j+1));out += [circ(x,y,6,"#f4be56"),circ(x,y,2.2,"#183349")]
    x,y=coord("O12");out.append(circ(x-10,y+10,3,"#ffffff"))
    for p,label in [("K7","IN+"),("M7","IN−"),("O7","OUT−"),("Q7","OUT+")]:
        x,y=coord(p);out.append(txt(x-1,y-11,label,11,"#183349",700,"middle"))
    return "".join(out)

def pruefen():
    # Die festen Pinabstände von ESP32 und PC817 sind Ausnahmen.
    gruppen = [
        [f"{c}{n}" for c in ("B","H") for n in range(1,9)],
        ["L11","L12","O11","O12"],
        ["K7","M7","O7","Q7"],
        ["N15","R15"], ["H10","H14"], ["J9","J13"],
        ["R9","R11","R13"],
    ]
    def abstand(a,b):
        return max(abs(COLS.index(a[0])-COLS.index(b[0])),
                   abs(int(a[1:])-int(b[1:])))
    for i, gruppe in enumerate(gruppen):
        for j in range(i,len(gruppen)):
            if i == j and i in (0,1):
                continue
            for a in gruppe:
                for b in gruppen[j]:
                    if (i != j or a != b) and abstand(a,b) < 2:
                        raise ValueError(f"Zu nah: {a} und {b}")
    netze = [
        ["H1","K7"], ["H2","M7","L11"], ["O7","R9"],
        ["Q7","R13","R15"], ["N15","O12"], ["R11","O11"],
        ["H3","H10"], ["H14","J13","L12"], ["J9","H4"],
    ]
    zuordnung = {p:i for i,netz in enumerate(netze) for p in netz}
    for a,b,_,_ in WIRES:
        if zuordnung.get(a) is None or zuordnung.get(a) != zuordnung.get(b):
            raise ValueError(f"Falsche Verbindung: {a} und {b}")
    for netz in netze:
        erreicht = {netz[0]}
        for _ in WIRES:
            for a,b,_,_ in WIRES:
                if a in erreicht or b in erreicht:
                    erreicht.update((a,b))
        if not set(netz) <= erreicht:
            raise ValueError(f"Verbindung fehlt: {netz}")

def main():
    pruefen()
    a=['<svg xmlns="http://www.w3.org/2000/svg" width="1720" height="1050" viewBox="0 0 1720 1050" role="img">',
       '<title>WZ57 Revision B, Lötplan für Lochraster</title>',
       '<g font-family="Arial, Helvetica, sans-serif">',rect(0,0,1720,1050,"#f2f6f7"),
       rect(0,0,1720,96,"#142e43"),
       txt(28,43,"Wasserzähler auf Lochraster",33,"#ffffff",700),
       txt(28,74,"Revision B · Alternative mit kürzeren Drahtwegen · 50 × 70 mm",20,"#c7dee5"),
       txt(28,132,"01  Bauteile von oben",23,"#183349",700),
       txt(613,132,"02  Lötseite, gespiegelt",23,"#183349",700),
       '<g transform="translate(28 148)">'+board(False)+'</g>',
       '<g transform="translate(613 148)">'+board(True)+'</g>',
       rect(1200,148,492,737,"#ffffff","#d6e2e4",14),
       txt(1220,181,"Drahtverbindungen",22,"#183349",700),
       txt(1220,207,"Nur die Endpunkte verlöten.",15,"#456477")]
    for i,(p,q,net,_) in enumerate(WIRES):
        y=238+i*41
        if i==11:a.append(rect(1210,y-23,472,36,"#fce9d5",r=6))
        a += [txt(1220,y,f"{i+1:02}",16,"#456477",700),
              f'<path d="M 1260 {y-5} h 32" stroke="{COLORS[i]}" stroke-width="7" stroke-linecap="round"/>',
              txt(1308,y,f"{p} → {q}",18,"#183349",700),
              txt(1460,y,net,15,"#456477")]
    a += [txt(1220,755,"R1  1,5 kΩ · N15–R15",16,"#183349",700),
          txt(1220,782,"R2  10 kΩ · H10–H14",16,"#183349",700),
          txt(1220,809,"R3  1 kΩ · J9–J13",16,"#183349",700),
          txt(1220,837,"PC817 Punkt an O12",16,"#006c63",700),
          txt(1220,864,"Draht 12 erst nach Pegeltest.",15,"#99441a",700),
          txt(28,918,"USB-C bleibt beim Umdrehen oben. Die Leitungen sind isoliert.",18,"#006c63",700),
          txt(28,948,"Sensor rechts: R9 blau · R11 schwarz · R13 braun. PC817 Pin 1 an O12.",17,"#183349",600),
          txt(28,978,"Getrennte Lötaugen haben Abstand. Die engen Pins von ESP32 und PC817 bleiben Ausnahmen. Kreuzungen isolieren.",16,"#456477"),
          rect(28,997,1664,38,"#fee6c5",r=8),
          txt(43,1022,"Ohne Sicherung. Strom vor Änderungen trennen. 12 V niemals an GPIO. Versorgung und Schutz vor Betrieb prüfen.",17,"#773c1b",700),
          '</g></svg>']
    Path("WZ57-RevB-Loetplan.svg").write_text("".join(a),encoding="utf-8")

if __name__=="__main__":
    main()
