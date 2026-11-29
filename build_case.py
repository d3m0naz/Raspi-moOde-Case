"""
Parametrisches Gehäuse: Raspberry Pi 3B + Audiophonics DigiPi+ I2S (WM8804G)
Ausführen in Blender (Scripting-Tab oder via MCP): exec(open(PFAD).read())

Koordinaten (1 Blender-Einheit = 1 mm):
  x = Längsachse des Pi: x=0 SD-Karten-Seite, x=85 USB/RJ45-Seite
  y = Querachse: y=0 Seite mit HDMI/Micro-USB/Audio des Pi, y=56 GPIO-Seite
  z = 0 Innenseite Gehäuseboden
"""
import bpy, bmesh, math, os
from mathutils import Vector

# ---------------------------------------------------------------- Parameter
PI_L, PI_W, PI_T = 85.0, 56.0, 1.4
DI_T = 1.6
STANDOFF_PI = 15.0          # Distanzbolzen Boden -> Pi
GAP_DI = 20.0               # lichte Weite Pi-Oberseite -> DI-Unterseite
PT = STANDOFF_PI + PI_T     # z der Pi-Oberseite (Bezug aller Höhenangaben)

WALL = 2.5                  # Wandstärke
FLOOR = 2.5                 # Bodenstärke
LID_T = 3.0                 # Deckelstärke
CORNER_R = 3.0              # Außenradius der Kanten

# Alle Buchsen auf der USB-Seite ragen 1 mm über den Pi-Rand hinaus
PORT_X = PI_L + 1.0
PORT_CLEAR = 0.5            # Luft Buchsenfront -> Innenwand

# Innenraum
CAV_X0, CAV_X1 = -1.5, PORT_X + PORT_CLEAR
CAV_Y0, CAV_Y1 = -1.5, 57.5
CAV_H = 56.0                # Innenhöhe bis Deckelunterseite
CAV_R = 0.0                 # Innenecken scharf (sauberer Schnitt mit den Domen)

# Deckel-Lippe (Steckpassung, ragt vom Deckel nach unten ins Unterteil)
LIP_H, LIP_T, LIP_CLEAR = 3.0, 1.5, 0.25
LEDGE_H = 1.5               # Steg innen am Deckelrand, an dem die Lippe hängt

# Keine Standfüße: Boden liegt flach auf, Schraubenköpfe der Pi-Befestigung von unten versenkt
SCREW_CB_D, SCREW_CB_DEPTH = 5.5, 1.5   # Senkung für Kopf M2.5 (Rest-Bodenstärke 1 mm)

# Deckelbefestigung: Säulen im Deckel über den DI-Löchern, Schraube M2.5x12 von oben
# durch Säule + DI in den 20-mm-Bolzen (ersetzt die normale DI-Schraube).
POST_R, POST_FOOT_R = 4.0, 3.0      # Säule / schmalerer Fuß (Auflage auf dem DI)
POST_GAP = 0.2                      # Luft Säulenfuß -> DI-Oberseite
POST_SOLID = 5.0                    # massiver Säulenboden unter der Senkung
SCREW_L = 12.0
LID_HOLE_D, LID_CB_D = 2.9, 5.2

# Pi-Befestigungslöcher (M2.5)
PI_HOLES = [(3.5, 3.5), (61.5, 3.5), (3.5, 52.5), (61.5, 52.5)]
HOLE_D = 2.9

# DigiPi+-Anschlüsse
RJ45_Y0 = 10.25 - 8.0                       # linke Kante RJ45
TOS_W, TOS_H = 11.0, 11.0
TOS_Y = RJ45_Y0 + 9.7 / 2                   # Toslink linksbündig über RJ45
TOS_Z = PT + 27.0
COAX_Y, COAX_Z, COAX_HOLE = TOS_Y + 18.0, PT + 28.0, 14.0   # Buchse Ø12 + Spiel
DIHDMI_W, DIHDMI_H = 20.0, 11.0
DIHDMI_Y = 54.5 - 15.0 / 2                  # rechtsbündig über USB
DIHDMI_Z = PT + 25.0
PWR_Y, PWR_Z, PWR_HOLE = 25.0, PT + 27.0, 12.0   # SD-Seite, 25 mm vom rechten Rand (y=0)

