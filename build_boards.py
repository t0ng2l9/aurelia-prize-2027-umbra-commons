#!/usr/bin/env python3
"""Umbra Commons — Aurelia Prize 2027 entry boards, drawn procedurally with PIL."""
import math, random
from PIL import Image, ImageDraw, ImageFont

W, H = 2480, 1754
BG = (10, 13, 20); INK = (238, 240, 244); MUT = (168, 178, 196)
AMBER = (255, 180, 84); TEAL = (127, 212, 193); GREY = (120, 128, 142)
REG = (86, 92, 106); REGD = (52, 58, 72); LINE = (70, 80, 100)
F = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FM = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"

def font(p, s): return ImageFont.truetype(p, s)
def canvas():
    im = Image.new("RGB", (W, H), BG); return im, ImageDraw.Draw(im)
def text(d, xy, s, size=34, color=INK, bold=False, anchor="la", mono=False, spacing=8):
    d.multiline_text(xy, s, font=font(FM if mono else (FB if bold else F), size),
                     fill=color, anchor=anchor, spacing=spacing)
def header(d, n, title, sub):
    text(d, (110, 78), f"{n:02d}", 40, AMBER, mono=True)
    text(d, (200, 70), title, 54, INK, bold=True)
    text(d, (202, 142), sub, 32, MUT)
    d.line([(110, 205), (W-110, 205)], fill=LINE, width=2)
def footer(d, s):
    text(d, (110, H-92), s, 27, MUT)
    text(d, (W-110, H-92), "UMBRA COMMONS · SHACKLETON RIM", 27, MUT, anchor="ra", mono=True)
def stars(d, n=260, ymax=900, seed=7):
    r = random.Random(seed)
    for _ in range(n):
        x, y = r.uniform(0, W), r.uniform(0, ymax); s = r.uniform(1, 3.2)
        c = r.randint(90, 230); d.ellipse([x-s, y-s, x+s, y+s], fill=(c, c, c+10))
def person(d, x, y, h, color=INK):
    d.ellipse([x-h*0.11, y-h, x+h*0.11, y-h*0.78], fill=color)
    d.line([(x, y-h*0.78), (x, y-h*0.42)], fill=color, width=max(3, int(h*0.09)))
    d.line([(x, y-h*0.42), (x-h*0.16, y)], fill=color, width=max(3, int(h*0.08)))
    d.line([(x, y-h*0.42), (x+h*0.16, y)], fill=color, width=max(3, int(h*0.08)))
    d.line([(x, y-h*0.68), (x-h*0.2, y-h*0.45)], fill=color, width=max(3, int(h*0.07)))
    d.line([(x, y-h*0.68), (x+h*0.2, y-h*0.45)], fill=color, width=max(3, int(h*0.07)))
def label(d, xy, s, color=MUT, size=28, anchor="la"):
    text(d, xy, s, size, color, anchor=anchor)

# ---------- 01 HERO ----------
im, d = canvas(); stars(d, 340, 1050, 3)
# Earth
ex, ey, er = 2050, 300, 92
d.ellipse([ex-er, ey-er, ex+er, ey+er], fill=(70, 120, 190))
for dx, dy, rr in [(-30,-20,34),(25,30,26),(40,-38,18),(-48,34,20)]:
    d.ellipse([ex+dx-rr, ey+dy-rr*0.6, ex+dx+rr, ey+dy+rr*0.6], fill=(120, 190, 150))
d.arc([ex-er, ey-er, ex+er, ey+er], 100, 300, fill=(20, 30, 60), width=26)
label(d, (ex, ey+er+26), "EARTH — ALWAYS LOW, ALWAYS THERE", MUT, 24, "ma")
# horizontal sun + rays
sx, sy = 330, 880
for r, a in [(150,(90,60,25)),(105,(150,95,35)),(66,(230,160,70))]:
    d.ellipse([sx-r, sy-r, sx+r, sy+r], fill=a)
d.ellipse([sx-42, sy-42, sx+42, sy+42], fill=(255, 226, 170))
for ang in range(-38, 40, 9):
    x2 = sx + 1500*math.cos(math.radians(ang)); y2 = sy + 1500*math.sin(math.radians(ang))*0.55
    d.line([(sx+60, sy), (x2, y2)], fill=(120, 86, 40), width=3)
