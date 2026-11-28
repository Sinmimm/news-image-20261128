#!/usr/bin/env python3
"""Draw the news-image-20261128 front page: one 1024x1024 PNG.

Fifty verified stories from Saturday 28 November 2026, laid out as a
newspaper front page: masthead, region and field tallies, a UTC timeline,
four hero panels, eleven grid panels, thirty-five numbered briefs, a world
map with numbered pins, and a date-check box for stories left out.

Deterministic: stdlib + Pillow only, no network, no clock, no randomness.
Run:  python3 compose_frontpage.py   -> writes entry.png beside this file.
"""

import hashlib
import os
from collections import Counter

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

W, H = 1024, 1024
MARGIN = 14

# ---------------------------------------------------------------- palette
PAPER = (247, 241, 222)
PAPER_DARK = (238, 230, 205)
INK = (26, 26, 26)
NAVY = (20, 38, 77)
NAVY_LIGHT = (36, 58, 105)
CRIMSON = (163, 18, 31)
GOLD = (201, 162, 39)
GOLD_SOFT = (232, 205, 110)
TEAL = (15, 107, 92)
GREY = (107, 107, 107)
RULE = (190, 178, 148)
CARD = (255, 252, 242)
SEA = (214, 228, 232)
LAND = (226, 214, 178)
LAND_LINE = (150, 132, 92)

TRUST_FILL = {
    "OFFICIAL": (15, 107, 44),
    "REPORTED": (29, 79, 156),
    "ON RECORD": (107, 63, 160),
    "CLAIM": (163, 18, 31),
}

# ---------------------------------------------------------------- fonts
FONT_DIR = "/usr/share/fonts/truetype/liberation/"
SERIF = FONT_DIR + "LiberationSerif-Regular.ttf"
SERIF_B = FONT_DIR + "LiberationSerif-Bold.ttf"
SERIF_I = FONT_DIR + "LiberationSerif-Italic.ttf"
SANS = FONT_DIR + "LiberationSans-Regular.ttf"
SANS_B = FONT_DIR + "LiberationSans-Bold.ttf"
SANS_I = FONT_DIR + "LiberationSans-Italic.ttf"


def f(path, size):
    return ImageFont.truetype(path, size)


# ---------------------------------------------------------------- data
# Panels 1-15. Headlines, decks, numbers, trust labels and sources are the
# verified facts from STORIES.md; scenes are drawn, never photographed.
PANELS = [
    dict(n=1, region="E. EUROPE", field="War & security", trust="CLAIM",
         head="A night of drones: Moscow puts its tally at 1,246",
         deck="Russia said its defences brought down 1,246 Ukrainian drones "
              "overnight; Ukraine said 141 of the 162 drones Russia sent were downed or jammed.",
         why="The biggest claimed drone tally of the war, on both sides at once.",
         src="Russian Defence Ministry via Reuters; Ukrainian Air Force via AP",
         scene="drones", lat=50.45, lon=30.52),
    dict(n=2, region="EAST ASIA", field="Elections", trust="OFFICIAL",
         head="Taiwan's voters split the map: opposition 11, ruling party 10",
         deck="The KMT took 11 of 22 mayor and county races and the DPP 10, "
              "doubling its 2022 haul; the KMT held Taipei.",
         why="The ruling party gained ground, but the opposition kept the capital.",
         src="Taiwan Central Election Commission",
         scene="taiwan", lat=23.7, lon=121.0),
    dict(n=3, region="OCEANIA", field="Elections", trust="REPORTED",
         head="Victoria turns: Labor out after 12 years, Wilson to lead",
         deck="The Liberal-National Coalition swept Victoria; Jess Wilson, 36, "
              "becomes the state's first elected woman premier.",
         why="A 12-year government fell, and its premier lost his own seat.",
         src="ABC News projection; AAP",
         scene="victoria", lat=-37.81, lon=144.96),
    dict(n=4, region="SOUTH ASIA", field="Disaster", trust="OFFICIAL",
         head="Explosion beside a school in Kunar kills 10, hurts 110",
         deck="A blast from a mining explosives depot next to a school in "
              "Asadabad killed 10 people, most of them children, and wounded 110.",
         why="An accident, not an attack - blamed on negligence at the depot.",
         src="Taliban Interior Ministry via CNN / AP",
         scene="school", lat=34.87, lon=71.15),
    dict(n=5, region="SE ASIA", field="War & security", trust="REPORTED",
         head="Wedding party bombed in Myanmar: 21 dead, five of them children",
         deck="A military airstrike hit a house in Moe Bye where a wedding for "
              "two displaced people was being prepared; 40-plus were wounded.",
         src="AFP, citing witnesses and the Nway Oo Yaung Chi Foundation",
         scene="wedding", lat=19.62, lon=97.08),
    dict(n=6, region="MIDDLE EAST", field="War & security", trust="OFFICIAL",
         head="Riyadh's defences stop two Houthi missiles in a day",
         deck="Saudi air defences intercepted a cruise missile headed for Riyadh "
              "and a ballistic missile aimed at Al-Shuqaiq; no civilian injuries.",
         src="Saudi Press Agency, coalition spokesman",
         scene="intercept", lat=24.63, lon=46.72),
    dict(n=7, region="N. AMERICA", field="Science", trust="OFFICIAL",
         head="A 5.0 tremor shakes Los Angeles from off the beach",
         deck="The quake struck 3.7 miles off Manhattan Beach at 9:30 a.m. PT; "
              "ceiling tiles fell at LAX and a second tremor of about 4.5 followed.",
         src="USGS via CNN",
         scene="quake", lat=33.85, lon=-118.40),
    dict(n=8, region="LATIN AMERICA", field="Courts", trust="OFFICIAL",
         head="Sea court votes 18-3 against halting Falklands oil drilling",
         deck="The Law of the Sea tribunal refused Argentina's request to suspend "
              "the Sea Lion project, ruling the dispute turns on sovereignty.",
         src="ITLOS order; UN News",
         scene="gavel", lat=-51.70, lon=-57.85),
    dict(n=9, region="EAST ASIA", field="Tech", trust="REPORTED",
         head="Korea breaks ground on a gigawatt AI campus on its east coast",
         deck="GS Group began the first 1.2 GW phase of its Donghae AI "
              "data-centre campus; the full 2.4 GW build is put at about $22.4bn.",
         src="AJU Press, citing the Ministry of Science and ICT",
         scene="datacentre", lat=37.52, lon=129.11),
    dict(n=10, region="SE ASIA", field="Disasters", trust="REPORTED",
         head="A 7.7 quake off Flores kills at least 47 in Indonesia",
         deck="The shallow quake struck off Flores shortly before 05:00 local "
              "time on Saturday, collapsing buildings and cutting the "
              "Trans-Flores highway.",
         src="The Reporter 24",
         scene="flores", lat=-8.65, lon=120.00),
    dict(n=11, region="EAST ASIA", field="Sport", trust="REPORTED",
         head="Malinin steadies himself to take the NHK Trophy in Tokyo",
         deck="The American won with 305.31 points despite doubling his opening "
              "planned quadruple flip, landing four quads later in the programme.",
         src="Reuters",
         scene="skater", lat=35.68, lon=139.69),
    dict(n=12, region="EUROPE", field="Football", trust="REPORTED",
         head="Brentford end 89 years of hurt with four goals at Old Trafford",
         deck="Wilson scored twice as Brentford beat Manchester United 4-0, "
              "their first win there since 13 February 1937; United stayed 19th.",
         src="Reuters; Brentford FC",
         scene="stadium", lat=53.46, lon=-2.29),
    dict(n=13, region="AFRICA", field="Elections", trust="OFFICIAL",
         head="More than 24 million Algerians vote for local councils",
         deck="Voters chose municipal and provincial councils; turnout reached "
              "21.9% for communes and 20.9% for provinces by 4 p.m.",
         src="National Independent Authority for Elections via Algeria Press Service",
         scene="ballot", lat=36.75, lon=3.06),
    dict(n=14, region="MIDDLE EAST", field="Politics", trust="ON RECORD",
         head="Netanyahu offers his rival the first turn as premier",
         deck="Facing the loss of power, Netanyahu said he would let Gadi "
              "Eisenkot serve first in a rotating unity government, with "
              "himself as alternate.",
         src="Reuters; CNN",
         scene="podiums", lat=31.95, lon=34.85),
    dict(n=15, region="N. AMERICA", field="Culture", trust="REPORTED",
         head="New York's centenary parade finally marches, two days late",
         deck="The 100th Macy's parade stepped off at 8:30 a.m. ET along its "
              "2.5-mile route, after a storm forced the first postponement in "
              "its history.",
         src="WSJ; Weather.com",
         scene="balloons", lat=40.71, lon=-74.01),
]