# Teilungsebene Unterteil/Deckel: Mitte Koaxbuchse -> Platinen lassen sich von oben einsetzen,
# DI-Buchsen liegen je halb im Unterteil und halb im Deckel.
Z_SPLIT = COAX_Z
DI_TOP = PT + GAP_DI + DI_T
LID_TOP = CAV_H + LID_T

# Abgeleitet
OX0, OX1 = CAV_X0 - WALL, CAV_X1 + WALL
OY0, OY1 = CAV_Y0 - WALL, CAV_Y1 + WALL
OZ0 = -FLOOR

# ---------------------------------------------------------------- Helfer
def rrect(u0, v0, u1, v1, r, seg=10):
    r = min(r, (u1 - u0) / 2, (v1 - v0) / 2)
    if r <= 0:
        return [(u0, v0), (u1, v0), (u1, v1), (u0, v1)]
    cs = [(u1 - r, v0 + r, -90), (u1 - r, v1 - r, 0), (u0 + r, v1 - r, 90), (u0 + r, v0 + r, 180)]
    pts = []
    for cu, cv, a0 in cs:
        for i in range(seg + 1):
            a = math.radians(a0 + 90 * i / seg)
            p = (cu + r * math.cos(a), cv + r * math.sin(a))
            if not pts or (abs(p[0] - pts[-1][0]) > 1e-6 or abs(p[1] - pts[-1][1]) > 1e-6):
                pts.append(p)
    if abs(pts[0][0] - pts[-1][0]) < 1e-6 and abs(pts[0][1] - pts[-1][1]) < 1e-6:
        pts.pop()
    return pts