label(d, (120, 640), "THE HORIZONTAL SUN\nat the pole it circles the horizon\nand never climbs", AMBER, 30)
# rim slope terrain
pts = [(0,1180),(420,1060),(900,990),(1400,940),(1900,1010),(2480,1120),(2480,H),(0,H)]
d.polygon(pts, fill=REGD)
pts2 = [(0,1300),(500,1180),(1050,1110),(1600,1090),(2100,1170),(2480,1240),(2480,H),(0,H)]
d.polygon(pts2, fill=(38, 43, 56))
r = random.Random(11)
for _ in range(240):
    x = r.uniform(0, W); y = r.uniform(1030, 1620); s = r.uniform(3, 16)
    d.ellipse([x-s, y-s*0.35, x+s, y+s*0.35], fill=(r.randint(60,110),)*3)
# trench glow cut into slope (section band)
tx0, ty0, tx1, ty1 = 760, 1150, 1760, 1330
d.rounded_rectangle([tx0, ty0, tx1, ty1], 60, fill=(255, 196, 110))
d.rounded_rectangle([tx0+26, ty0+30, tx1-26, ty1-18], 44, fill=(255, 226, 170))
for i in range(9):  # vault ribs
    x = tx0 + 90 + i*105
    d.arc([x-58, ty0-6, x+58, ty1+40], 180, 360, fill=(140, 96, 44), width=7)
for i, x in enumerate(range(tx0+150, tx1-80, 130)):  # people + trees in street
    person(d, x, ty1-26, 74, (90, 60, 30))
    d.line([(x+52, ty1-26), (x+52, ty1-110)], fill=(70, 120, 70), width=6)
    d.ellipse([x+24, ty1-160, x+80, ty1-104], fill=(86, 150, 96))