BRIEFS = [
    (16, "Rescue ends at Nizhyn factory: toll confirmed at seven dead", "AP"),
    (17, "Daylight strike knocks out power sites in Kyiv", "Ukrinform"),
    (18, "Kyiv says it hit the same Russian refinery twice in a week", "SBU"),
    (19, "Kyiv admits its Libya ship strike was not cleared with allies", "Reuters"),
    (20, "Taiwan voters back a return to nuclear power", "CEC"),
    (21, "Two migrants found dead as Greece pulls about 1,000 off Crete", "Reuters"),
    (22, "Independence Day protest in Tirana turns violent; 30 hurt", "Reuters"),
    (23, "Spain falls silent before a snap election that could end Sánchez", "AFP"),
    (24, "Thousands march in Tbilisi on two years of pro-EU protests", "OC Media"),
    (25, "Bitcoin slips back below $60,000 as the sell-off drags on", "KuCoin"),
    (26, "Ether sinks toward $1,660 as exchange reserves swell", "FXStreet"),
    (27, "A once-daily pill now rivals cholesterol injections, review finds", "ScienceDaily"),
    (28, "Russell beats champion team-mate Antonelli to Qatar pole", "Formula 1"),
    (29, "Shin Jia overturns the home favourite to take women's NHK gold", "AJU Press"),
    (30, "German pair and American dancers complete the NHK podium", "Reuters"),
    (31, "Alcaraz seals Spain's return to the Davis Cup final", "AP"),
    (32, "All Blacks answer last week's hammering by downing England 26–8", "Sky Sports"),
    (33, "Wales run in six tries to sweep Japan aside 40–10", "Reuters"),
    (34, "184,000 still without power as storm clean-up begins", "PowerOutage.us"),
    (35, "El Niño rains burst rivers across Peru and Ecuador", "Daily Fox News"),
    (36, "Sudanese army says it has retaken Samsour in Blue Nile", "Middle East Monitor"),
    (37, "Colombian police raid a Pasto workshop printing drone parts", "El Pais"),
    (38, "South Africa buries former deputy president Mlambo-Ngcuka", "The Presidency"),
    (39, "Nigeria runs a nationwide mock voter accreditation test", "INEC"),
    (40, "Lagos West senator Idiat Adebule dies, aged 56", "BusinessDay"),
    (41, "Armed men board a ship in the Gulf of Aden, then leave", "UKMTO"),
    (42, "Tehran warns Baghdad not to become a tool of US policy", "Reuters"),
    (43, "Eight countries press the Palestinian Authority to vote by early 2027", "Reuters"),
    (44, "Board of Peace warns Netanyahu it could hand back its Gaza mandate", "The Insight"),
    (45, "Seoul's spy agency watches for signs of a Kim trip to China", "JoongAng Daily"),
    (46, "Ethiopian forces escort about 300 Kenyan trucks home", "Borkena"),
    (47, "Brazil extends its R$2.12 diesel subsidy for another month", "Devdiscourse"),
    (48, "Rangers snatch a late 2-1 win over Falkirk to go top", "Sky Sports"),
    (49, "Australia drop veteran spinner Nathan Lyon for the NZ Tests", "AP"),
    (50, "Russian drone hits a bus in Bryansk region, wounding nine", "Reuters"),
]

# Field of every brief (16-50), in order; panels carry their own field.
BRIEF_FIELDS = [
    "War & security", "War & security", "War & security", "Diplomacy",
    "Elections", "Migration", "Politics", "Elections", "Politics",
    "Markets", "Markets", "Health", "Motorsport", "Sport", "Sport",
    "Sport", "Sport", "Sport", "Weather", "Disasters", "War & security",
    "Justice", "Obituary", "Elections", "Obituary", "Maritime",
    "Diplomacy", "Diplomacy", "Diplomacy", "Security", "Trade", "Economy",
    "Football", "Cricket", "War & security",
]

UTC_EVENTS = [
    ("05:00", "Flores 7.7 quake (local)"),
    ("~10:00", "Kunar school blast (local)"),
    ("13:30 UTC", "Macy's parade steps off"),
    ("15:00 UTC", "Algeria turnout 21.9%"),
    ("17:30 UTC", "LA 5.0 quake"),
    ("17:55 UTC", "184,000 still dark"),
]

NUMBERS = [
    ("1,246", "drones claimed downed"),
    ("10 of 22", "DPP posts in Taiwan"),
    ("50 of 88", "Victoria seats, Coalition (proj.)"),
    ("10", "dead in Kunar blast"),
    ("7.7", "Flores quake magnitude"),
    ("305.31", "Malinin's winning points"),
    ("$22.4bn", "Donghae AI campus cost"),
]

DATE_CHECK = [
    "Spain votes Sun 29 Nov - only its silent reflection day was Saturday.",
    "Nations final, France v South Africa, Sun 29 Nov - only Saturday's play-offs count.",
    "SpaceX USSF-380 launches Sun 29 Nov, 04:39 UTC. OPEC+ decides Sun 29 Nov.",
    "Gaza MSF clinic strike Fri 27 Nov - condemned Saturday, struck Friday.",
    "Bundestag budget Fri 27 Nov; Mackenzie verdict in Kenya Fri 27; Canada's Bill 21 ruling Fri 27.",
    "Pacific Archer disabled Thu 26, announced Fri 27; COP31 collapsed Sun 22 Nov.",
    "Malinin's short-programme record Fri 27 - only his win is Saturday; triple-star system first reported 19 Nov.",
    "US markets closed Saturday, so Friday closes are out; Peru helicopter crash Thu 26, confirmed Fri 27.",
    "Mecca pact meeting Fri 27 Nov, Islamabad.",
]