def prism(name, pts, w0, w1, axis='Z', coll=None):
    """Extrudiert 2D-Profil (u,v) entlang axis von w0 bis w1."""
    def m(u, v, w):
        if axis == 'Z': return Vector((u, v, w))
        if axis == 'X': return Vector((w, u, v))   # Profil in (y,z)
        if axis == 'Y': return Vector((u, w, v))   # Profil in (x,z)
    bm = bmesh.new()
    bot = [bm.verts.new(m(u, v, w0)) for u, v in pts]
    top = [bm.verts.new(m(u, v, w1)) for u, v in pts]
    bm.faces.new(bot); bm.faces.new(top)
    n = len(pts)
    for i in range(n):
        j = (i + 1) % n
        bm.faces.new((bot[i], bot[j], top[j], top[i]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me); bm.free()
    ob = bpy.data.objects.new(name, me)
    (coll or bpy.context.scene.collection).objects.link(ob)
    return ob

def box(name, x0, y0, z0, x1, y1, z1, coll, r=0):
    return prism(name, rrect(x0, y0, x1, y1, r), z0, z1, 'Z', coll)

def cut_x(name, yc, zc, w, h, r, x0, x1, coll):
    return prism(name, rrect(yc - w/2, zc - h/2, yc + w/2, zc + h/2, r), x0, x1, 'X', coll)

def cut_y(name, xc, zc, w, h, r, y0, y1, coll):
    return prism(name, rrect(xc - w/2, zc - h/2, xc + w/2, zc + h/2, r), y0, y1, 'Y', coll)

def get_coll(name, parent=None):
    c = bpy.data.collections.get(name)
    if c is None:
        c = bpy.data.collections.new(name)
        (parent or bpy.context.scene.collection).children.link(c)
    for ob in list(c.objects):
        bpy.data.objects.remove(ob, do_unlink=True)
    return c

def mat(name, rgba, alpha=1.0):
    m = bpy.data.materials.get(name) or bpy.data.materials.new(name)
    m.diffuse_color = (*rgba[:3], alpha)
    m.use_nodes = True
    bsdf = m.node_tree.nodes.get("Principled BSDF")
    if bsdf:
        bsdf.inputs["Base Color"].default_value = (*rgba[:3], 1)
        bsdf.inputs["Alpha"].default_value = alpha
        bsdf.inputs["Roughness"].default_value = 0.6
    return m

def boolean(ob, operand_coll, op):
    md = ob.modifiers.new(f"{op}_{operand_coll.name}", 'BOOLEAN')
    md.operation = op
    md.operand_type = 'COLLECTION'
    md.collection = operand_coll
    md.solver = 'EXACT'
    md.use_self = True          # Operanden überlappen sich (z.B. Dom-Konus + Zylinder)
    return md

# ---------------------------------------------------------------- Szene
sc = bpy.context.scene
sc.unit_settings.system = 'METRIC'
sc.unit_settings.scale_length = 0.001
sc.unit_settings.length_unit = 'MILLIMETERS'

c_case = get_coll("Gehaeuse")
c_cut_tub = get_coll("Cutter_Unterteil")
c_cav = get_coll("Cutter_Innenraum")
c_cut_wall = get_coll("Cutter_Wand")          # Ausschnitte in Unterteil UND Deckel
c_cav_lid = get_coll("Cutter_Innenraum_Deckel")
c_cut_lid = get_coll("Cutter_Deckel")
c_add_lid = get_coll("Add_Deckel")
c_ref = get_coll("Referenz_Platinen")
for c in (c_cav, c_cut_tub, c_cut_wall, c_cav_lid, c_cut_lid, c_add_lid):
    c.hide_viewport = True
    c.hide_render = True

M_CASE = mat("Gehaeuse_Mat", (0.12, 0.12, 0.13))
M_LID = mat("Deckel_Mat", (0.16, 0.16, 0.17))
M_PCB = mat("PCB_Mat", (0.05, 0.4, 0.15), 0.6)
M_DI = mat("DI_Mat", (0.05, 0.15, 0.45), 0.6)
M_CON = mat("Connector_Mat", (0.75, 0.75, 0.78))

# ---------------------------------------------------------------- Unterteil
tub = box("Unterteil", OX0, OY0, OZ0, OX1, OY1, Z_SPLIT, c_case, CORNER_R)
tub.data.materials.append(M_CASE)

# Innenraum
box("cut_Innenraum", CAV_X0, CAV_Y0, 0, CAV_X1, CAV_Y1, Z_SPLIT + 5, c_cav, CAV_R)

# Füße – an den Längsseiten, in x von den Pi-Bohrungen weggerückt

# Bodenlöcher Pi
for hx, hy in PI_HOLES:
    prism("cut_Loch", rrect(hx - HOLE_D/2, hy - HOLE_D/2, hx + HOLE_D/2, hy + HOLE_D/2, HOLE_D/2, 12),
          OZ0 - 1, 1, 'Z', c_cut_tub)
    prism("cut_Senkung", rrect(hx - SCREW_CB_D/2, hy - SCREW_CB_D/2, hx + SCREW_CB_D/2, hy + SCREW_CB_D/2, SCREW_CB_D/2, 16),
          OZ0 - 1, OZ0 + SCREW_CB_DEPTH, 'Z', c_cut_tub)

# USB/RJ45-Seite (x+): Pi
# Cutter reichen innen bis hinter die Deckel-Lippe, damit sie dort ebenfalls ausgespart wird
XW0, XW1 = CAV_X1 - LIP_CLEAR - LIP_T - 0.75, OX1 + 1
cut_x("cut_RJ45", 10.25, PT + 6.75, 17.0, 15.5, 1.0, XW0, XW1, c_cut_tub)
cut_x("cut_USB", 38.0, PT + 8.0, 33.0, 18.0, 1.0, XW0, XW1, c_cut_tub)
# USB/RJ45-Seite: DI (liegen über der Teilungsebene -> Unterteil und Deckel)
cut_x("cut_Toslink", TOS_Y, TOS_Z, TOS_W, TOS_H, 1.5, XW0, XW1, c_cut_wall)
cut_x("cut_Koax", COAX_Y, COAX_Z, COAX_HOLE, COAX_HOLE, COAX_HOLE/2, XW0, XW1, c_cut_wall)
cut_x("cut_HDMI_DI", DIHDMI_Y, DIHDMI_Z, DIHDMI_W, DIHDMI_H, 1.5, XW0, XW1, c_cut_wall)

# SD-Seite (x-)
XS0, XS1 = OX0 - 1, CAV_X0 + LIP_CLEAR + LIP_T + 0.75
cut_x("cut_SD", 28.0, STANDOFF_PI - 1.5, 16.0, 5.0, 1.0, XS0, XS1, c_cut_tub)
cut_x("cut_SD_Griff", 28.0, STANDOFF_PI - 1.5, 22.0, 12.0, 4.0, XS0, OX0 + 1.2, c_cut_tub)  # Griffmulde außen
cut_x("cut_Strom_DI", PWR_Y, PWR_Z, PWR_HOLE, PWR_HOLE, PWR_HOLE/2, XS0, XS1, c_cut_wall)
# Sichtlöcher für die Pi-LEDs (PWR/ACT): Oberseite an der SD-Kante, 17 bzw. 21 mm von der
# Mitte des SD-Slots Richtung Micro-USB-Seite (gemessen). Löcher so klein wie sinnvoll druckbar.
SD_Y = 28.0                         # Mitte SD-Slot
LED_YS = (SD_Y - 17.0, SD_Y - 21.0) # = 11 / 7
LED_Z = PT + 0.5                    # knapp über der Platinenoberseite (LED ~0,6 mm hoch)
LED_HOLE = 2.0                      # Ø – kleiner schließt sich beim Druck in der senkrechten Wand
for i, ly in enumerate(LED_YS):
    cut_x(f"cut_LED_{i+1}", ly, LED_Z, LED_HOLE, LED_HOLE, LED_HOLE/2, XS0, XS1, c_cut_tub)

# Seite y- (Pi: Micro-USB, HDMI, Audio)
YS0, YS1 = OY0 - 1, CAV_Y0 + 1
cut_y("cut_MicroUSB", 10.6, PT + 1.5, 12.0, 8.0, 1.5, YS0, YS1, c_cut_tub)
cut_y("cut_HDMI_Pi", 32.0, PT + 3.25, 21.0, 11.0, 1.5, YS0, YS1, c_cut_tub)
cut_y("cut_Audio", 53.5, PT + 3.0, 10.0, 10.0, 5.0, YS0, YS1, c_cut_tub)

# moOde-Schriftzug (GPIO-Seite, y+) statt Audiophonics-Logo: glattes Band zwischen den Rillen,
# Schrift graviert. Stil wie auf moodeaudio.org: "mo" + 1,25x großes "o" + "de", Josefin Sans.
# Das ™ entfällt (zu klein für die 0,4-mm-Düse).
# Projektordner = Ordner der geöffneten .blend (sonst aktuelles Arbeitsverzeichnis)
PROJECT_DIR = os.path.dirname(bpy.data.filepath) or os.getcwd()
TXT = "moode"
TXT_BIG = 2                 # Index des vergrößerten "o"
TXT_BIG_SCALE = 1.25
TXT_FONT = PROJECT_DIR + "/assets/fonts/JosefinSans-Regular.ttf"  # statische 400er-Instanz, Überlappungen entfernt
TXT_SIZE = 22.0             # Blender-Schriftgröße in mm (ergibt ca. 12 mm Gesamthöhe)
TXT_SPACING = 0.95          # Zeichenabstand (Website: letter-spacing -1.5px bei 52px)
TXT_D = 0.8                 # Gravurtiefe
TXT_XC = (OX0 + OX1) / 2
TXT_ZC = 27.0
TXT_MARGIN = 3.0            # glatter Rand um den Schriftzug (ohne Rillen)

def text_cutter(name, text, coll):
    """Textobjekt -> Mesh, ein Zeichen vergrößert, mittig auf die Außenseite y+ gelegt
    (von außen lesbar: +x zeigt dort nach links). Gibt die Höhe zurück."""
    cu = bpy.data.curves.new(name + "_txt", 'FONT')
    cu.body = text
    cu.font = bpy.data.fonts.load(TXT_FONT, check_existing=True)
    cu.size = TXT_SIZE
    cu.space_character = TXT_SPACING
    cu.extrude = (TXT_D + 1.0) / 2      # lokal z in [-e, e]
    cu.resolution_u = 8
    tmp = bpy.data.objects.new(name + "_tmp", cu)
    bpy.context.scene.collection.objects.link(tmp)
    dg = bpy.context.evaluated_depsgraph_get()
    me = bpy.data.meshes.new_from_object(tmp.evaluated_get(dg))
    bpy.data.objects.remove(tmp); bpy.data.curves.remove(cu)
    bm = bmesh.new(); bm.from_mesh(me)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-4)
    # Zusammenhangskomponenten = Zeichen (alle Zeichen von "moode" sind einteilig)
    seen, glyphs = set(), []
    for v in bm.verts:
        if v in seen: continue
        stack, comp = [v], []
        seen.add(v)
        while stack:
            a = stack.pop(); comp.append(a)
            for ed in a.link_edges:
                b = ed.other_vert(a)
                if b not in seen: seen.add(b); stack.append(b)
        glyphs.append(comp)
    glyphs.sort(key=lambda c: min(v.co.x for v in c))
    assert len(glyphs) == len(text), "Zeichen nicht eindeutig getrennt"
    # großes "o": um Grundlinie und linke Kante skalieren, Folgezeichen nach rechts schieben
    big = glyphs[TXT_BIG]
    bx0 = min(v.co.x for v in big)
    bx1 = max(v.co.x for v in big)
    shift = (TXT_BIG_SCALE - 1) * (bx1 - bx0)
    for v in big:
        v.co.x = bx0 + (v.co.x - bx0) * TXT_BIG_SCALE
        v.co.y *= TXT_BIG_SCALE
    for comp in glyphs[TXT_BIG + 1:]:
        for v in comp: v.co.x += shift
    xs = [v.co.x for v in bm.verts]; ys = [v.co.y for v in bm.verts]
    lxc, lyc = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2
    e = (TXT_D + 1.0) / 2
    for v in bm.verts:
        lx, ly, lz = v.co
        # (lx, ly, lz) -> (x, y, z): Textebene auf die Wand y+, gespiegelt in x, Extrusion in +y
        v.co = Vector((TXT_XC - (lx - lxc), OY1 - TXT_D + e + lz, TXT_ZC + (ly - lyc)))
    # Normalen je Zeichen über das Vorzeichen des Volumens ausrichten
    # (recalc_face_normals dreht das gespiegelte "m" falsch herum)
    bm.normal_update()
    for comp in glyphs:
        faces = {f for v in comp for f in v.link_faces}
        vol = sum(f.calc_center_median().dot(f.normal) * f.calc_area() for f in faces)
        if vol < 0:
            bmesh.ops.reverse_faces(bm, faces=list(faces))
    bm.to_mesh(me); bm.free()
    ob = bpy.data.objects.new(name, me); coll.objects.link(ob)
    th = max(ys) - min(ys)
    assert TXT_ZC + th / 2 + TXT_MARGIN < Z_SPLIT, "Schriftzug läuft über die Teilungsfuge"
    return th

