#!/usr/bin/env python3
"""Render the 29 Nov 2026 world-news front page, 1024x1024, pure Pillow drawing.
Every story verified against reporting dated Sunday 29 November 2026.
Labels: C = CONFIRMED (multi-source / official), R = REPORTED, CL = CLAIM (single-source / unverified)."""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 232)
INK = (22, 22, 22)
RED = (176, 30, 36)
BLUE = (31, 78, 121)
GOLD = (198, 142, 30)
GREY = (110, 108, 100)
LIGHT = (232, 226, 210)
DARKBLUE = (18, 38, 66)

FD = "/usr/share/fonts/truetype/dejavu"
def font(name, size):
    return ImageFont.truetype(os.path.join(FD, name), size)

F_SERIF_B = font("DejaVuSerif-Bold.ttf", 44)
F_SERIF = font("DejaVuSerif.ttf", 15)
F_BIG = font("DejaVuSans-Bold.ttf", 20)
F_MED_B = font("DejaVuSans-Bold.ttf", 13)
F_MED = font("DejaVuSans.ttf", 12)
F_SM_B = font("DejaVuSans-Bold.ttf", 11)
F_SM = font("DejaVuSans.ttf", 11)
F_TINY = font("DejaVuSans.ttf", 10)
F_TINY_B = font("DejaVuSans-Bold.ttf", 10)
F_TAG = font("DejaVuSans-Bold.ttf", 10)