label(d, ((tx0+tx1)//2, ty1+34), "THE COMMONS TRENCH — one shielded street, roofed in regolith, lit by mirrors", AMBER, 30, "ma")
# solar masts on rim
for mx, my in [(980, 968), (1330, 928), (1680, 962)]:
    d.line([(mx, my), (mx, my-240)], fill=GREY, width=8)
    d.polygon([(mx-95, my-300), (mx+95, my-262), (mx+95, my-208), (mx-95, my-246)], fill=(52, 84, 130), outline=TEAL)
    d.line([(mx, my-240), (mx, 1160)], fill=(200, 150, 80), width=3)
label(d, (1330, 545), "HELIOSTAT + PV MASTS track the circling sun", TEAL, 28, "ma")
# habitat pods half-buried
for px, py in [(560, 1085), (1960, 1065)]:
    d.pieslice([px-130, py-95, px+130, py+95], 180, 360, fill=(210, 214, 222))
    d.rectangle([px-130, py-4, px+130, py+16], fill=REG)
    for wx in (-70, 0, 70):
        d.ellipse([px+wx-14, py-58, px+wx+14, py-30], fill=AMBER)
text(d, (110, 96), "UMBRA COMMONS", 118, INK, bold=True)
text(d, (114, 232), "A shadow street for the lunar south pole", 46, AMBER)
text(d, (114, 300), "Shackleton Crater rim · 89.9°S · one site, three phases, three scales", 32, MUT)
footer(d, "01 · HERO — the settlement is a street before it is a base")
im.save("boards/01-hero.png")

# ---------- 02 SITE / NETWORK ----------
im, d = canvas(); header(d, 2, "One site: the rim between light and ice",
    "Network scale — Shackleton rim, lunar south pole. Sunlit ridge and permanently shadowed ice within one cableway ride.")
cx, cy = 1050, 1010
for rr, col in [(560,(44,50,66)),(470,(56,63,80)),(380,(70,77,94)),(285,(40,46,60))]:
    d.ellipse([cx-rr, cy-rr*0.72, cx+rr, cy+rr*0.72], fill=col)
d.ellipse([cx-240, cy-172, cx+240, cy+172], fill=(16, 20, 32))
label(d, (cx, cy-30), "SHACKLETON", INK, 40, "ma"); label(d, (cx, cy+22), "permanently shadowed floor · water ice", TEAL, 27, "ma")
label(d, (cx-330, cy-300), "illuminated rim ridge —\nnear-continuous sunlight", AMBER, 27, "ma")
# settlement node on rim (top), landing pad, solar field, ice mine
nodes = [((cx+60, cy-392), AMBER, "UMBRA COMMONS\ntrench + habitats"),
         ((cx+640, cy-470), TEAL, "LANDING PADS ×3\n2.1 km — blast & dust standoff"),
         ((cx-660, cy-430), TEAL, "PV + HELIOSTAT FIELD\nvertical panels, azimuth-tracking"),
         ((cx-120, cy+120), (150,200,255), "ICE MINE (PSR)\nteleoperated, no crew in shadow"),
         ((cx+700, cy+260), TEAL, "COMMS + NAV BEACONS\nEarth line-of-sight from rim"),
         ((cx-720, cy+330), TEAL, "REGOLITH QUARRY + SINTERING\nshielding made on site")]
for (x, y), col, s in nodes:
    d.ellipse([x-20, y-20, x+20, y+20], fill=col)
    d.ellipse([x-34, y-34, x+34, y+34], outline=col, width=3)
    label(d, (x, y+52), s, INK, 27, "ma")
# cableway + road
d.line([(cx+60, cy-392), (cx-120, cy+120)], fill=AMBER, width=5)
label(d, (cx-190, cy-150), "cableway\ninto shadow", AMBER, 26)
d.line([(cx+60, cy-392), (cx+640, cy-470)], fill=GREY, width=4)
d.line([(cx+60, cy-392), (cx-660, cy-430)], fill=GREY, width=4)
d.line([(cx+60, cy-392), (cx-720, cy+330)], fill=GREY, width=4)
# sun azimuth ring
for ang in range(0, 360, 30):
    x = cx + 760*math.cos(math.radians(ang)); y = cy + 545*math.sin(math.radians(ang))
    d.ellipse([x-9, y-9, x+9, y+9], fill=AMBER)
label(d, (cx, 268), "sun azimuth over one lunar day — light arrives horizontally, from every direction in turn", MUT, 28, "ma")
# right rail facts
rx = 1960
facts = [("WHY HERE", "Rim points see sunlight ~90% of\nthe lunar day; the shadowed floor\nbelow holds water ice. Light and\nwater, the two currencies of a\nsettlement, sit 1.5 km apart\nvertically stacked."),
         ("SITE RULES", "· No crew works inside the PSR\n· Pads keep 2 km dust standoff\n· All surface routes bermed\n· Earth visible from the rim:\n  comms without a relay satellite")]
y = 330
for t, b in facts:
    text(d, (rx, y), t, 32, AMBER, bold=True); text(d, (rx, y+52), b, 29, INK, spacing=10); y += 430
footer(d, "02 · NETWORK SCALE — infrastructure first, addresses second")
im.save("boards/02-site.png")

# ---------- 03 BUILDING SECTION ----------
im, d = canvas(); header(d, 3, "The building: a street with a roof of Moon",
    "Building scale — cross-section of the Commons Trench. 3 m of regolith does the shielding; mirrors do the daylighting.")
# ground
d.rectangle([110, 1180, W-110, 1560], fill=REGD)
for x in range(150, W-150, 90):
    d.line([(x, 1210), (x+40, 1260)], fill=LINE, width=3)
label(d, (140, 1490), "REGOLITH — excavated, sintered into vault segments, backfilled 3.0 m over the crown", MUT, 27)
# trench vault
vx0, vy, vx1 = 430, 1180, 2050
d.pieslice([vx0, 520, vx1, 1180+330], 180, 360, fill=(255, 214, 150))
d.pieslice([vx0+70, 600, vx1-70, 1180+260], 180, 360, fill=(250, 238, 214))
for i in range(7):
    x = vx0 + 180 + i*215
    d.arc([x-105, 560, x+105, 1180+300], 185, 355, fill=(196, 140, 74), width=8)
# street floor + interior
d.rectangle([vx0+70, 1150, vx1-70, 1180], fill=(150, 110, 70))
for x in range(640, 1900, 210):
    person(d, x, 1150, 150, (70, 60, 55))
for x in (760, 1240, 1720):
    d.line([(x, 1150), (x, 940)], fill=(80, 130, 80), width=9)
    d.ellipse([x-62, 800, x+62, 950], fill=(96, 160, 104))
# habitat pods plugging into walls
for px, flip in [(300, 1), (2180, -1)]:
    d.rounded_rectangle([px-190, 880, px+190, 1180], 70, fill=(216, 220, 228))
    for i in range(3):
        d.ellipse([px-120+i*90, 960, px-70+i*90, 1010], fill=AMBER)
    label(d, (px, 1210), "HABITAT POD", INK, 26, "ma")
    label(d, (px, 1252), "inflatable, replaceable", MUT, 24, "ma")
# light pipes from heliostats
for mx in (760, 1240, 1720):
    d.line([(mx, 300), (mx, 640)], fill=GREY, width=10)
    d.polygon([(mx-110, 300), (mx+110, 252), (mx+110, 196), (mx-110, 244)], fill=(52, 84, 130), outline=TEAL)
    d.line([(mx, 330), (mx, 800)], fill=(255, 190, 90), width=5)
label(d, (1240, 300), "", INK, 28, "ma")
label(d, (1240, 330), "heliostat masts feed light pipes — daylight without windows in the shield", TEAL, 28, "ma")
# dimension annotations
d.line([(vx0, 1330), (vx1, 1330)], fill=AMBER, width=3)
for x in (vx0, vx1): d.line([(x, 1312), (x, 1348)], fill=AMBER, width=3)
label(d, (1240, 1352), "trench span 18 m · length grows 60 m (Y1) → 420 m (Y20) by adding vault segments", AMBER, 28, "ma")
label(d, (140, 560), "3.0 m regolith\noverburden\n≈ radiation &\nmicrometeorite\nshield", MUT, 27)
label(d, (2210, 560), "sintered regolith\nvault segments\nrobot-placed,\nno crew EVA\nfor structure", MUT, 27)
footer(d, "03 · BUILDING SCALE — cliff dwellings, inverted: homes plug into a civic street")
im.save("boards/03-building.png")

# ---------- 04 HUMAN / MACHINE ----------
im, d = canvas(); header(d, 4, "Daily life at 1/6 g, under a circling sun",
    "Human & machine scale — inside the trench: market stalls, greenhouse wall, suitports, and the robots that keep dust outside.")
# interior perspective: floor, walls converging
d.polygon([(110,1560),(2370,1560),(1720,760),(760,760)], fill=(58, 50, 44))
d.polygon([(110,260),(760,760),(760,1560),(110,1560)], fill=(84, 74, 64))
d.polygon([(2370,260),(1720,760),(1720,1560),(2370,1560)], fill=(74, 66, 58))
d.rectangle([760, 560, 1720, 760], fill=(255, 224, 170))
label(d, (1240, 632), "far end: greenhouse wall, mirror-lit", (120, 84, 40), 30, "ma")
for i in range(5):  # vault ribs in perspective
    t = i/4; x0 = 110 + 650*t; x1 = 2370 - 650*t; y = 260 + 500*t
    d.arc([x0, y-60, x1, y+620*(1-t*0.35)], 180, 360, fill=(196, 150, 92), width=6)
# stalls left, suitports right
for i, y in enumerate((980, 1160, 1360)):
    x = 300 + i*60
    d.rectangle([x, y, x+330, y+120], fill=(150, 96, 60))
    d.polygon([(x-20, y), (x+350, y), (x+290, y-70), (x+40, y-70)], fill=TEAL if i%2 else AMBER)
label(d, (300, 880), "MARKET + WORKSHOP STALLS", INK, 28)
for i, y in enumerate((940, 1130, 1340)):
    x = 1960 - i*40
    d.rounded_rectangle([x, y, x+230, y+170], 40, fill=(216, 220, 228))
    d.ellipse([x+70, y+26, x+160, y+96], fill=(40, 50, 70))
label(d, (1880, 845), "SUITPORTS — suits stay outside,\ndust stays outside", INK, 28)
# people + rover centre
for x, y, h in [(900,1420,240),(1120,1330,200),(1330,1450,255),(1520,1280,180),(1010,1200,150)]:
    person(d, x, y, h, (240, 236, 228))
# small logistics robot
rx, ry = 1620, 1420
d.rounded_rectangle([rx-110, ry-120, rx+110, ry-30], 26, fill=TEAL)
for wx in (-70, 0, 70): d.ellipse([rx+wx-26, ry-52, rx+wx+26, ry], fill=(30,34,44))
d.line([(rx, ry-120), (rx, ry-190)], fill=TEAL, width=8)
d.ellipse([rx-24, ry-228, rx+24, ry-180], fill=AMBER)
label(d, (rx, ry+22), "porter robot", MUT, 25, "ma")
label(d, (1240, 1520), "1.8 m ceiling rhythm · handrails for 1/6 g gait · acoustic softening in sintered tile", MUT, 27, "ma")
footer(d, "04 · HUMAN / MACHINE SCALE — dignity is a floor plan, not a slogan")
im.save("boards/04-human.png")

# ---------- 05 PHASES ----------
im, d = canvas(); header(d, 5, "Three phases, one street that lengthens",
    "Year 1 / Year 10 / Year 20 — the trench grows segment by segment; nothing built early is demolished later.")
phases = [
    ("YEAR 1", "OUTPOST", 8, "60 m", [(0,0),(1,0)], AMBER,
     [("Population", "8 rotating crew"), ("Pressurised volume", "520 m³"),
      ("Power", "140 kW (2×40 kWe fission + PV)"), ("Landed mass, cumulative", "96 t"),
      ("Local mass moved", "1,800 t regolith"), ("Water from ice", "12 t / yr")]),
    ("YEAR 10", "VILLAGE", 64, "210 m", [(0,0),(1,0),(2,0),(0,1),(2,1)], TEAL,
     [("Population", "64 residents"), ("Pressurised volume", "7,800 m³"),
      ("Power", "1.1 MW (fission + PV field)"), ("Landed mass, cumulative", "540 t"),
      ("Local mass moved", "38,000 t regolith"), ("Water from ice", "140 t / yr")]),
    ("YEAR 20", "TOWN", 240, "420 m + branch", [(x,y) for x in range(4) for y in range(2)]+[(1,2),(2,2)], (150,200,255),
     [("Population", "240 residents"), ("Pressurised volume", "31,000 m³"),
      ("Power", "3.8 MW (3 fission units + PV)"), ("Landed mass, cumulative", "1,150 t"),
      ("Local mass moved", "160,000 t regolith"), ("Water from ice", "420 t / yr")]),
]
for i, (yr, name, pop, length, cells, col, rows) in enumerate(phases):
    x0 = 110 + i*790
    text(d, (x0, 270), yr, 46, col, bold=True)
    text(d, (x0+230, 282), name, 34, INK, bold=True)
    label(d, (x0, 345), f"trench length {length} · pop. {pop}", MUT, 28)
    # mini plan: street bar + pods
    d.rounded_rectangle([x0, 500, x0+700, 590], 40, fill=(255, 214, 150))
    label(d, (x0+350, 528), "COMMONS TRENCH", (120, 84, 40), 26, "ma")
    for (gx, gy) in cells:
        px = x0 + 60 + gx*165; py = 630 + gy*130 if gy else 405
        if gy == 0: py = 405
        d.rounded_rectangle([px, py, px+130, py+78], 30, fill=(216, 220, 228))
    y = 1010
    for k, v in rows:
        label(d, (x0, y), k, MUT, 27); text(d, (x0, y+38), v, 30, INK, bold=True); y += 92
    if i < 2:
        text(d, (x0+725, 640), "›", 90, AMBER, anchor="ma", bold=True)
label(d, (1240, 1590), "Estimates are order-of-magnitude planning figures: ~55–130 m³ pressurised volume and 16–18 kW per resident, industry included.",
      MUT, 27, "ma")
footer(d, "05 · PHASES — growth by addition, never by replacement")
im.save("boards/05-phases.png")

# ---------- 06 SYSTEMS ----------
im, d = canvas(); header(d, 6, "Closed loops, open street",
    "Life-support and infrastructure as urban utilities — metered, maintainable from inside, sized per phase.")
boxes = [
    (150, 330, "POWER", "Fission baseload (40 kWe units)\n+ vertical PV on rim masts\n+ regenerative fuel cells for\nthe ~10% dark intervals", AMBER),
    (900, 330, "WATER", "PSR ice → cableway → melt &\npurify → drinking, greenhouse,\nradiation water-wall, propellant\nfeedstock (later phases)", (150,200,255)),
    (1650, 330, "AIR & FOOD", "Greenhouse wall + algae racks\nclose O₂/CO₂; ~60% calories\nlocal by Y10, protein imported\nuntil Y20 aquaponics", TEAL),
    (150, 950, "THERMAL", "Waste heat → trench floor &\ngreenhouse; radiators in\npermanent shade on the\ncrater-facing slope", AMBER),
    (900, 950, "WASTE & MAKING", "Sintering yard turns regolith\n+ waste glass into vault\nsegments, tiles, spare parts;\nmetal printing from Year 10", TEAL),
    (1650, 950, "DATA & GOVERNANCE", "Settlement runs on an open\nutility ledger: air, water,\npower and volume are metered\ncommons, audited by residents", (150,200,255)),
]
for x, y, t, b, col in boxes:
    d.rounded_rectangle([x, y, x+680, y+480], 28, outline=LINE, width=3)
    d.rectangle([x, y, x+680, y+14], fill=col)
    text(d, (x+36, y+44), t, 38, col, bold=True)
    text(d, (x+36, y+120), b, 30, INK, spacing=12)
for (x1,y1,x2,y2) in [(830,570,900,570),(1580,570,1650,570),(830,1190,900,1190),(1580,1190,1650,1190),
                      (490,810,490,950),(1240,810,1240,950),(1990,810,1990,950)]:
    d.line([(x1,y1),(x2,y2)], fill=AMBER, width=5)
    d.ellipse([x2-10,y2-10,x2+10,y2+10], fill=AMBER)
footer(d, "06 · SYSTEMS — every loop has a street address and a maintenance hatch")
im.save("boards/06-systems.png")

# ---------- 07 CONSTRUCTION & RISK ----------
im, d = canvas(); header(d, 7, "Built by robots, repaired by neighbours",
    "Construction sequence and failure posture — crew arrives to a shielded street, not a construction site.")
steps = [("1 · SURVEY", "Orbiters + rim rovers map\nillumination, ice, bearing\nstrength for one lunar year."),
         ("2 · DIG", "Teleoperated excavators cut\nthe trench and berm the\nlanding-pad road."),
         ("3 · VAULT", "Sintered segments placed by\ngantry; 3 m regolith backfill.\nNo crew on the surface yet."),
         ("4 · PLUG IN", "Inflatable pods dock to the\nstreet wall; utilities connect\nfrom inside the shield."),
         ("5 · MOVE IN", "First crew of 8 arrives to a\nlit, pressurised street —\nthen lengthens it.")]
for i, (t, b) in enumerate(steps):
    x = 110 + i*462
    d.rounded_rectangle([x, 330, x+420, 760], 26, outline=LINE, width=3)
    text(d, (x+32, 372), t, 34, AMBER, bold=True)
    text(d, (x+32, 450), b, 28, INK, spacing=11)
    if i < 4: text(d, (x+430, 500), "›", 64, TEAL, bold=True)
risks = [("SOLAR STORM", "The street is the shelter: 3 m regolith overhead, water-wall at both ends, 72 h consumables in the trench core."),
         ("DUST", "Suitports + bermed roads + pads 2 km away; no suit ever enters a living space."),
         ("POWER LOSS", "Fission baseload is independent of sunlight; any single unit can carry life support alone."),
         ("ISOLATION", "A real street — market, workshop, greenhouse, neighbours — is the countermeasure to confinement, designed in from Year 1.")]
y = 860
for t, b in risks:
    text(d, (110, y), t, 32, TEAL, bold=True)
    text(d, (640, y+2), b, 30, INK)
    y += 150
footer(d, "07 · CONSTRUCTION & RISK — safety as urban form")
im.save("boards/07-build.png")
print("boards done")