TXT_H = text_cutter("cut_Schriftzug", TXT, c_cut_tub)
BAND = (TXT_ZC - TXT_H/2 - TXT_MARGIN, TXT_ZC + TXT_H/2 + TXT_MARGIN)

# Fake-Kühlrippen: horizontale Rillen auf GPIO-Seite (y+), ausgespart im Schriftzug-Band
# und mit Mindestabstand zur Teilungsfuge
GROOVE_D, GROOVE_H, GROOVE_PITCH = 1.0, 2.0, 5.0
SPLIT_MARGIN = 1.0
z = 6.0
while z + GROOVE_H <= CAV_H - 6.0:
    in_band = not (z + GROOVE_H <= BAND[0] or z >= BAND[1])
    at_split = z - SPLIT_MARGIN < Z_SPLIT < z + GROOVE_H + SPLIT_MARGIN
    if not in_band and not at_split:
        box("cut_Rille", 8.0, OY1 - GROOVE_D, z, OX1 - 8.0, OY1 + 1, z + GROOVE_H, c_cut_wall, 0)
    z += GROOVE_PITCH

def cone(name, cx, cy, z0, z1, r0, r1, coll, seg=32):
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=False, segments=seg,
                          radius1=r0, radius2=r1, depth=z1 - z0)
    bmesh.ops.translate(bm, verts=bm.verts, vec=Vector((cx, cy, (z0 + z1) / 2)))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    ob = bpy.data.objects.new(name, me); coll.objects.link(ob)
    return ob