# (tag, region colour, lead, detail, label)
STORIES = [
 ("SPAIN", RED, "Spain votes — record turnout", "68.15% by 18:00, highest in 40 yrs; polls close 20:00", "R"),
 ("SPAIN", RED, "PP 133 + VOX 48 = 181 seats", "Provisional count tops 176 majority; PSOE 115", "R"),
 ("SPAIN", RED, "Sánchez future hangs in balance", "Socialists trail as right eyes end of Sánchez era", "R"),
 ("ALBANIA", RED, "Student protests turn violent", "Tirana crowds demand PM Rama resign", "R"),
 ("POLAND", RED, "Orders Palantir AI for war planning", "System to plan military operations", "R"),
 ("GERMANY", RED, "AI lawsuits flood German courts", "AI-generated filings swamp judges", "R"),
 ("BRITAIN", BLUE, "Drone incursion at air base repelled", "US forces turn back drones over UK base", "R"),
 ("BRITAIN", BLUE, "Imperial Brands may quit London", "Tipped as next FTSE 100 name to leave", "R"),
 ("UKRAINE", BLUE, "Zelenskyy: freeze the front line", "\"Very big compromise\" — stop where we stand, then talk", "C"),
 ("UKRAINE", BLUE, "Russia claims Kolomitsi seized", "Moscow: 1,017 drones downed in one night", "CL"),
 ("UKRAINE", BLUE, "Kyiv warns of major grid attack", "Russia strikes Dnipro homes, Rivne; 140 drones overnight", "R"),
 ("UKRAINE", BLUE, "US $14bn Taiwan arms stuck", "Speaker ties delay to the Iran war", "R"),
 ("HORMUZ", DARKBLUE, "Tanker hits mine, catches fire", "Iran navy: tanker ablaze east of strait", "CL"),
 ("HORMUZ", DARKBLUE, "Iran claims drone shot down", "\"Enemy\" recon drone over the strait — unverified", "CL"),
 ("HORMUZ", DARKBLUE, "Iran deploys troops on border", "Braced for a possible US ground attack", "R"),
 ("IRAN", DARKBLUE, "Supreme leader shakes up intel", "Orders Intelligence Ministry overhaul", "R"),
 ("IRAN", DARKBLUE, "Iran 'used Starlink' in war", "WaPo: Starlink steered drones at US forces", "R"),
 ("YEMEN", DARKBLUE, "Houthi missile fired at Riyadh", "Pakistan to send troops to defend Saudi", "R"),
 ("GAZA", DARKBLUE, "Palestinian killed in Gaza", "5 wounded as ceasefire breaches continue", "R"),
 ("GAZA", DARKBLUE, "Hamas official killed in strike", "Naeem Abu Nahel dies in Al-Shati camp raid", "R"),
 ("ISRAEL", DARKBLUE, "Netanyahu–Eisenkot talks fail", "2-hour unity talks end; no deal, no more talks set", "C"),
 ("ISRAEL", DARKBLUE, "Rotation offer: Eisenkot first", "Netanyahu would let rival serve first as PM", "R"),
 ("ISRAEL", DARKBLUE, "8 EU states urge PA elections", "Call for Palestinian vote in Q1 2027", "R"),
 ("IRAQ", DARKBLUE, "16 French ISIS men jailed for life", "Courts hand life terms in two batches, 7 + 9", "C"),
 ("TAIWAN", (0, 110, 60), "DPP doubles to 10 of 22 posts", "Best local result in a decade; KMT falls to 11", "C"),
 ("TAIWAN", (0, 110, 60), "KMT keeps Taipei: Chiang 53.7%", "Beats Shen; recounts loom in Yunlin, Hualien", "C"),
 ("TAIWAN", (0, 110, 60), "Nuclear referendum passes", "7.43m yes vs 4.56m no; ends nuclear-free policy", "C"),
 ("CHINA", (0, 110, 60), "Beijing insists on 'reunification'", "After DPP gains in Taiwan local vote", "R"),
 ("CHINA", (0, 110, 60), "Live market for sun & wind power", "National real-time green-energy trading", "R"),
 ("N.KOREA", (0, 110, 60), "Christians 'spied on, beaten, jailed'", "Testimonies from inside the North", "R"),
 ("PAKISTAN", (140, 90, 20), "Troops head to Saudi Arabia", "To bolster defences after Houthi attacks", "R"),
 ("BANGLADESH", (140, 90, 20), "Hasina invokes 1971 independence", "Without it, 'kicks from Pakistani boots'", "R"),
 ("MYANMAR", (140, 90, 20), "Air raids kill 70+ in three days", "Wedding venue, school and monastery hit", "R"),
 ("SUDAN", (150, 100, 0), "Drone attacks kill 14 in Kordofan", "Civilians dead in West Kordofan raids", "R"),
 ("SUDAN", (150, 100, 0), "Burhan warns neighbours", "'Face consequences' over Sudan antagonism", "R"),
 ("CAMEROON", (150, 100, 0), "Women lead 'Red Friday' marches", "Movement against femicide grows", "R"),
 ("CONGO", (150, 100, 0), "Ebola deaths pass 6,000", "Crisis worsens across eight areas", "R"),
 ("EGYPT", (150, 100, 0), "El-Sisi backs Arab parliament", "Stresses its role on regional challenges", "R"),
 ("USA", (90, 40, 120), "DEA cartel hotline angers Mexico", "President blasts US 'interference'", "C"),
 ("PUERTO RICO", (90, 40, 120), "Thousands march in San Juan", "Protest as living standards slide", "R"),
 ("USA", (90, 40, 120), "Pilot picks F-16 over F-35, F-22", "Advises Trump on fighter jets", "R"),
 ("USA", (90, 40, 120), "Thanksgiving flights disrupted", "Transport chief praises aviation staff", "R"),
 ("COSTA RICA", (90, 40, 120), "Albanese stuck at airport, night 2", "Australia PM barred entry; Amnesty slams ban", "R"),
 ("PERU", (90, 40, 120), "Army helicopter crash kills 8", "Military chopper down in Peru", "R"),
 ("FALKLANDS", (0, 90, 130), "ITLOS votes 18–3: Argentina loses", "Bid to halt Sea Lion oil drilling rejected", "C"),
 ("ARGENTINA", (0, 90, 130), "Milei hits back with sanctions", "Targets Israeli funds holding Navitas", "R"),
 ("TECH", (120, 30, 90), "OpenAI countersues Apple", "Accuses Apple of pressuring vendors", "C"),
 ("TECH", (120, 30, 90), "Anthropic denies sabotage claim", "Says Claude not trained to undermine work", "R"),
 ("MARKETS", (120, 30, 90), "Bitcoin ETFs: record $5.5bn out", "Worst monthly outflow in November", "C"),
 ("SYRIA", (120, 30, 90), "Damascus turns rubble into art", "War ruins become symbols of hope", "R"),
]

