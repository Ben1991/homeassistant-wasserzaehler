// WZ57 A | FDM, mm. Teil in OpenSCAD wählen oder per -D part=...
part = "both"; // [base,lid,both]
play = 0.30;   // Spiel je Seite für den Deckel
board = [50,70];
gap = 0.55;    // Platine zur Wand
wall = 2.4;
floor_h = 2.4;
stand = 6;
height = 38;
iw = board.x + 2*gap;
il = board.y + 2*gap;
w = iw + 2*wall;
l = il + 2*wall;
$fn = 48;
module base() {
  difference() {
    union(){
      difference(){
        cube([w,l,height]);
        translate([wall,wall,floor_h]) cube([iw,il,height]);
      }
      // Schraubsockel nur für die gefertigte Leiterplatte.
      for (x=[2.6,47.4], y=[2.6,67.4])
        translate([x+wall+gap,y+wall+gap,floor_h-0.1])
          cylinder(h=stand+0.1,d=5.0);
    }
    for (x=[2.6,47.4], y=[2.6,67.4])
      translate([x+wall+gap,y+wall+gap,floor_h-0.1])
        cylinder(h=stand+0.3,d=1.65);
    // Offene Kabelschlitze. USB-C-Eingangsmodul separat befestigen.
    for (p=[[19,-1,7],[37,l-wall-1,9]])
      translate([p.x+wall+gap-p.z/2,p.y,13]) cube([p.z,wall+2,height]);
  }
}
module lid() {
  cube([w,l,wall]);
  // Unterbrochener Innenfalz lässt beide Kabel frei.
  for(x=[wall+play,w-wall-play-1.6])
    translate([x,wall+play,wall-0.1]) cube([1.6,il-2*play,4.1]);
  for(y=[wall+play,l-wall-play-1.6])
    translate([wall+play,y,wall-0.1]) cube([10,1.6,4.1]);
}
if (part=="both" || part=="base") base();
if (part=="both" || part=="lid") translate([part=="both"?w+8:0,0,0]) lid();