def ring(name, x0, y0, x1, y1, t, z0, z1, coll):
    """Rechteckiger Rahmen (Außenmaß x0..x1/y0..y1, Wandstärke t) von z0 bis z1."""
    bm = bmesh.new()
    def loop(a0, b0, a1, b1, z):
        return [bm.verts.new((a0, b0, z)), bm.verts.new((a1, b0, z)),
                bm.verts.new((a1, b1, z)), bm.verts.new((a0, b1, z))]
    ob_, ot_ = loop(x0, y0, x1, y1, z0), loop(x0, y0, x1, y1, z1)
    ib_, it_ = loop(x0 + t, y0 + t, x1 - t, y1 - t, z0), loop(x0 + t, y0 + t, x1 - t, y1 - t, z1)
    for i in range(4):
        j = (i + 1) % 4
        bm.faces.new((ob_[i], ob_[j], ot_[j], ot_[i]))     # außen
        bm.faces.new((ib_[j], ib_[i], it_[i], it_[j]))     # innen
        bm.faces.new((ot_[i], ot_[j], it_[j], it_[i]))     # oben
        bm.faces.new((ob_[j], ob_[i], ib_[i], ib_[j]))     # unten
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    ob = bpy.data.objects.new(name, me); coll.objects.link(ob)
    return ob