EXCLUDED = [
 "COP31 climate talks collapsed 22 Nov — final text never named fossil fuels (not 29 Nov)",
 "Taiwan voted Sat 28 Nov — final count reported 29 Nov; MSF Gaza clinic strike was Fri 27 Nov, reported Sat 28 Nov",
 "UK DWP cyberattack confirmed Sat 28 Nov; Myanmar Magway school strike Thu 26 Nov; Afghanistan school blast Sat 28 Nov",
]

TIMELINE = [
 (0.1, "00:07", "West Bank attack"),
 (4.6, "04:35", "Myanmar airstrike"),
 (7.8, "07:50", "ITLOS Falklands ruling"),
 (10.7, "10:43", "Sudan drone attack"),
 (15.1, "15:05", "Myanmar airstrike"),
 (20.5, "20:32", "Spain count: PP 133 · VOX 48"),
]

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---------- masthead ----------
d.rectangle([0, 0, W, 88], fill=DARKBLUE)
d.text((16, 8), "THE WORLD IN ONE DAY", font=F_SERIF_B, fill=(255, 255, 255))
d.text((16, 56), "SUNDAY  29  NOVEMBER  2026", font=font("DejaVuSans-Bold.ttf", 17), fill=(255, 214, 90))
d.text((700, 58), "50 STORIES · 12 REGIONS", font=font("DejaVuSans-Bold.ttf", 14), fill=(255, 255, 255))
d.text((700, 20), "ALL DATED 29 NOV 2026", font=font("DejaVuSans-Bold.ttf", 13), fill=(200, 220, 255))
d.rectangle([0, 88, W, 92], fill=RED)

# ---------- three illustrated headlines ----------
def headline_panel(x0, y0, w, h, kicker, title, sub, draw_art):
    d.rectangle([x0, y0, x0 + w, y0 + h], outline=INK, width=2, fill=(255, 255, 255))
    draw_art(x0, y0, w)
    d.text((x0 + 8, y0 + 78), kicker, font=F_TINY_B, fill=RED)
    d.text((x0 + 8, y0 + 94), title, font=F_SM_B, fill=INK)
    d.text((x0 + 8, y0 + 108), sub, font=F_TINY, fill=GREY)

def art_spain(x0, y0, w):
    d.rectangle([x0, y0, x0 + w, y0 + 74], fill=(255, 235, 200))
    # ballot box
    d.rectangle([x0 + 30, y0 + 30, x0 + 110, y0 + 70], fill=RED, outline=INK, width=2)
    d.rectangle([x0 + 22, y0 + 22, x0 + 118, y0 + 32], fill=(170, 20, 30), outline=INK, width=2)
    d.rectangle([x0 + 62, y0 + 25, x0 + 78, y0 + 29], fill=INK)
    # ballot paper going in
    d.polygon([(x0 + 66, y0 + 6), (x0 + 86, y0 + 6), (x0 + 82, y0 + 26), (x0 + 70, y0 + 26)], fill=(255, 255, 255), outline=INK)
    d.line([(x0 + 70, y0 + 14), (x0 + 82, y0 + 14)], fill=RED, width=2)
    # rising bar chart: PP / VOX / PSOE
    for i, (bx, bh, col) in enumerate([(x0 + 150, 46, RED), (x0 + 185, 30, (200, 120, 0)), (x0 + 220, 38, BLUE)]):
        d.rectangle([bx, y0 + 70 - bh, bx + 24, y0 + 70], fill=col, outline=INK)
    d.text((x0 + 252, y0 + 40), "133", font=F_TINY_B, fill=INK)
    d.text((x0 + 252, y0 + 54), "48", font=F_TINY_B, fill=INK)