# ---------------------------------------------------------------- tallies
REGION_ORDER = ["EUROPE", "E. EUROPE", "MIDDLE EAST", "AFRICA",
                "SOUTH ASIA", "EAST ASIA", "SE ASIA", "OCEANIA",
                "N. AMERICA", "LATIN AMERICA", "WORLD"]
REGION_TALLY = {"EUROPE": 7, "E. EUROPE": 6, "MIDDLE EAST": 7, "AFRICA": 7,
                "SOUTH ASIA": 1, "EAST ASIA": 7, "SE ASIA": 2, "OCEANIA": 3,
                "N. AMERICA": 4, "LATIN AMERICA": 4, "WORLD": 2}


def compute_tallies():
    regions = Counter(p["region"] for p in PANELS)
    fields = Counter(p["field"] for p in PANELS)
    brief_regions = {
        16: "E. EUROPE", 17: "E. EUROPE", 18: "E. EUROPE", 19: "AFRICA",
        20: "EAST ASIA", 21: "EUROPE", 22: "EUROPE", 23: "EUROPE",
        24: "E. EUROPE", 25: "WORLD", 26: "WORLD", 27: "N. AMERICA",
        28: "MIDDLE EAST", 29: "EAST ASIA", 30: "EAST ASIA",
        31: "EUROPE", 32: "OCEANIA", 33: "EUROPE", 34: "N. AMERICA",
        35: "LATIN AMERICA", 36: "AFRICA", 37: "LATIN AMERICA",
        38: "AFRICA", 39: "AFRICA", 40: "AFRICA", 41: "MIDDLE EAST",
        42: "MIDDLE EAST", 43: "MIDDLE EAST", 44: "MIDDLE EAST",
        45: "EAST ASIA", 46: "AFRICA", 47: "LATIN AMERICA",
        48: "EUROPE", 49: "OCEANIA", 50: "E. EUROPE",
    }
    for n, r in brief_regions.items():
        regions[r] += 1
    for fld in BRIEF_FIELDS:
        fields[fld] += 1
    return regions, fields


# ---------------------------------------------------------------- helpers
def wrap(text, font, width):
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if font.getlength(trial) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(d, x, y, text, font, width, max_lines, color=INK,
                 line_h=None, ellipsis=True):
    lh = line_h or int(font.size * 1.22)
    lines = wrap(text, font, width)[:max_lines]
    for i, line in enumerate(lines):
        if ellipsis and i == max_lines - 1 and len(wrap(text, font, width)) > max_lines:
            while lines and font.getlength(line + " ...") > width:
                line = line.rsplit(" ", 1)[0] if " " in line else line[:-1]
            line = line + " ..."
        d.text((x, y + i * lh), line, font=font, fill=color)
    return y + len(lines) * lh