boolean(tub, c_cav, 'DIFFERENCE')       # 1. Innenraum
boolean(tub, c_cut_tub, 'DIFFERENCE')   # 2. Ausschnitte/Löcher nur Unterteil
boolean(tub, c_cut_wall, 'DIFFERENCE')  # 3. Ausschnitte, die über die Fuge gehen

# ---------------------------------------------------------------- Deckel
# Haube von der Teilungsebene (Koax-Mitte) bis oben, Seitenwände wie das Unterteil
lid = box("Deckel", OX0, OY0, Z_SPLIT, OX1, OY1, LID_TOP, c_case, CORNER_R)
lid.data.materials.append(M_LID)

# Innenraum: oben volle Breite, am unteren Rand ein umlaufender Steg, an dem die Lippe hängt
LIP_IN = LIP_CLEAR + LIP_T                  # Lippen-Innenkante, gemessen von der Innenwand
LEDGE_IN = LIP_IN - 0.3                     # Steg etwas schmaler -> keine koplanaren Flächen
box("cut_Innenraum_Deckel", CAV_X0, CAV_Y0, Z_SPLIT + LEDGE_H, CAV_X1, CAV_Y1, CAV_H, c_cav_lid, CAV_R)
box("cut_Innenraum_Deckel_Steg", CAV_X0 + LEDGE_IN, CAV_Y0 + LEDGE_IN, Z_SPLIT - 1,
    CAV_X1 - LEDGE_IN, CAV_Y1 - LEDGE_IN, Z_SPLIT + LEDGE_H + 0.5, c_cav_lid, 0)

# Lippe: Rahmen mit Spiel in den Innenraum des Unterteils
ring("add_Lippe", CAV_X0 + LIP_CLEAR, CAV_Y0 + LIP_CLEAR, CAV_X1 - LIP_CLEAR, CAV_Y1 - LIP_CLEAR,
     LIP_T, Z_SPLIT - LIP_H, Z_SPLIT + 0.5, c_add_lid)

# Säulen über den DI-Löchern (= Pi-Raster): Fuß liegt mit POST_GAP Luft auf dem DI auf
POST_Z0 = DI_TOP + POST_GAP
CB_FLOOR = POST_Z0 + POST_SOLID               # Boden der Senkung (Schraubenkopf)
SCREW_ENGAGE = SCREW_L - (CB_FLOOR - (DI_TOP - DI_T))   # Gewindelänge im Bolzen
assert SCREW_ENGAGE >= 4.0, f"Schraube greift nur {SCREW_ENGAGE:.1f} mm in den Bolzen"
for hx, hy in PI_HOLES:
    cone("add_Saeule_Fuss", hx, hy, POST_Z0, POST_Z0 + 1.0, POST_FOOT_R, POST_FOOT_R, c_add_lid)
    cone("add_Saeule_Fase", hx, hy, POST_Z0 + 0.99, POST_Z0 + 2.0, POST_FOOT_R, POST_R, c_add_lid)
    cone("add_Saeule", hx, hy, POST_Z0 + 1.99, CAV_H + 0.5, POST_R, POST_R, c_add_lid)
    cone("cut_Deckel_Loch", hx, hy, POST_Z0 - 1, LID_TOP + 1, LID_HOLE_D/2, LID_HOLE_D/2, c_cut_lid, 16)
    cone("cut_Deckel_Senkung", hx, hy, CB_FLOOR, LID_TOP + 1, LID_CB_D/2, LID_CB_D/2, c_cut_lid, 24)