def art_hormuz(x0, y0, w):
    d.rectangle([x0, y0, x0 + w, y0 + 74], fill=(170, 205, 225))
    # sea
    d.rectangle([x0, y0 + 44, x0 + w, y0 + 74], fill=(30, 90, 140))
    for wx in range(0, w, 26):
        d.arc([x0 + wx, y0 + 48, x0 + wx + 24, y0 + 62], 180, 360, fill=(255, 255, 255), width=2)
    # tanker
    d.rectangle([x0 + 30, y0 + 28, x0 + 130, y0 + 46], fill=(40, 40, 40), outline=INK)
    d.rectangle([x0 + 100, y0 + 14, x0 + 122, y0 + 28], fill=(200, 200, 200), outline=INK)
    # flame
    d.polygon([(x0 + 60, y0 + 28), (x0 + 68, y0 + 8), (x0 + 76, y0 + 28)], fill=(255, 120, 0), outline=RED)
    d.polygon([(x0 + 66, y0 + 28), (x0 + 70, y0 + 16), (x0 + 74, y0 + 28)], fill=(255, 220, 0))
    # spiked mine
    mx, my = x0 + 220, y0 + 52
    d.ellipse([mx - 12, my - 12, mx + 12, my + 12], fill=INK)
    for ang in range(0, 360, 45):
        import math
        a = math.radians(ang)
        d.line([(mx + 10 * math.cos(a), my + 10 * math.sin(a)), (mx + 17 * math.cos(a), my + 17 * math.sin(a))], fill=INK, width=2)
    d.text((x0 + 250, y0 + 30), "MINE", font=F_TINY_B, fill=INK)

def art_taiwan(x0, y0, w):
    d.rectangle([x0, y0, x0 + w, y0 + 74], fill=(210, 235, 210))
    # Taiwan island shape (stylised)
    d.polygon([(x0 + 60, y0 + 8), (x0 + 78, y0 + 12), (x0 + 82, y0 + 30), (x0 + 74, y0 + 62), (x0 + 60, y0 + 66), (x0 + 52, y0 + 40), (x0 + 54, y0 + 18)], fill=(0, 110, 60), outline=INK)
    # check mark
    d.line([(x0 + 100, y0 + 34), (x0 + 112, y0 + 48), (x0 + 132, y0 + 20)], fill=RED, width=4)
    # seat tally bars
    d.rectangle([x0 + 160, y0 + 20, x0 + 160 + 90, y0 + 32], fill=(0, 110, 60), outline=INK)
    d.rectangle([x0 + 160, y0 + 38, x0 + 160 + 99, y0 + 50], fill=BLUE, outline=INK)
    d.text((x0 + 162, y0 + 21), "DPP 10", font=F_TINY_B, fill=(255, 255, 255))
    d.text((x0 + 162, y0 + 39), "KMT 11", font=F_TINY_B, fill=(255, 255, 255))
    d.text((x0 + 160, y0 + 56), "NUCLEAR VOTE PASSES", font=F_TINY_B, fill=INK)

pw, gap = 322, 10
headline_panel(8, 98, pw, 132, "★ HEADLINE 1 — EUROPE", "SPAIN VOTES: RECORD TURNOUT", "PP 133 + VOX 48 = 181 — over 176 majority", art_spain)
headline_panel(8 + pw + gap, 98, pw, 132, "★ HEADLINE 2 — THE GULF", "TANKER HITS MINE OFF HORMUZ", "Iran navy: tanker ablaze; drone downed — claims", art_hormuz)
headline_panel(8 + 2 * (pw + gap), 98, pw, 132, "★ HEADLINE 3 — EAST ASIA", "TAIWAN: DPP DOUBLES TO 10 OF 22", "KMT keeps Taipei; nuclear vote passes", art_taiwan)

# ---------- world map strip ----------
d.rectangle([8, 236, 1016, 348], outline=INK, width=2, fill=(225, 235, 245))
d.text((16, 240), "WHERE THE DAY HAPPENED — 12 REGIONS, 50 STORIES", font=F_TINY_B, fill=DARKBLUE)
d.text((16, 334), "1 N.America · 2 LatAm · 3 Europe · 4 Africa · 5 E.Asia · 6 S.Asia · 7 SE Asia · 8 MidEast · 9 Carib. · 10 Oceania · 11 Russia · 12 S.Atlantic",
       font=font("DejaVuSans.ttf", 9), fill=GREY)
# simplified continents (equirectangular-ish, x 8..1016, y 258..344)
def poly(pts, col):
    d.polygon(pts, fill=col, outline=INK)
