#!/usr/bin/env python3
"""Assemble Umbra Commons entry PDF: 7 boards + description + citations."""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 2480, 1754
BG=(10,13,20); INK=(238,240,244); MUT=(168,178,196); AMBER=(255,180,84); TEAL=(127,212,193); LINE=(70,80,100)
F="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"; FB="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FM="/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
def font(p,s): return ImageFont.truetype(p,s)

DESCRIPTION = """Umbra Commons is a lunar settlement organised as a single shielded street. On the illuminated rim of Shackleton Crater, where sunlight arrives almost horizontally and circles the horizon through the lunar day, teleoperated machines excavate a trench into the rim slope, roof it with sintered-regolith vault segments, and bury it under three metres of regolith. Inside is the Commons Trench: an 18-metre-span civic street — market, workshop, greenhouse wall, school corner, clinic — lit not by windows in the shield but by heliostat masts on the rim that track the circling sun and pipe daylight underground. Homes, laboratories and storage are inflatable pods that plug into the street wall like cliff dwellings; they can be replaced, upgraded or moved without ever opening the shield.

The site stacks the two currencies of a settlement within reach of each other. The rim sees sunlight for roughly ninety percent of the lunar day and keeps Earth in view for communications; below it, the permanently shadowed crater floor holds water ice, mined teleoperated and hauled up by cableway so no crew member works in permanent darkness. Landing pads sit two kilometres away behind berms, keeping blast and dust off the street; suitports keep suits — and dust — outside living space entirely.

Growth is by addition, never replacement. In Year 1, eight rotating crew occupy a 60-metre trench and two pods (520 m³ pressurised, 140 kW from two 40 kWe fission units plus photovoltaics, 96 t landed). By Year 10 the street is 210 metres long and 64 residents live in 7,800 m³ on 1.1 MW, with sixty percent of calories grown against the greenhouse wall. By Year 20, 240 residents inhabit 31,000 m³ along a 420-metre street and one branch, powered by 3.8 MW, while over eighty-five percent of construction mass is local regolith. At every phase the street is also the storm shelter: three metres of Moon overhead, water-walls at both ends, seventy-two hours of consumables in its core.

What this contributes to lunar urbanism is a unit of growth that is social before it is technical. Bases add modules; towns add street. By making the first built thing a shared, daylit, walkable commons — metered as an open utility ledger of air, water, power and volume that residents audit themselves — Umbra Commons treats dignity, neighbours and daylight as infrastructure, sized and shielded with the same rigour as its fission reactors."""

CITATIONS = [
 "Colaprete, A. et al. (2010). Detection of water in the LCROSS ejecta plume. Science, 330, 463–468.",
 "Li, S. et al. (2018). Direct evidence of surface exposed water ice in the lunar polar regions. PNAS, 115, 8907–8912.",
 "Mazarico, E. et al. (2011). Illumination conditions of the lunar polar regions using LOLA topography. Icarus, 211, 1066–1081.",
 "Spudis, P. D. (1996). The Once and Future Moon. Smithsonian Institution Press.",
 "Benaroya, H. (2018). Building Habitats on the Moon: Engineering Approaches to Lunar Settlements. Springer / Praxis.",
 "Häuplik-Meusburger, S. (2011). Architecture for Astronauts: An Activity-Based Approach. Springer.",
 "Häuplik-Meusburger, S. & Bannova, O. (2016). Space Architecture Education for Engineers and Architects. Springer.",
 "Foster + Partners / European Space Agency (2013). Lunar Habitation: 3D-printed regolith habitat concept study.",
 "NASA (2020). Artemis Plan: NASA's Lunar Exploration Program Overview. NASA Headquarters.",
 "NASA (2022). Fission Surface Power project: 40 kWe-class lunar surface reactor development.",
 "ICON (2020). Project Olympus: off-world construction system for lunar surface structures.",
 "Cohen, M. M. & Kennedy, K. J. (1997). Habitats and surface construction technology and development. AIAA Space Programs and Technologies Conference.",
]

def text_page(title, sub, paragraphs, footer_s):
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    d.multiline_text((110, 78), "08" if "Description" in title else "09", font=font(FM, 40), fill=AMBER)
    d.multiline_text((200, 70), title, font=font(FB, 54), fill=INK)
    d.multiline_text((202, 142), sub, font=font(F, 32), fill=MUT)
    d.line([(110, 205), (W-110, 205)], fill=LINE, width=2)
    y = 300
    for p in paragraphs:
        for line in textwrap.wrap(p, width=104):
            d.multiline_text((200, y), line, font=font(F, 37), fill=INK)
            y += 56
        y += 34
    d.multiline_text((110, H-92), footer_s, font=font(F, 27), fill=MUT)
    d.multiline_text((W-110, H-92), "UMBRA COMMONS · SHACKLETON RIM", font=font(FM, 27), fill=MUT, anchor="ra")
    return im

words = len(DESCRIPTION.split())
print("description words:", words)
assert words <= 500

pages = [Image.open(f"boards/0{i}-{n}.png") for i, n in
         [(1,"hero"),(2,"site"),(3,"building"),(4,"human"),(5,"phases"),(6,"systems"),(7,"build")]]
pages.append(text_page("Project description", f"Umbra Commons — {words} words (limit 500)",
                       DESCRIPTION.split("\n\n"), "08 · DESCRIPTION"))
pages.append(text_page("Citations addendum", "Prior work acknowledged — one page, outside the word count",
                       CITATIONS, "09 · CITATIONS"))
pages[0].save("Umbra-Commons_Aurelia-Prize-2027.pdf", save_all=True,
              append_images=pages[1:], resolution=200.0)
open("description.txt", "w").write(DESCRIPTION + f"\n\n[{words} words]\n")
print("pdf pages:", len(pages))