# Lüftungsschlitze im Deckel (durchgehend, quer = entlang y), Enden frei von den Säulen
LG_W, LG_PITCH = 2.0, 4.5
LG_Y0, LG_Y1 = 3.5 + POST_R + 1.0, 52.5 - POST_R - 1.0
n = 15
x_start = (OX0 + OX1) / 2 - (n - 1) * LG_PITCH / 2
for i in range(n):
    xc = x_start + i * LG_PITCH
    box("cut_Lueftungsschlitz", xc - LG_W/2, LG_Y0, CAV_H - 1,
        xc + LG_W/2, LG_Y1, LID_TOP + 1, c_cut_lid, LG_W/2 - 0.01)

boolean(lid, c_cav_lid, 'DIFFERENCE')   # 1. Innenraum + Steg
boolean(lid, c_add_lid, 'UNION')        # 2. Lippe + Säulen
boolean(lid, c_cut_lid, 'DIFFERENCE')   # 3. Schraubenlöcher, Lüftung
boolean(lid, c_cut_wall, 'DIFFERENCE')  # 4. Buchsen-Halbausschnitte, Rillen

# ---------------------------------------------------------------- Referenz-Platinen
def ref(name, x0, y0, z0, x1, y1, z1, m):
    o = box(name, x0, y0, z0, x1, y1, z1, c_ref)
    o.data.materials.append(m)
    o.display_type = 'SOLID'
    return o

ref("Ref_Pi_PCB", 0, 0, STANDOFF_PI, PI_L, PI_W, PT, M_PCB)
ref("Ref_DI_PCB", 0, 0, PT + GAP_DI, PI_L, PI_W, PT + GAP_DI + DI_T, M_DI)
ref("Ref_RJ45", 66, 2.25, PT, PORT_X, 18.25, PT + 13.5, M_CON)
ref("Ref_USB1", 70, 22.4, PT, PORT_X, 35.6, PT + 16, M_CON)
ref("Ref_USB2", 70, 40.4, PT, PORT_X, 53.6, PT + 16, M_CON)
ref("Ref_Pi_HDMI", 24.5, -1, PT, 39.5, 10.5, PT + 6.5, M_CON)
ref("Ref_MicroUSB", 6.6, -1, PT, 14.6, 4.6, PT + 3, M_CON)
ref("Ref_Audio", 50.5, -1, PT, 56.5, 13, PT + 6, M_CON)
ref("Ref_SD", -2.5, 22.5, STANDOFF_PI - 2.4, 14, 33.5, STANDOFF_PI - 1.0, M_CON)
ref("Ref_LED_PWR", 0.5, LED_YS[0] - 0.4, PT, 2.0, LED_YS[0] + 0.4, PT + 0.6, M_CON)   # von SD-Seite gesehen links (y 11)
ref("Ref_LED_ACT", 0.5, LED_YS[1] - 0.4, PT, 2.0, LED_YS[1] + 0.4, PT + 0.6, M_CON)   # rechts (y 7)
ref("Ref_Toslink", 72, TOS_Y - 4.85, TOS_Z - 5.4, PORT_X, TOS_Y + 4.85, TOS_Z + 5.4, M_CON)
o = prism("Ref_Koax", rrect(COAX_Y - 6, COAX_Z - 6, COAX_Y + 6, COAX_Z + 6, 6, 16), 74, PORT_X, 'X', c_ref)
o.data.materials.append(M_CON)
ref("Ref_DI_HDMI", 74, DIHDMI_Y - 7.5, DIHDMI_Z - 3.25, PORT_X, DIHDMI_Y + 7.5, DIHDMI_Z + 3.25, M_CON)
o = prism("Ref_DI_Strom", rrect(PWR_Y - 4.5, PWR_Z - 4.5, PWR_Y + 4.5, PWR_Z + 4.5, 4.5, 16), -1, 12, 'X', c_ref)
o.data.materials.append(M_CON)
for hx, hy in PI_HOLES:
    for z0, z1 in ((0, STANDOFF_PI), (PT, PT + GAP_DI)):
        o = prism("Ref_Bolzen", rrect(hx - 2.5, hy - 2.5, hx + 2.5, hy + 2.5, 2.5, 6), z0, z1, 'Z', c_ref)
        o.data.materials.append(M_CON)

result = {"tub": tub.name, "lid": lid.name, "outer_mm": [OX1 - OX0, OY1 - OY0, LID_TOP + FLOOR],
          "split_z": Z_SPLIT, "screw_engage_mm": round(SCREW_ENGAGE, 2)}