NA = [(60, 268), (180, 262), (210, 280), (190, 300), (150, 320), (110, 330), (70, 310), (55, 285)]
SA = [(230, 300), (270, 296), (285, 315), (265, 340), (240, 335), (228, 315)]
EU = [(470, 262), (520, 258), (545, 268), (530, 282), (495, 282), (470, 272)]
AF = [(480, 290), (540, 288), (560, 305), (545, 335), (510, 342), (485, 320)]
AS = [(560, 262), (700, 256), (800, 262), (830, 280), (790, 300), (720, 305), (650, 300), (580, 285)]
SEA = [(700, 310), (760, 306), (790, 318), (740, 328), (705, 322)]
OC = [(830, 322), (880, 318), (895, 330), (850, 340), (832, 332)]
for p in (NA, SA, EU, AF, AS, SEA, OC):
    poly(p, (190, 205, 180))
# region markers: (x, y, number)
markers = [(95, 285, "1"), (255, 312, "2"), (505, 268, "3"), (495, 300, "4"),
           (640, 272, "5"), (700, 285, "6"), (745, 312, "7"), (560, 288, "8"),
           (120, 300, "9"), (870, 328, "10"), (720, 260, "11"), (320, 312, "12")]
for mx, my, n in markers:
    d.ellipse([mx - 8, my - 8, mx + 8, my + 8], fill=RED, outline=(255, 255, 255), width=2)
    d.text((mx - 3, my - 6), n, font=F_TINY_B, fill=(255, 255, 255))

# ---------- UTC timeline ----------
d.rectangle([8, 354, 1016, 404], outline=INK, width=2, fill=(255, 255, 255))
d.text((16, 357), "THE DAY IN UTC — 29 NOVEMBER 2026", font=F_TINY_B, fill=DARKBLUE)
tx0, tx1, ty = 16, 1008, 386
d.line([(tx0, ty), (tx1, ty)], fill=INK, width=1)
for i, (hour, label, text) in enumerate(TIMELINE):
    x = tx0 + (tx1 - tx0) * hour / 24
    d.ellipse([x - 4, ty - 4, x + 4, ty + 4], fill=RED, outline=INK)
    ly = 370 if i % 2 == 0 else 391
    txt = f"{label} {text}"
    tw = F_TINY.getlength(txt)
    lx = x + 5
    if lx + tw > 1010:
        lx = 1010 - tw
    d.text((lx, ly), txt, font=F_TINY, fill=INK)

# ---------- story columns ----------
col_w, col_x = 322, [8, 340, 672]
y0, row_h = 410, 31
d.text((8, 410 - 4), "", font=F_SM, fill=INK)
for i, (tag, col, lead, detail, lab) in enumerate(STORIES):
    c = i // 17
    r = i % 17
    x = col_x[c]
    y = 414 + r * row_h
    # tag chip
    d.rectangle([x, y, x + 74, y + 13], fill=col)
    d.text((x + 3, y + 1), tag, font=F_TAG, fill=(255, 255, 255))
    # label chip
    lab_col = {"C": (0, 120, 0), "R": (120, 90, 0), "CL": (170, 30, 30)}[lab]
    d.rectangle([x + col_w - 22, y, x + col_w, y + 13], fill=lab_col)
    d.text((x + col_w - 19, y + 1), lab, font=F_TAG, fill=(255, 255, 255))
    d.text((x + 78, y), lead, font=F_SM_B, fill=INK)
    d.text((x + 2, y + 15), detail, font=F_TINY, fill=(60, 58, 52))
    if r < 16:
        d.line([(x, y + 28), (x + col_w, y + 28)], fill=(210, 205, 190), width=1)

# ---------- DATE CHECK box ----------
d.rectangle([8, 944, 1016, 1018], outline=RED, width=2, fill=(255, 240, 240))
d.text((14, 948), "DATE CHECK — EXCLUDED: NOT 29 NOVEMBER 2026", font=F_TINY_B, fill=RED)
yy = 964
for line in EXCLUDED:
    d.text((14, yy), "✕  " + line, font=F_TINY, fill=(90, 20, 20))
    yy += 13
d.text((14, 1004), "C = CONFIRMED   R = REPORTED   CL = CLAIM (single-source, unverified)      Sources: Reuters · AP · AFP · Al Jazeera · BBC · France 24 · DW · ITLOS · CEC Taiwan · Ministerio del Interior (Spain)",
       font=font("DejaVuSans.ttf", 9), fill=GREY)

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
img.save(out, "PNG", optimize=True)
print("saved", out, os.path.getsize(out), "bytes;", len(STORIES), "stories")