def pill(d, x, y, text, font, fill, fg=(255, 255, 255), pad_x=5, h=None):
    w = int(font.getlength(text)) + pad_x * 2
    hh = h or int(font.size * 1.7)
    d.rounded_rectangle([x, y, x + w, y + hh], radius=hh // 2, fill=fill)
    d.text((x + pad_x, y + (hh - font.size) // 2 - 1), text, font=font, fill=fg)
    return w


def chip(d, x, y, label, count, font, fg=INK):
    text = "%s %d" % (label, count)
    w = int(font.getlength(text)) + 12
    hh = 15
    d.rounded_rectangle([x, y, x + w, y + hh], radius=3,
                        outline=RULE, fill=CARD)
    d.text((x + 6, y + 2), text, font=font, fill=fg)
    return w

# ---------------------------------------------------------------- scenes
# Fifteen flat-vector scenes, one per panel. Simple shapes, readable small,
# no text inside the scenes. Each draws inside (x, y, w, h).

def _sky(d, x, y, w, h, top, bottom):
    for i in range(h):
        t = i / max(h - 1, 1)
        d.line([(x, y + i), (x + w, y + i)],
               fill=tuple(int(top[c] + (bottom[c] - top[c]) * t) for c in range(3)))


def scene_drones(d, x, y, w, h):
    _sky(d, x, y, w, h, (16, 24, 54), (52, 68, 110))
    import math as _m
    for sx, sy, r in [(0.12, 0.25, 1.5), (0.3, 0.12, 1.2), (0.55, 0.3, 1.5),
                      (0.78, 0.15, 1.2), (0.9, 0.4, 1.5), (0.42, 0.45, 1.0)]:
        d.ellipse([x + sx * w - r, y + sy * h - r, x + sx * w + r, y + sy * h + r],
                  fill=(255, 255, 220))
    for cx, cy, s in [(0.3, 0.55, 7), (0.62, 0.42, 6), (0.85, 0.62, 5)]:
        px, py = x + cx * w, y + cy * h
        d.line([(px - s, py), (px + s, py)], fill=(220, 220, 220), width=2)
        d.line([(px, py - s), (px, py + s)], fill=(220, 220, 220), width=2)
        d.ellipse([px - 2, py - 2, px + 2, py + 2], fill=(255, 200, 60))
        d.ellipse([px - s - 2, py - 2, px - s + 2, py + 2], fill=(200, 200, 200))
        d.ellipse([px + s - 2, py - 2, px + s + 2, py + 2], fill=(200, 200, 200))
    bx, by = x + 0.78 * w, y + 0.72 * h
    for r, col in [(9, (255, 120, 40)), (5, (255, 190, 60)), (2, (255, 240, 160))]:
        d.ellipse([bx - r, by - r, bx + r, by + r], fill=col)
    d.rectangle([x, y + h - 6, x + w, y + h], fill=(10, 16, 36))


def scene_taiwan(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(196, 222, 235))
    cx, cy, r = x + w * 0.30, y + h * 0.52, min(w, h) * 0.34
    import math as _m
    for rr, ndots, cols in ((r, 7, [(168, 18, 31), (30, 80, 160), (15, 107, 92),
                                    (201, 162, 39), (107, 63, 160),
                                    (168, 18, 31), (30, 80, 160)]),
                            (r * 0.62, 5, [(15, 107, 92), (201, 162, 39),
                                            (107, 63, 160), (168, 18, 31),
                                            (30, 80, 160)])):
        for i in range(ndots):
            ang = 165 - i * (150 / max(ndots - 1, 1))
            px = cx + rr * _m.cos(_m.radians(ang))
            py = cy - rr * 0.72 * _m.sin(_m.radians(ang))
            d.ellipse([px - 3, py - 3, px + 3, py + 3], fill=cols[i % len(cols)])
    d.arc([cx - r, cy - r * 0.72, cx + r, cy + r * 0.72], 180, 360,
          fill=(90, 90, 90), width=1)
    d.rectangle([cx - r - 4, cy, cx + r + 4, cy + 3], fill=(90, 90, 90))
    bx, by = x + w * 0.72, y + h * 0.55
    d.polygon([(bx, by - 12), (bx + 16, by - 12), (bx + 13, by + 12),
               (bx + 3, by + 12)], fill=(168, 18, 31))
    d.rectangle([bx + 4, by - 16, bx + 12, by - 12], fill=(40, 40, 40))
    d.rectangle([bx, by + 12, x + w - 4, y + h - 4], fill=(120, 90, 60))
    d.line([(x, y + h - 4), (x + w, y + h - 4)], fill=(90, 90, 90), width=1)


def scene_victoria(d, x, y, w, h):
    _sky(d, x, y, w, h, (214, 232, 240), (240, 236, 220))
    bx, by = x + w * 0.5, y + h * 0.78
    roof_base = by - h * 0.45
    peak = by - h * 0.72
    d.rectangle([x + w * 0.18, by, x + w * 0.82, by + 6], fill=(90, 90, 90))
    d.rectangle([x + w * 0.22, roof_base, x + w * 0.78, by], fill=(232, 224, 200))
    for i in range(5):
        cx = x + w * (0.28 + i * 0.11)
        d.rectangle([cx - 3, roof_base + 2, cx + 3, by], fill=(255, 252, 242),
                    outline=(120, 110, 90))
    d.polygon([(x + w * 0.20, roof_base), (x + w * 0.80, roof_base),
               (bx, peak)], fill=(15, 107, 92))
    d.ellipse([bx - 4, peak + 1, bx + 4, peak + 9], fill=(201, 162, 39))
    d.ellipse([x + w * 0.10, y + 5, x + w * 0.10 + 8, y + 13], fill=(255, 220, 120))


def scene_school(d, x, y, w, h):
    _sky(d, x, y, w, h, (226, 214, 178), (240, 232, 210))
    d.rectangle([x, y + h * 0.55, x + w, y + h], fill=(180, 170, 140))
    bx, by = x + w * 0.22, y + h * 0.30
    bw, bh = w * 0.56, h * 0.52
    d.rectangle([bx, by, bx + bw, by + bh], fill=(196, 130, 90))
    d.polygon([(bx - 4, by), (bx + bw + 4, by), (bx + bw * 0.5, by - 12)],
              fill=(120, 60, 50))
    d.rectangle([bx + bw * 0.42, by + bh * 0.55, bx + bw * 0.58, by + bh],
                fill=(90, 60, 40))
    for wx in (0.15, 0.68):
        d.rectangle([bx + bw * wx, by + bh * 0.2, bx + bw * (wx + 0.17),
                     by + bh * 0.45], fill=(180, 210, 225))
    crack = [(bx + bw * 0.30, by + 2), (bx + bw * 0.36, by + bh * 0.25),
             (bx + bw * 0.28, by + bh * 0.45), (bx + bw * 0.38, by + bh * 0.7),
             (bx + bw * 0.32, by + bh - 2)]
    d.line(crack, fill=(60, 40, 30), width=2)
    for cx, cy, r in [(0.82, 0.28, 9), (0.88, 0.38, 6), (0.78, 0.42, 5)]:
        d.ellipse([x + cx * w - r, y + cy * h - r, x + cx * w + r, y + cy * h + r],
                  fill=(200, 200, 195))


def scene_wedding(d, x, y, w, h):
    _sky(d, x, y, w, h, (250, 225, 200), (240, 200, 170))
    d.rectangle([x, y + h * 0.62, x + w, y + h], fill=(140, 170, 120))
    hx, hy = x + w * 0.18, y + h * 0.34
    hw, hh = w * 0.5, h * 0.34
    d.rectangle([hx, hy, hx + hw, hy + hh], fill=(245, 235, 210))
    roof = min(14, h * 0.28)
    d.polygon([(hx - 4, hy), (hx + hw + 4, hy), (hx + hw * 0.5, hy - roof)],
              fill=(168, 18, 31))
    d.rectangle([hx + hw * 0.44, hy + hh * 0.5, hx + hw * 0.56, hy + hh],
                fill=(120, 90, 60))
    for fx, fy, col in [(0.30, 0.78, (220, 80, 120)), (0.38, 0.82, (255, 200, 60)),
                        (0.62, 0.80, (220, 80, 120)), (0.70, 0.76, (255, 255, 255))]:
        d.ellipse([x + fx * w - 3, y + fy * h - 3, x + fx * w + 3, y + fy * h + 3],
                  fill=col)
    sx = x + w * 0.85
    for i, r in enumerate((10, 7, 5)):
        d.ellipse([sx - r, y + 4 + i * 9 - r, sx + r, y + 4 + i * 9 + r],
                  fill=(160, 160, 155))


def scene_intercept(d, x, y, w, h):
    _sky(d, x, y, w, h, (30, 60, 100), (90, 130, 180))
    d.rectangle([x, y + h * 0.78, x + w, y + h], fill=(60, 60, 70))
    for i, bh in enumerate((14, 20, 11, 17)):
        bx = x + w * (0.08 + i * 0.20)
        d.rectangle([bx, y + h * 0.78 - bh, bx + w * 0.14, y + h * 0.78],
                    fill=(40, 40, 52))
    d.arc([x + w * 0.1, y + h * 0.1, x + w * 0.9, y + h * 0.95], 200, 330,
          fill=(255, 255, 255), width=2)
    mx, my = x + w * 0.72, y + h * 0.30
    d.polygon([(mx, my - 8), (mx + 4, my + 4), (mx - 4, my + 4)], fill=(230, 230, 230))
    d.line([(mx, my + 4), (mx - 6, my + 12)], fill=(255, 180, 80), width=2)
    bx, by = x + w * 0.38, y + h * 0.42
    for r, col in [(8, (255, 140, 50)), (4, (255, 210, 90)), (2, (255, 255, 255))]:
        d.ellipse([bx - r, by - r, bx + r, by + r], fill=col)


def scene_quake(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(240, 235, 215))
    d.rectangle([x + 4, y + 6, x + w - 4, y + h * 0.62], fill=(255, 255, 255),
                outline=(150, 150, 150))
    pts = [(x + 8, y + h * 0.34)]
    import math as _m
    for i in range(1, 12):
        px = x + 8 + (w - 16) * i / 11
        py = y + h * 0.34 + (14 if i % 3 == 1 else (-16 if i % 3 == 2 else 0))
        pts.append((px, py))
    pts.append((x + w - 8, y + h * 0.34))
    d.line(pts, fill=(163, 18, 31), width=2)
    gy = y + h * 0.72
    d.line([(x, gy), (x + w * 0.35, gy), (x + w * 0.42, gy + 6),
            (x + w * 0.55, gy - 5), (x + w, gy)], fill=(90, 70, 50), width=2)
    d.rectangle([x, gy + 6, x + w, y + h], fill=(200, 185, 150))
    px = x + w * 0.82
    d.line([(px, gy + 6), (px, gy - 14)], fill=(90, 70, 50), width=2)
    for dx, dy in [(-6, -16), (0, -20), (6, -16)]:
        d.line([(px, gy - 14), (px + dx, gy - 14 + dy)], fill=(15, 107, 92), width=2)


def scene_gavel(d, x, y, w, h):
    _sky(d, x, y, w, h, (200, 220, 235), (235, 240, 245))
    d.rectangle([x, y + h * 0.70, x + w, y + h], fill=(70, 110, 140))
    for i in range(4):
        wx = x + w * (0.10 + i * 0.22)
        d.arc([wx, y + h * 0.70, wx + 12, y + h * 0.70 + 8], 0, 180,
              fill=(255, 255, 255), width=1)
    rx, ry = x + w * 0.62, y + h * 0.42
    d.rectangle([rx, ry, rx + w * 0.30, ry + 5], fill=(60, 60, 70))
    d.rectangle([rx + w * 0.05, ry - 16, rx + w * 0.08, ry], fill=(60, 60, 70))
    d.rectangle([rx + w * 0.22, ry - 16, rx + w * 0.25, ry], fill=(60, 60, 70))
    d.rectangle([rx + w * 0.10, ry + 5, rx + w * 0.20, ry + 8], fill=(60, 60, 70))
    d.line([(rx + w * 0.15, ry + 8), (rx + w * 0.15, ry + 16)],
           fill=(60, 60, 70), width=2)
    gx, gy = x + w * 0.22, y + h * 0.40
    d.line([(gx - 14, gy + 10), (gx + 14, gy - 10)], fill=(120, 90, 60), width=4)
    d.rectangle([gx - 20, gy - 16, gx - 8, gy - 4], fill=(90, 60, 40))
    d.ellipse([gx - 2, gy + 2, gx + 16, gy + 14], fill=(150, 115, 75))


def scene_datacentre(d, x, y, w, h):
    _sky(d, x, y, w, h, (20, 50, 90), (60, 100, 150))
    d.rectangle([x, y + h * 0.72, x + w, y + h], fill=(50, 55, 65))
    bx, by = x + w * 0.12, y + h * 0.30
    bw, bh = w * 0.62, h * 0.46
    d.rectangle([bx, by, bx + bw, by + bh], fill=(30, 40, 60))
    for r in range(3):
        for c in range(5):
            wx = bx + 6 + c * (bw - 12) / 5
            wy = by + 6 + r * (bh - 12) / 3
            col = (90, 220, 180) if (r + c) % 3 else (255, 200, 60)
            ch = max(2, (bh - 12) / 3 - 5)
            d.rectangle([wx, wy, wx + (bw - 12) / 5 - 4, wy + ch],
                        fill=col)
    cx = x + w * 0.82
    d.line([(cx, y + h * 0.72), (cx, y + h * 0.18)], fill=(201, 162, 39), width=3)
    d.line([(cx, y + h * 0.18), (cx + w * 0.12, y + h * 0.30)], fill=(201, 162, 39),
           width=2)
    d.rectangle([cx - 2, y + h * 0.30, cx + 8, y + h * 0.38], fill=(201, 162, 39))


def scene_flores(d, x, y, w, h):
    _sky(d, x, y, w, h, (240, 215, 170), (200, 170, 130))
    gy = y + h * 0.60
    d.polygon([(x, gy), (x + w * 0.3, gy - 4), (x + w * 0.5, gy + 8),
               (x + w * 0.7, gy - 2), (x + w, gy + 4), (x + w, y + h),
               (x, y + h)], fill=(170, 140, 100))
    crack = [(x + w * 0.5, gy + 2), (x + w * 0.46, gy + 12),
             (x + w * 0.54, gy + 20), (x + w * 0.48, y + h - 4)]
    d.line(crack, fill=(70, 50, 35), width=2)
    house_h = min(20, gy - y - 8)
    hx = x + w * 0.14
    hy = gy - house_h
    d.polygon([(hx - 3, hy), (hx + 26, hy), (hx + 13, hy - min(8, house_h * 0.4))],
              fill=(120, 60, 50))
    d.rectangle([hx, hy, hx + 23, hy + house_h], fill=(200, 170, 130))
    d.line([(hx + 23, hy + 2), (hx + 30, hy + 12)], fill=(70, 50, 35), width=1)
    for i in range(3):
        wy = y + h * 0.82 + i * 5
        d.arc([x + w * 0.68, wy, x + w * 0.98, wy + 8], 180, 360,
              fill=(255, 255, 255), width=1)


def scene_skater(d, x, y, w, h):
    _sky(d, x, y, w, h, (190, 215, 235), (235, 242, 248))
    d.rectangle([x, y + h * 0.68, x + w, y + h], fill=(205, 225, 240))
    d.ellipse([x + w * 0.08, y + h * 0.72, x + w * 0.92, y + h * 0.80],
              outline=(255, 255, 255), width=1)
    cx, cy = x + w * 0.5, y + h * 0.46
    head_r = max(3, h * 0.11)
    d.ellipse([cx - head_r, cy - h * 0.30, cx + head_r, cy - h * 0.30 + 2 * head_r],
              fill=(40, 40, 60))
    d.line([(cx, cy - h * 0.30 + 2 * head_r), (cx + 2, cy + h * 0.18)],
           fill=(40, 40, 60), width=3)
    d.line([(cx, cy - h * 0.08), (cx - 12, cy + h * 0.05)], fill=(40, 40, 60), width=2)
    d.line([(cx, cy - h * 0.08), (cx + 12, cy - h * 0.22)], fill=(40, 40, 60), width=2)
    d.line([(cx + 2, cy + h * 0.18), (cx - 8, cy + h * 0.52)], fill=(40, 40, 60), width=2)
    d.line([(cx + 2, cy + h * 0.18), (cx + 12, cy + h * 0.44)], fill=(40, 40, 60), width=2)
    d.line([(cx - 8, cy + h * 0.52), (cx - 14, cy + h * 0.52)], fill=(200, 200, 200), width=2)
    d.line([(cx + 12, cy + h * 0.44), (cx + 18, cy + h * 0.44)], fill=(200, 200, 200), width=2)
    for sx, sy in [(0.15, 0.2), (0.85, 0.15), (0.8, 0.55)]:
        d.ellipse([x + sx * w - 2, y + sy * h - 2, x + sx * w + 2, y + sy * h + 2],
                  fill=(255, 255, 255))


def scene_stadium(d, x, y, w, h):
    _sky(d, x, y, w, h, (120, 170, 210), (190, 215, 235))
    d.rectangle([x, y + h * 0.30, x + w, y + h * 0.52], fill=(90, 90, 100))
    for i in range(14):
        sx = x + w * (0.03 + i * 0.07)
        d.rectangle([sx, y + h * 0.34, sx + 4, y + h * 0.48],
                    fill=(200, 200, 210) if i % 2 else (60, 60, 70))
    d.rectangle([x, y + h * 0.52, x + w, y + h], fill=(60, 150, 80))
    d.line([(x, y + h * 0.52), (x + w, y + h * 0.52)], fill=(255, 255, 255), width=1)
    d.ellipse([x + w * 0.44, y + h * 0.68, x + w * 0.56, y + h * 0.86],
              outline=(255, 255, 255), width=1)
    gx, gy = x + w * 0.16, y + h * 0.60
    d.rectangle([gx, gy, gx + 3, gy + 16], fill=(255, 255, 255))
    d.rectangle([gx, gy, gx + 16, gy + 3], fill=(255, 255, 255))
    bx, by = x + w * 0.68, y + h * 0.72
    d.ellipse([bx - 5, by - 5, bx + 5, by + 5], fill=(255, 255, 255),
              outline=(40, 40, 40))
    d.ellipse([bx - 2, by - 2, bx + 2, by + 2], fill=(40, 40, 40))


def scene_ballot(d, x, y, w, h):
    _sky(d, x, y, w, h, (250, 230, 190), (240, 210, 160))
    d.ellipse([x + w * 0.78, y + 4, x + w * 0.78 + 12, y + 16], fill=(255, 210, 90))
    bx, by = x + w * 0.30, y + h * 0.48
    bw, bh = w * 0.40, h * 0.36
    d.rectangle([bx, by, bx + bw, by + bh], fill=(15, 107, 92))
    d.rectangle([bx - 3, by - 5, bx + bw + 3, by], fill=(10, 80, 68))
    d.rectangle([bx + bw * 0.35, by - 5, bx + bw * 0.65, by - 1], fill=(40, 40, 40))
    paper_top = max(y + 1, by - 22)
    d.line([(bx + bw * 0.5, paper_top), (bx + bw * 0.5, by - 5)], fill=(255, 255, 255),
           width=2)
    d.polygon([(bx + bw * 0.42, paper_top), (bx + bw * 0.58, paper_top),
               (bx + bw * 0.5, paper_top + 12)], fill=(255, 255, 255))
    d.rectangle([x + w * 0.08, y + h * 0.84, x + w * 0.92, y + h], fill=(180, 150, 110))
    d.line([(x + w * 0.1, y + h * 0.84), (x + w * 0.9, y + h * 0.84)],
           fill=(120, 100, 70), width=1)


def scene_podiums(d, x, y, w, h):
    _sky(d, x, y, w, h, (225, 225, 230), (245, 242, 235))
    for px, col, flag in [(0.22, (30, 60, 120), (255, 255, 255)),
                          (0.72, (120, 30, 40), (30, 90, 160))]:
        cx = x + w * px
        d.rectangle([cx - 14, y + h * 0.55, cx + 14, y + h * 0.78], fill=col)
        d.ellipse([cx - 6, y + h * 0.30, cx + 6, y + h * 0.42], fill=(220, 180, 140))
        d.polygon([(cx - 9, y + h * 0.42), (cx + 9, y + h * 0.42),
                   (cx + 5, y + h * 0.55), (cx - 5, y + h * 0.55)],
                  fill=(50, 50, 55))
        d.line([(cx + 12, y + h * 0.55), (cx + 12, y + h * 0.78)],
               fill=(90, 90, 90), width=1)
        d.polygon([(cx + 12, y + h * 0.55), (cx + 26, y + h * 0.59),
                   (cx + 12, y + h * 0.63)], fill=flag)
    d.rectangle([x, y + h * 0.78, x + w, y + h], fill=(120, 100, 80))


def scene_balloons(d, x, y, w, h):
    _sky(d, x, y, w, h, (140, 190, 230), (215, 230, 245))
    for bx, col in [(0.15, (220, 60, 60)), (0.42, (255, 200, 60)),
                    (0.68, (60, 120, 200)), (0.88, (80, 180, 120))]:
        cx = x + w * bx
        cy = y + max(h * 0.28, 13) if bx in (0.15, 0.68) else y + max(h * 0.38, 14)
        d.ellipse([cx - 9, cy - 12, cx + 9, cy + 12], fill=col)
        d.line([(cx, cy + 12), (cx, min(cy + 26, y + h - 1))], fill=(90, 90, 90), width=1)
    d.rectangle([x, y + h * 0.72, x + w, y + h], fill=(100, 100, 110))
    for i, bh in enumerate((16, 22, 14, 20)):
        bx = x + w * (0.06 + i * 0.24)
        d.rectangle([bx, y + h * 0.72 - bh, bx + w * 0.18, y + h * 0.72],
                    fill=(70, 70, 85))
    d.rectangle([x + w * 0.42, y + h * 0.78, x + w * 0.58, y + h * 0.86],
              fill=(201, 162, 39))


SCENES = {
    "drones": scene_drones, "taiwan": scene_taiwan, "victoria": scene_victoria,
    "school": scene_school, "wedding": scene_wedding, "intercept": scene_intercept,
    "quake": scene_quake, "gavel": scene_gavel, "datacentre": scene_datacentre,
    "flores": scene_flores, "skater": scene_skater, "stadium": scene_stadium,
    "ballot": scene_ballot, "podiums": scene_podiums, "balloons": scene_balloons,
}

# ---------------------------------------------------------------- panels
def draw_panel(d, x, y, w, story, hero, scene_h):
    p = 6
    inner = w - 2 * p
    top = y
    # scene with red number badge
    SCENES[story["scene"]](d, x, y, w, scene_h)
    d.rectangle([x, y, x + 18, y + 15], fill=CRIMSON)
    d.text((x + 4, y + 2), str(story["n"]), font=f(SANS_B, 10), fill=(255, 255, 255))
    y += scene_h + 3
    # tag pill + trust pill
    w1 = pill(d, x, y, story["field"].upper(), f(SANS_B, 7), NAVY, h=12)
    pill(d, x + w1 + 4, y, story["trust"], f(SANS_B, 7),
         TRUST_FILL[story["trust"]], h=12)
    y += 14
    if hero:
        # kicker (heroes only; grid keeps the field pill instead)
        d.text((x, y), "%s  ·  %s" % (story["region"], story["field"]),
               font=f(SANS_B, 7), fill=GREY)
        y += 10
    # headline
    if hero:
        y = draw_wrapped(d, x, y, story["head"], f(SERIF_B, 12), inner, 2,
                         line_h=14)
    else:
        y = draw_wrapped(d, x, y, story["head"], f(SERIF_B, 10), inner, 2,
                         line_h=12)
    y += 1
    # deck
    if hero:
        y = draw_wrapped(d, x, y, story["deck"], f(SANS, 9), inner, 3,
                         line_h=11)
    else:
        y = draw_wrapped(d, x, y, story["deck"], f(SANS, 8), inner, 3,
                         line_h=10)
    # why-it-matters (heroes only)
    if hero:
        y += 2
        y = draw_wrapped(d, x, y, "Why it matters: " + story["why"],
                         f(SANS_I, 8), inner, 2, color=(90, 30, 30), line_h=10)
    # source line, pinned to the bottom of the panel box
    return top


# ---------------------------------------------------------------- page
def build():
    regions, fields = compute_tallies()
    assert sum(regions.values()) == 50, regions
    assert len(regions) == 11, regions
    assert sum(fields.values()) == 50, fields
    assert len(fields) == 24, fields
    assert len(PANELS) == 15 and len(BRIEFS) == 35
    assert sum(REGION_TALLY.values()) == 50

    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    y = 0

    # ---- top bar
    d.rectangle([0, 0, W, 22], fill=NAVY)
    d.text((MARGIN, 5), "ONE DAY, THE WHOLE WORLD",
           font=f(SANS_B, 11), fill=(255, 255, 255))
    right = "50 STORIES  ·  11 REGIONS  ·  24 FIELDS  ·  EVERY ONE FROM SATURDAY 28 NOVEMBER 2026"
    d.text((W - MARGIN - f(SANS_B, 9).getlength(right), 6), right,
           font=f(SANS_B, 9), fill=GOLD_SOFT)
    y = 22

    # ---- masthead
    title = "Saturday 28 November 2026"
    tf = f(SERIF_B, 40)
    d.text(((W - tf.getlength(title)) / 2, y + 4), title, font=tf, fill=NAVY)
    y += 48
    sub = ("Moscow counts 1,246 drones in one night  ·  Taiwan's map splits "
           "11-10  ·  Victoria throws out 12 years of Labor")
    sf = f(SERIF_I, 14)
    d.text(((W - sf.getlength(sub)) / 2, y), sub, font=sf, fill=CRIMSON)
    y += 21
    d.line([(MARGIN, y), (W - MARGIN, y)], fill=NAVY, width=2)
    y += 4

    # ---- region bar
    d.text((MARGIN, y + 2), "BY REGION", font=f(SANS_B, 9), fill=NAVY)
    rx = MARGIN + 66
    rfont = f(SANS, 8)
    for name in REGION_ORDER:
        wch = chip(d, rx, y, name, REGION_TALLY[name], rfont)
        rx += wch + 4
    y += 21

    # ---- field strip (2 rows, computed from the data)
    d.text((MARGIN, y + 2), "BY FIELD", font=f(SANS_B, 9), fill=NAVY)
    items = sorted(fields.items(), key=lambda kv: (-kv[1], kv[0]))
    ffont = f(SANS, 8)
    row_w = W - MARGIN * 2 - 62
    half = (len(items) + 1) // 2
    for row_i, group in enumerate((items[:half], items[half:])):
        fx = MARGIN + 62
        fy = y + row_i * 15
        for name, count in group:
            wch = chip(d, fx, fy, name, count, ffont)
            fx += wch + 3
    y += 34

    # ---- UTC bar
    d.rectangle([0, y, W, y + 22], fill=NAVY)
    d.text((MARGIN, y + 5), "SATURDAY IN UTC", font=f(SANS_B, 9),
           fill=GOLD_SOFT)
    ux = MARGIN + 118
    ufont = f(SANS, 7)
    for clock, label in UTC_EVENTS:
        seg = "%s  %s" % (clock, label)
        d.text((ux, y + 6), seg, font=ufont, fill=(255, 255, 255))
        ux += int(ufont.getlength(seg)) + 10
        if ux < W - MARGIN:
            d.line([(ux - 5, y + 5), (ux - 5, y + 17)], fill=NAVY_LIGHT, width=1)
    assert ux <= W - MARGIN, "UTC bar overflow: %d" % ux
    y += 22

    # ---- hero row (4 panels)
    gap = 8
    col_w = (W - 2 * MARGIN - 3 * gap) // 4
    hero_top = y + 2
    hero_h = 166
    for i, story in enumerate(PANELS[:4]):
        px = MARGIN + i * (col_w + gap)
        d.rectangle([px - 1, hero_top - 1, px + col_w + 1, hero_top + hero_h + 1],
                    outline=RULE, fill=CARD)
        draw_panel(d, px + 4, hero_top + 4, col_w - 8, story, True, 40)
        sfont = f(SANS_I, 7)
        src = story["src"]
        while sfont.getlength(src) > col_w - 8 and " " in src:
            src = src.rsplit(" ", 1)[0] + " ..."
        d.text((px + 4, hero_top + hero_h - 9), src, font=sfont, fill=GREY)
    y = hero_top + hero_h + 5

    # ---- numbers bar
    d.rectangle([0, y, W, y + 28], fill=NAVY)
    d.text((MARGIN, y + 8), "THE DAY IN NUMBERS", font=f(SANS_B, 9),
           fill=GOLD_SOFT)
    nx = MARGIN + 138
    cell = (W - MARGIN - nx) // len(NUMBERS)
    for big, small in NUMBERS:
        bf = f(SANS_B, 12)
        d.text((nx, y + 3), big, font=bf, fill=(255, 255, 255))
        d.text((nx, y + 16), small, font=f(SANS, 7), fill=(200, 210, 230))
        nx += cell
    y += 28

    # ---- grid (11 panels, rows of 4, 4, 3)
    grid_top = y + 6
    grid_h = 116
    row_gap = 5
    idx = 4
    for row, count in enumerate((4, 4, 3)):
        gy = grid_top + row * (grid_h + row_gap)
        for j in range(count):
            story = PANELS[idx]
            idx += 1
            px = MARGIN + j * (col_w + gap)
            d.rectangle([px - 1, gy - 1, px + col_w + 1, gy + grid_h + 1],
                        outline=RULE, fill=CARD)
            draw_panel(d, px + 4, gy + 4, col_w - 8, story, False, 28)
            sfont = f(SANS_I, 7)
            src = story["src"]
            while sfont.getlength(src) > col_w - 8 and " " in src:
                src = src.rsplit(" ", 1)[0] + " ..."
            d.text((px + 4, gy + grid_h - 9), src, font=sfont, fill=GREY)
    y = grid_top + 3 * grid_h + 2 * row_gap + 6
    return img, d, y, regions, fields

# ---------------------------------------------------------------- briefs / map / footer
CONTINENTS = [
    # North America
    [(-168, 66), (-140, 70), (-125, 72), (-110, 73), (-95, 80), (-85, 70),
     (-75, 73), (-65, 60), (-55, 52), (-60, 46), (-70, 42), (-75, 35),
     (-80, 32), (-85, 30), (-90, 29), (-97, 26), (-105, 22), (-110, 24),
     (-115, 30), (-120, 34), (-125, 40), (-125, 48), (-130, 55),
     (-140, 60), (-155, 58), (-165, 60)],
    # Greenland
    [(-58, 64), (-45, 60), (-40, 70), (-30, 76), (-20, 74), (-30, 70),
     (-50, 70)],
    # South America
    [(-80, 9), (-72, 11), (-62, 10), (-52, 5), (-50, 0), (-40, -5),
     (-35, -8), (-40, -20), (-48, -28), (-55, -35), (-62, -41), (-68, -52),
     (-70, -55), (-73, -45), (-73, -30), (-70, -18), (-77, -12), (-80, -5)],
    # Africa
    [(-17, 15), (-10, 30), (0, 35), (10, 37), (20, 32), (30, 31), (35, 28),
     (40, 15), (48, 11), (51, 12), (45, 0), (40, -10), (35, -18),
     (32, -28), (26, -34), (19, -35), (15, -27), (12, -18), (9, -1),
     (9, 4), (-8, 4), (-13, 8)],
    # Eurasia
    [(0, 36), (5, 38), (10, 44), (0, 46), (-2, 49), (-5, 50), (0, 51),
     (5, 53), (8, 57), (10, 59), (5, 60), (5, 62), (12, 65), (18, 69),
     (25, 71), (35, 68), (45, 68), (55, 70), (65, 72), (75, 73), (85, 75),
     (100, 77), (115, 76), (130, 72), (150, 70), (170, 67), (178, 65),
     (170, 60), (160, 55), (155, 50), (145, 45), (140, 40), (135, 35),
     (130, 33), (127, 35), (122, 38), (120, 32), (115, 25), (110, 20),
     (105, 10), (100, 8), (98, 12), (95, 16), (90, 22), (85, 20),
     (80, 13), (77, 8), (75, 15), (72, 20), (68, 23), (62, 25), (58, 26),
     (55, 26), (52, 28), (50, 30), (48, 30), (44, 29), (40, 31), (36, 36),
     (30, 36), (26, 38), (22, 37), (18, 40), (15, 38), (12, 44), (8, 44),
     (3, 42)],
    # Australia
    [(113, -22), (114, -30), (115, -35), (120, -34), (124, -33), (129, -32),
     (132, -32), (135, -35), (138, -35), (140, -38), (145, -38), (150, -37),
     (153, -32), (153, -27), (150, -23), (146, -19), (142, -15), (142, -11),
     (137, -12), (135, -15), (132, -12), (130, -13), (126, -14), (122, -17),
     (118, -20)],
    # United Kingdom
    [(-5, 50), (-3, 53), (-5, 56), (-3, 58), (-1, 57), (0, 53), (1, 51)],
    # Japan
    [(130, 31), (133, 34), (136, 35), (139, 36), (141, 39), (141, 42),
     (143, 44), (140, 39), (138, 35), (135, 33), (132, 33)],
    # New Zealand
    [(167, -45), (170, -42), (173, -40), (175, -38), (178, -38), (176, -40),
     (174, -42), (171, -44), (168, -46)],
    # Madagascar
    [(44, -16), (47, -15), (50, -16), (49, -20), (47, -25), (44, -25),
     (43, -20)],
    # Borneo, Sumatra, New Guinea, Java
    [(109, 1), (113, 4), (117, 6), (119, 1), (117, -3), (113, -3),
     (110, -2)],
    [(95, 5), (100, 0), (104, -3), (106, -6), (103, -5), (99, -1)],
    [(131, -1), (136, -2), (141, -3), (146, -6), (150, -9), (147, -9),
     (142, -8), (138, -8), (134, -4)],
    [(105, -6), (110, -7), (114, -8), (114, -9), (108, -8)],
]

# Label offsets (dx, dy) in px from each pin, to keep crowded labels apart.
PIN_OFFSETS = {
    1: (7, -4), 2: (7, 5), 3: (-4, -13), 4: (7, -9), 5: (-16, 2),
    6: (7, 6), 7: (-17, -3), 8: (7, -12), 9: (7, -11), 10: (7, 3),
    11: (-4, 7), 12: (-17, -4), 13: (7, -10), 14: (-17, 5), 15: (7, -10),
}


def finish(img, d, y, regions, fields):
    # ---- briefs: 35 numbered, two columns
    d.text((MARGIN, y), "ALSO ON SATURDAY 28 NOVEMBER  —  35 MORE STORIES",
           font=f(SANS_B, 10), fill=NAVY)
    y += 12
    bfont = f(SANS, 8)
    nfont = f(SANS_B, 8)
    col_gap = 16
    col_w = (W - 2 * MARGIN - col_gap) // 2
    row_h = 8.5
    left = BRIEFS[:18]
    right = BRIEFS[18:]
    for row_i in range(18):
        ry = y + row_i * row_h
        for col_i, group in enumerate((left, right)):
            if row_i >= len(group):
                continue
            n, text, src = group[row_i]
            bx = MARGIN + col_i * (col_w + col_gap)
            d.text((bx, ry), "%d." % n, font=nfont, fill=CRIMSON)
            num_w = nfont.getlength("%d. " % n)
            line = "%s  —  %s" % (text, src)
            while bfont.getlength(line) > col_w - num_w and " " in line:
                line = line.rsplit(" ", 1)[0] + " ..."
            d.text((bx + num_w, ry), line, font=bfont, fill=INK)
    y += 18 * row_h + 4

    # ---- bottom row: map (left) + date check (right)
    row_top = y
    map_w = 600
    dc_x = MARGIN + map_w + 10
    dc_w = W - MARGIN - dc_x
    d.text((MARGIN, row_top), "WHERE IT HAPPENED", font=f(SANS_B, 10), fill=NAVY)
    d.text((dc_x, row_top), "DATE CHECK — LEFT OUT ON PURPOSE",
           font=f(SANS_B, 10), fill=CRIMSON)
    map_y = row_top + 13
    map_h = 50
    d.rectangle([MARGIN, map_y, MARGIN + map_w, map_y + map_h],
                fill=SEA, outline=RULE)
    lon0, lon1, lat0, lat1 = -170, 190, -58, 80

    def proj(lon, lat):
        px = MARGIN + (lon - lon0) / (lon1 - lon0) * map_w
        py = map_y + (lat1 - lat) / (lat1 - lat0) * map_h
        return px, py

    for poly in CONTINENTS:
        d.polygon([proj(lon, lat) for lon, lat in poly], fill=LAND,
                  outline=LAND_LINE)
    for story in PANELS:
        px, py = proj(story["lon"], story["lat"])
        dx, dy = PIN_OFFSETS[story["n"]]
        lx, ly = px + dx, py + dy
        if dx or dy:
            d.line([(px, py), (lx, ly)], fill=CRIMSON, width=1)
        d.ellipse([px - 3, py - 3, px + 3, py + 3], fill=CRIMSON,
                  outline=(255, 255, 255))
        lab = str(story["n"])
        lf = f(SANS_B, 7)
        tw = int(lf.getlength(lab)) + 4
        d.rectangle([lx - 1, ly - 5, lx + tw, ly + 4], fill=CRIMSON)
        d.text((lx + 1, ly - 5), lab, font=lf, fill=(255, 255, 255))
    y = map_y + map_h + 4

    # date-check text, right column
    dc_text = "  ".join(DATE_CHECK)
    dc_font = f(SANS, 7)
    lines = wrap(dc_text, dc_font, dc_w)
    ly = row_top + 13
    for line in lines:
        d.text((dc_x, ly), line, font=dc_font, fill=INK)
        ly += 9
    print("date-check lines: %d (dc_w=%d)" % (len(lines), dc_w))
    y = max(y, ly + 2)

    # ---- footer
    d.line([(MARGIN, y), (W - MARGIN, y)], fill=NAVY, width=1)
    y += 3
    legend = ("HOW SURE:  OFFICIAL = the authority's own words  ·  REPORTED = "
              "carried by named outlets  ·  ON RECORD = quoted from a named "
              "person  ·  CLAIM = one side's word, not verified.")
    d.text((MARGIN, y), legend, font=f(SANS_B, 8), fill=NAVY)
    y += 10
    sources = ("Sources: Reuters · AP · AFP · ABC News · AAP · USGS · ITLOS · "
               "Saudi Press Agency · Taiwan CEC · AJU Press · WSJ · Sky Sports · "
               "Formula 1 · INEC · UKMTO — and others named beside each story.")
    d.text((MARGIN, y), sources, font=f(SANS, 8), fill=GREY)
    y += 10
    d.text((MARGIN, y),
           "Every story here is from Sat 28 Nov 2026.  All scenes drawn, no photos.",
           font=f(SANS_I, 8), fill=GREY)
    y += 10
    return y


def main():
    img, d, y, regions, fields = build()
    y = finish(img, d, y, regions, fields)
    print("final y: %d / %d" % (y, H))
    assert y <= H, "page overflow: %d > %d" % (y, H)
    img.save(OUT, optimize=True)
    size = os.path.getsize(OUT)
    digest = hashlib.sha256(open(OUT, "rb").read()).hexdigest()
    print("wrote %s  %dx%d  %d bytes  sha256=%s" % (OUT, W, H, size, digest))
    assert size <= 300000, "entry.png over 300 KB: %d bytes" % size
    print("regions:", dict(sorted(regions.items())))
    print("fields:", dict(sorted(fields.items(), key=lambda kv: -kv[1])))


if __name__ == "__main__":
    main()
