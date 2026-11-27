# THE 27TH — front page for Friday 27 November 2026.
# Renders entry.png (1024x1024) with PIL and real DejaVu fonts only.
# Every story below was checked against live reporting on 27 Nov 2026;
# CLAIM means the attribution is contested, REPORTED means confirmed.
# Deterministic: no random values, no timestamps, no network.

from PIL import Image, ImageDraw, ImageFont
import os

HERE = os.path.dirname(os.path.abspath(__file__))
FD = "/usr/share/fonts/truetype/dejavu"

def serif(size, bold=False):
    name = "DejaVuSerif-Bold.ttf" if bold else "DejaVuSerif.ttf"
    return ImageFont.truetype(os.path.join(FD, name), size)

def sans(size, bold=False):
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    return ImageFont.truetype(os.path.join(FD, name), size)

# ---- palette: ink-blue masthead, crimson + gold on warm paper ----
PAPER   = (247, 242, 231)
INK     = (26, 26, 26)
NAVY    = (22, 35, 61)
NAVY2   = (30, 48, 82)
CREAM   = (247, 242, 231)
GOLD    = (201, 162, 39)
CRIMSON = (169, 30, 38)
STEEL   = (74, 90, 106)
TEAL    = (31, 110, 107)
AMBER   = (199, 123, 33)
PURPLE  = (91, 74, 138)
GREEN   = (46, 125, 91)
RULE    = (26, 26, 26)
FAINT   = (120, 112, 98)

REGION_COLOUR = {
    "EUROPE":   (31, 78, 121),
    "M. EAST":  (169, 30, 38),
    "AFRICA":   (199, 123, 33),
    "ASIA":     (31, 110, 107),
    "AMERICAS": (91, 74, 138),
    "OCEANIA":  (46, 125, 91),
}

W, H = 1024, 1024
MX = 24  # side margin

# ---- text helpers (all measurement through the real font) ----
def wrap(text, font, max_w, draw):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=font) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def para(draw, x, y, lines, font, fill, leading=None):
    if leading is None:
        leading = font.size + 3
    for ln in lines:
        draw.text((x, y), ln, font=font, fill=fill)
        y += leading
    return y

def shrink_to_fit(text, font_fn, size, max_w, draw, floor=7):
    s = size
    while s > floor:
        f = font_fn(s)
        if draw.textlength(text, font=f) <= max_w:
            return f
        s -= 1
    return font_fn(floor)

def fit_line(text, font_fn, size, max_w, draw, floor=8):
    """Shrink then truncate with an ellipsis so the line never exceeds max_w."""
    f = shrink_to_fit(text, font_fn, size, max_w, draw, floor=floor)
    if draw.textlength(text, font=f) <= max_w:
        return f, text
    words = text.split()
    while len(words) > 1:
        words.pop()
        trial = " ".join(words) + "…"
        if draw.textlength(trial, font=f) <= max_w:
            return f, trial
    return f, "…"

def rrect(draw, box, fill=None, outline=None, width=1, rad=4):
    draw.rounded_rectangle(box, radius=rad, fill=fill, outline=outline, width=width)

# ---- the day's stories (verified 27 Nov 2026) ----
LEADS = [
    dict(region="EUROPE", topic="BRUSSELS · BUDGET", tag="REPORTED",
         colour=(31, 78, 121), kind="chart",
         head="EU SUMMIT ENDS WITH NO DEAL",
         deck="Leaders quit the Brussels budget talks a day early. The €2 trillion plan and a €45bn Ukraine loan go to 17 December.",
         src="REUTERS"),
    dict(region="M. EAST", topic="KUWAIT · GULF", tag="CLAIM",
         colour=(169, 30, 38), kind="drone",
         head="DRONE KILLS 2 ITALIANS IN KUWAIT",
         deck="Two Rheinmetall technicians die at an air-defence station. Italy blames Iran; Tehran denies any role.",
         src="REUTERS"),
    dict(region="AMERICAS", topic="NEW YORK · WEATHER", tag="REPORTED",
         colour=(91, 74, 138), kind="storm",
         head="STORM DARKENS THANKSGIVING",
         deck="960,000 lose power on the US East Coast. The 100th Macy's parade is put off to Saturday.",
         src="REUTERS"),
]

PICS = [
    dict(n=4,  region="OCEANIA", tag="REPORTED", colour=(46, 125, 91), kind="seats",
         head="NZ HUNG AT 65–65", deck="Luxon's coalition falls one seat short. The new Opportunity Party holds the balance.", src="REUTERS"),
    dict(n=5,  region="AFRICA", tag="REPORTED", colour=(199, 123, 33), kind="fire",
         head="31 KILLED IN CAIRO TANKER FIRE", deck="A fuel tanker overturns and burns near Cairo. Police arrest a suspect.", src="REUTERS"),
    dict(n=6,  region="ASIA", tag="REPORTED", colour=(31, 110, 107), kind="atom",
         head="KIM IN PUSH FOR MORE NUKES", deck="North Korea's leader tours nuclear sites and orders wider tactical deployment.", src="KCNA"),
    dict(n=7,  region="EUROPE", tag="REPORTED", colour=(31, 78, 121), kind="oil",
         head="UKRAINE HITS RUSSIAN OIL", deck="Drones strike an oil plant in Kuban and a Su-34 airbase deep inside Russia.", src="KYIV POST"),
    dict(n=8,  region="M. EAST", tag="REPORTED", colour=(169, 30, 38), kind="refinery",
         head="HOUTHI HIT ON SAUDI REFINERY", deck="A strike on the Jazan plant kills one and disrupts operations.", src="REUTERS"),
    dict(n=9,  region="OCEANIA", tag="REPORTED", colour=(46, 125, 91), kind="shield",
         head="AUSTRALIA CURBS TECH GIANTS", deck="A new online safety law puts platforms in line for fines worth billions.", src="AP"),
    dict(n=10, region="M. EAST", tag="REPORTED", colour=(169, 30, 38), kind="building",
         head="9 KILLED IN GAZA STRIKES", deck="Israeli strikes hit Gaza City, including a Hamas deputy education minister.", src="REUTERS"),
    dict(n=11, region="AMERICAS", tag="REPORTED", colour=(91, 74, 138), kind="tag",
         head="BLACK FRIDAY OPENS", deck="US shoppers out from 5am. Adobe forecasts $12.9bn in online sales today.", src="ADOBE"),
    dict(n=12, region="ASIA", tag="REPORTED", colour=(31, 110, 107), kind="bank",
         head="SEOUL RAISES KEY RATE", deck="South Korea's central bank lifts rates to fight inflation.", src="BANK OF KOREA"),
    dict(n=13, region="M. EAST", tag="REPORTED", colour=(169, 30, 38), kind="ship",
         head="TWO TANKERS HIT BY MINES", deck="Iran reports two oil tankers struck by naval mines off Oman's Khasab port.", src="REUTERS"),
    dict(n=14, region="EUROPE", tag="REPORTED", colour=(31, 78, 121), kind="flag",
         head="UK CALLS UP 100,000 RESERVISTS", deck="Britain tells reservists to update details and join defence drills.", src="UK GOVT"),
    dict(n=15, region="AMERICAS", tag="REPORTED", colour=(91, 74, 138), kind="plane",
         head="FEDEX JET OFF MIAMI RUNWAY", deck="A cargo plane overruns the runway. All but one runway shut.", src="FAA"),
]

BRIEFS = [
    ("Trump urges Putin to halt aggression in Europe", "REUTERS", "EUROPE"),
    ("Zelenskyy rebukes Trump over Ukraine focus", "REUTERS", "EUROPE"),
    ("EU rejects US tariffs on overcapacity", "REUTERS", "EUROPE"),
    ("Russia readies mass attack on Ukraine energy", "ZELENSKY", "EUROPE"),
    ("Ebola in Congo hits 12,000 cases", "WHO", "AFRICA"),
    ("Myanmar defies UN genocide court order", "UN", "ASIA"),
    ("Argentina bars central bank money printing", "BUENOS AIRES", "AMERICAS"),
    ("Costa Rica bars UN envoy Albanese", "SAN JOSÉ", "AMERICAS"),
    ("Kenya court halts US-backed Ebola facility", "NAIROBI", "AFRICA"),
    ("Japan to test 1,000km missiles in India", "TOKYO", "ASIA"),
    ("Hong Kong marks year since fatal tower fire", "HONG KONG", "ASIA"),
    ("Drone sets 727 km/h speed record in Germany", "BERLIN", "EUROPE"),
    ("Global shipping set to stagnate in 2026", "UNCTAD", "EUROPE"),
    ("EU eases climate rules after COP31 flop", "BRUSSELS", "EUROPE"),
    ("Stocks wobble on AI profits, tariffs", "MARKETS", "AMERICAS"),
    ("Baghdad–Erbil talks to defuse federalism row", "BAGHDAD", "M. EAST"),
    ("Armenia to pull Russian border guards", "YEREVAN", "ASIA"),
    ("Taiwan local polls enter final campaign day", "TAIPEI", "ASIA"),
    ("Bangladesh garment workers clash over pay", "DHAKA", "ASIA"),
    ("Lebanon transport strikes amid fuel crisis", "BEIRUT", "M. EAST"),
    ("Iraq jails 11 for oil smuggling, 15 years each", "BAGHDAD", "M. EAST"),
    ("Sudan rejects Ethiopia dialogue offer", "KHARTOUM", "AFRICA"),
    ("Drone briefly intrudes into Latvia airspace", "RIGA", "EUROPE"),
    ("Spain election: the issues that decide it", "MADRID", "EUROPE"),
    ("Nvidia faces scrutiny over China links", "WASHINGTON", "AMERICAS"),
    ("Macy's parade moves to Saturday 8.30am", "NEW YORK", "AMERICAS"),
    ("Nashville's first Thanksgiving snow in 76 years", "NASHVILLE", "AMERICAS"),
    ("1.9m in Maryland told to conserve water", "MARYLAND", "AMERICAS"),
    ("400+ flights cancelled, 2,200 delayed", "FLIGHTAWARE", "AMERICAS"),
    ("New York declares storm state of emergency", "ALBANY", "AMERICAS"),
    ("Five residential blocks destroyed in Gaza City", "GAZA CITY", "M. EAST"),
    ("Ukraine's 'Operation Santa' aids occupied towns", "KYIV", "EUROPE"),
    ("Xi vows strict party discipline in China", "BEIJING", "ASIA"),
    ("Putin eases citizenship for Ukraine residents", "MOSCOW", "EUROPE"),
    ("Egypt arrests suspect in tanker crash", "CAIRO", "AFRICA"),
]

STATS = [
    ("960K", "WITHOUT POWER · US STORM"),
    ("65–65", "HUNG PARLIAMENT · NZ"),
    ("€2T", "EU BUDGET STALLED"),
    ("31", "KILLED · CAIRO FIRE"),
    ("12,000", "EBOLA CASES · CONGO"),
    ("$12.9B", "BLACK FRIDAY ONLINE"),
]

TIMELINE = [
    ("00:26", "US outages pass 960,000"),
    ("01:00", "NZ count: hung at 65–65"),
    ("05:00", "EU summit ends, no deal"),
    ("07:00", "Kuwait deaths confirmed"),
    ("10:00", "Black Friday doors open"),
    ("12:00", "Jazan refinery hit"),
]

PINS = [
    (1, "Brussels", 470, 78), (2, "Cairo", 540, 108), (3, "Kuwait", 590, 112),
    (4, "Wellington", 880, 185), (5, "Pyongyang", 800, 78), (6, "Kyiv", 520, 66),
    (7, "Jazan", 575, 132), (8, "Washington", 195, 88),
]

# ---- small flat scenes, one per story kind ----
def scene(draw, kind, x, y, w, h, colour):
    """Draw a simple flat illustration for a story inside (x,y,w,h)."""
    bg = (233, 226, 210)
    draw.rectangle([x, y, x + w, y + h], fill=bg)
    cx, cy = x + w // 2, y + h // 2
    if kind == "chart":
        base = y + h - 12
        vals = [0.35, 0.55, 0.45, 0.8, 0.62]
        bw = max(6, (w - 20) // 5 - 3)
        step = (w - 16) // 5
        for i, v in enumerate(vals):
            bx = x + 8 + i * step
            bh = int((h - 24) * v)
            draw.rectangle([bx, base - bh, bx + bw, base], fill=colour)
        draw.line([x + 4, base, x + w - 4, base], fill=INK, width=2)
        draw.line([x + 8, y + 8, x + w - 8, y + 8], fill=CRIMSON, width=2)
    elif kind == "drone":
        draw.rectangle([x, y, x + w, y + h], fill=(38, 48, 66))
        draw.ellipse([x + w - 26, y + 8, x + w - 8, y + 26], outline=GOLD, width=2)
        draw.ellipse([x + w - 20, y + 14, x + w - 14, y + 20], outline=GOLD, width=1)
        # quad-rotor drone: body bar, four arms, rotor discs
        draw.rectangle([cx - 26, cy - 14, cx + 26, cy - 4], fill=(200, 205, 215))
        draw.ellipse([cx - 6, cy - 12, cx + 6, cy - 6], fill=CRIMSON)
        for sx in (-34, -12, 12, 34):
            draw.line([cx + sx - 8, cy - 9, cx + sx + 8, cy - 9],
                      fill=(140, 150, 170), width=3)
        # explosion burst below the drone
        bx, by = cx, cy + 22
        for ang, ln in [(0, 16), (45, 12), (90, 17), (135, 12), (180, 16),
                        (225, 12), (270, 17), (315, 12)]:
            import math
            dx, dy = math.cos(math.radians(ang)), math.sin(math.radians(ang))
            draw.line([bx - dx * 6, by - dy * 6, bx + dx * ln, by + dy * ln],
                      fill=(214, 90, 20), width=3)
        draw.ellipse([bx - 7, by - 7, bx + 7, by + 7], fill=GOLD)
    elif kind == "storm":
        draw.rectangle([x, y, x + w, y + h], fill=(44, 52, 68))
        draw.ellipse([x + 8, y + 8, x + 34, y + 30], fill=(90, 100, 120))
        draw.ellipse([x + 26, y + 4, x + 56, y + 30], fill=(110, 120, 140))
        draw.ellipse([x + 48, y + 10, x + 74, y + 30], fill=(90, 100, 120))
        for i in range(5):
            rx = x + 14 + i * 13
            draw.line([rx, y + 34, rx - 4, y + h - 8], fill=(140, 160, 190), width=2)
        draw.polygon([(cx + 22, y + 34), (cx + 10, y + 52), (cx + 18, y + 52),
                      (cx + 8, y + h - 6), (cx + 26, y + 54), (cx + 18, y + 54)],
                     fill=GOLD)
    elif kind == "seats":
        sp = max(7, (w - 20) // 6)
        for r in range(3):
            for c in range(6):
                sx = x + 8 + c * sp
                sy = y + 10 + r * 13
                col = CRIMSON if (r == 0 and c < 3) else (TEAL if r == 2 else colour)
                draw.ellipse([sx, sy, sx + 7, sy + 7], fill=col)
        draw.line([x + 8, y + h - 8, x + w - 8, y + h - 8], fill=INK, width=2)
    elif kind == "fire":
        draw.polygon([(cx, y + 6), (cx + 18, y + 30), (cx + 10, y + 30),
                      (cx + 20, y + h - 8), (cx - 20, y + h - 8), (cx - 10, y + 30),
                      (cx - 18, y + 30)], fill=(214, 90, 20))
        draw.polygon([(cx, y + 22), (cx + 9, y + 38), (cx - 9, y + 38)], fill=GOLD)
    elif kind == "atom":
        draw.ellipse([cx - 7, cy - 7, cx + 7, cy + 7], fill=CRIMSON)
        draw.ellipse([x + 6, y + 6, x + w - 6, y + h - 6], outline=colour, width=2)
        draw.ellipse([x + 4, y + h // 2 - 14, x + w - 4, y + h // 2 + 14],
                     outline=colour, width=2)
    elif kind == "oil":
        draw.rectangle([x + 10, y + h - 22, x + w - 10, y + h - 8], fill=INK)
        draw.polygon([(cx - 14, y + h - 22), (cx - 4, y + 8), (cx + 4, y + 8),
                      (cx + 14, y + h - 22)], fill=colour)
        draw.polygon([(cx + 8, y + 16), (cx + 20, y + 30), (cx + 12, y + 30)],
                     fill=(214, 90, 20))
    elif kind == "refinery":
        sp = (w - 16) // 3
        for i, bh in enumerate([26, 40, 32]):
            bx = x + 8 + i * sp
            draw.rectangle([bx, y + h - 8 - bh, bx + 12, y + h - 8], fill=colour)
        draw.polygon([(x + w - 22, y + 10), (x + w - 12, y + 26), (x + w - 22, y + 26)],
                     fill=(214, 90, 20))
        draw.rectangle([x + 8, y + h - 8, x + w - 8, y + h - 4], fill=INK)
    elif kind == "shield":
        draw.polygon([(cx, y + 6), (cx + 22, y + 14), (cx + 22, y + 34),
                      (cx, y + h - 8), (cx - 22, y + 34), (cx - 22, y + 14)], fill=colour)
        draw.line([cx - 10, cy + 2, cx - 2, cy + 10], fill=CREAM, width=3)
        draw.line([cx - 2, cy + 10, cx + 12, cy - 8], fill=CREAM, width=3)
    elif kind == "building":
        sp = (w - 18) // 3
        for i, bh in enumerate([30, 44, 36]):
            bx = x + 6 + i * sp
            draw.rectangle([bx, y + h - 8 - bh, bx + 12, y + h - 8], fill=colour)
            for wy in range(2):
                draw.rectangle([bx + 2, y + h - 8 - bh + 6 + wy * 12, bx + 10,
                                y + h - 8 - bh + 12 + wy * 12], fill=CREAM)
    elif kind == "tag":
        draw.polygon([(x + 10, y + 10), (x + w - 16, y + 10), (x + w - 6, y + 22),
                      (x + w - 16, y + h - 10), (x + 10, y + h - 10)], fill=colour)
        draw.ellipse([x + 16, cy - 4, x + 24, cy + 4], fill=PAPER)
        draw.text((x + 30, cy - 8), "$", font=sans(16, True), fill=CREAM)
    elif kind == "bank":
        draw.polygon([(x + 6, y + 16), (cx, y + 4), (x + w - 6, y + 16)], fill=colour)
        sp = (w - 24) // 4
        for i in range(4):
            bx = x + 8 + i * sp
            draw.rectangle([bx, y + 20, bx + 7, y + h - 12], fill=colour)
        draw.rectangle([x + 6, y + h - 12, x + w - 6, y + h - 6], fill=colour)
    elif kind == "ship":
        draw.polygon([(x + 8, y + h - 20), (x + w - 8, y + h - 20),
                      (x + w - 18, y + h - 8), (x + 18, y + h - 8)], fill=colour)
        draw.rectangle([cx - 3, y + 8, cx + 3, y + h - 22], fill=INK)
        draw.polygon([(cx + 3, y + 10), (cx + 22, y + 20), (cx + 3, y + 20)], fill=CRIMSON)
        draw.line([x + 4, y + h - 4, x + w - 4, y + h - 4], fill=STEEL, width=2)
    elif kind == "flag":
        draw.rectangle([x + 12, y + 8, x + w - 12, y + h - 14], fill=colour)
        draw.line([x + 16, y + 12, x + w - 16, y + h - 18], fill=CREAM, width=3)
        draw.line([x + w - 16, y + 12, x + 16, y + h - 18], fill=CREAM, width=3)
    elif kind == "plane":
        draw.polygon([(x + 8, cy), (cx - 6, cy - 12), (x + w - 8, cy - 4),
                      (x + w - 8, cy + 4), (cx - 6, cy + 12)], fill=colour)
        draw.polygon([(cx - 8, cy - 4), (cx + 4, cy - 20), (cx + 12, cy - 4)],
                     fill=colour)
        draw.polygon([(cx - 8, cy + 4), (cx + 4, cy + 20), (cx + 12, cy + 4)],
                     fill=colour)
    draw.rectangle([x, y, x + w, y + h], outline=(200, 192, 172), width=1)

# ---- section builders ----
def masthead(draw):
    draw.rectangle([0, 0, W, 118], fill=NAVY)
    draw.rectangle([0, 0, W, 6], fill=CRIMSON)
    draw.text((MX, 16), "T H E   W O R L D   I N   O N E   D A Y", font=sans(13, True), fill=GOLD)
    draw.text((MX, 34), "THE 27TH", font=serif(62, True), fill=CREAM)
    rx = W - MX
    d1 = "FRIDAY 27 NOVEMBER 2026"
    d2 = "50 STORIES  ·  6 REGIONS"
    d3 = "ONE DAY. ONE PAGE."
    draw.text((rx - draw.textlength(d1, font=serif(17, True)), 26), d1,
              font=serif(17, True), fill=CREAM)
    draw.text((rx - draw.textlength(d2, font=sans(12, True)), 52), d2,
              font=sans(12, True), fill=GOLD)
    draw.text((rx - draw.textlength(d3, font=sans(11)), 76), d3,
              font=sans(11), fill=(180, 190, 205))
    draw.rectangle([0, 112, W, 118], fill=GOLD)

def subhead(draw, y):
    items = ["EU SUMMIT ENDS WITH NO DEAL",
             "DRONE KILLS 2 ITALIANS IN KUWAIT",
             "STORM DARKENS THANKSGIVING"]
    f = serif(13, True)
    total = sum(draw.textlength(t, font=f) for t in items) + 2 * 40
    x = (W - total) // 2
    for i, t in enumerate(items):
        draw.text((x, y), t, font=f, fill=CRIMSON)
        x += draw.textlength(t, font=f)
        if i < 2:
            draw.text((x + 12, y), "·", font=f, fill=GOLD)
            x += 40
    draw.line([MX, y + 24, W - MX, y + 24], fill=RULE, width=1)
    return y + 30

def stats_strip(draw, y):
    bw = (W - 2 * MX - 5 * 8) // 6
    for i, (num, cap) in enumerate(STATS):
        x = MX + i * (bw + 8)
        rrect(draw, [x, y, x + bw, y + 52], fill=(255, 255, 255),
              outline=(200, 192, 172), width=1, rad=3)
        draw.rectangle([x, y, x + 4, y + 52], fill=REGION_COLOUR[
            ["AMERICAS", "OCEANIA", "EUROPE", "AFRICA", "AFRICA", "AMERICAS"][i]])
        nf = shrink_to_fit(num, lambda s: serif(s, True), 21, bw - 16, draw)
        draw.text((x + 10, y + 4), num, font=nf, fill=NAVY)
        cf = sans(8, True)
        cap_lines = wrap(cap, cf, bw - 16, draw)
        para(draw, x + 10, y + 30, cap_lines[:1], cf, STEEL, leading=10)
    return y + 52

def region_and_timeline(draw, y):
    counts = {"EUROPE": 14, "M. EAST": 8, "AFRICA": 5, "ASIA": 9, "AMERICAS": 12, "OCEANIA": 2}
    x = MX
    f = sans(9, True)
    for name, n in counts.items():
        seg = f"{name} {n}"
        wseg = draw.textlength(seg, font=f) + 18
        draw.rectangle([x, y, x + wseg, y + 16], fill=REGION_COLOUR[name])
        draw.text((x + 9, y + 3), seg, font=f, fill=(255, 255, 255))
        x += wseg + 4
    y += 22
    draw.rectangle([0, y, W, y + 26], fill=INK)
    draw.text((MX, y + 6), "THE DAY IN UTC", font=sans(10, True), fill=GOLD)
    tx = MX + 132
    for t, what in TIMELINE:
        draw.text((tx, y + 6), t, font=sans(9, True), fill=GOLD)
        tx += draw.textlength(t, font=sans(9, True)) + 5
        wf = shrink_to_fit(what, sans, 9, 100, draw)
        draw.text((tx, y + 6), what, font=wf, fill=CREAM)
        tx = MX + 132 + (TIMELINE.index((t, what)) + 1) * 141
    return y + 26

def leads(draw, y):
    colw = (W - 2 * MX - 2 * 12) // 3
    h = 172
    for i, lead in enumerate(LEADS):
        x = MX + i * (colw + 12)
        scene(draw, lead["kind"], x, y, colw, 88, lead["colour"])
        ky = y + 96
        tag_col = CRIMSON if lead["tag"] == "CLAIM" else TEAL
        draw.text((x, ky), f"{lead['topic']}", font=sans(9, True), fill=lead["colour"])
        tw = draw.textlength(lead["tag"], font=sans(8, True)) + 10
        draw.rectangle([x + colw - tw, ky - 1, x + colw, ky + 11], fill=tag_col)
        draw.text((x + colw - tw + 5, ky + 1), lead["tag"], font=sans(8, True),
                  fill=(255, 255, 255))
        hy = ky + 15
        hf = shrink_to_fit(lead["head"], lambda s: serif(s, True), 17, colw, draw)
        lines = wrap(lead["head"], hf, colw, draw)
        hy = para(draw, x, hy, lines[:2], hf, INK, leading=hf.size + 2)
        dy = hy + 3
        df = sans(10)
        dlines = wrap(lead["deck"], df, colw, draw)
        dy = para(draw, x, dy, dlines[:3], df, (60, 60, 60), leading=13)
        draw.text((x, y + h - 12), lead["src"], font=sans(8, True), fill=STEEL)
        draw.line([x, y + h - 2, x + colw, y + h - 2], fill=(200, 192, 172), width=1)
    return y + h

def section_head(draw, y, text):
    draw.text((MX, y), text, font=sans(11, True), fill=NAVY)
    draw.line([MX, y + 16, W - MX, y + 16], fill=GOLD, width=2)
    return y + 22

def pics_grid(draw, y):
    colw = (W - 2 * MX - 3 * 10) // 4
    rowh = 74
    for idx, p in enumerate(PICS):
        r, c = divmod(idx, 4)
        x = MX + c * (colw + 10)
        yy = y + r * (rowh + 6)
        scene(draw, p["kind"], x, yy, 58, 50, p["colour"])
        draw.ellipse([x + 2, yy + 2, x + 20, yy + 20], fill=p["colour"])
        num = str(p["n"])
        draw.text((x + 11 - draw.textlength(num, font=sans(10, True)) / 2, yy + 5),
                  num, font=sans(10, True), fill=(255, 255, 255))
        tx = x + 66
        tw = colw - 66
        draw.text((tx, yy), p["region"], font=sans(8, True),
                  fill=REGION_COLOUR[p["region"]])
        tag_col = CRIMSON if p["tag"] == "CLAIM" else TEAL
        twd = draw.textlength(p["tag"], font=sans(8, True)) + 8
        draw.rectangle([x + colw - twd, yy, x + colw, yy + 11], fill=tag_col)
        draw.text((x + colw - twd + 4, yy + 1), p["tag"], font=sans(8, True),
                  fill=(255, 255, 255))
        hf = shrink_to_fit(p["head"], lambda s: sans(s, True), 10, tw, draw)
        hlines = wrap(p["head"], hf, tw, draw)
        hy = para(draw, tx, yy + 13, hlines[:2], hf, INK, leading=12)
        df = sans(8)
        dlines = wrap(p["deck"], df, tw, draw)
        para(draw, tx, hy + 1, dlines[:2], df, (60, 60, 60), leading=10)
        draw.text((tx, yy + rowh - 11), p["src"], font=sans(8, True), fill=STEEL)
    return y + 3 * rowh + 2 * 6

def world_map(draw, y):
    draw.rectangle([MX, y, W - MX, y + 86], fill=(233, 226, 210),
                   outline=(200, 192, 172), width=1)
    land = (206, 197, 176)
    # rough continent blobs
    draw.polygon([(52, y + 10), (180, y + 4), (272, y + 12), (262, y + 44),
                  (200, y + 50), (120, y + 46), (62, y + 30)], fill=land)
    draw.polygon([(248, y + 56), (296, y + 54), (312, y + 78), (282, y + 84),
                  (254, y + 68)], fill=land)
    draw.polygon([(478, y + 8), (542, y + 4), (558, y + 18), (540, y + 30),
                  (498, y + 30), (476, y + 18)], fill=land)
    draw.polygon([(478, y + 34), (542, y + 32), (558, y + 58), (540, y + 82),
                  (498, y + 80), (476, y + 54)], fill=land)
    draw.polygon([(568, y + 4), (856, y + 2), (896, y + 24), (858, y + 54),
                  (700, y + 58), (598, y + 38), (572, y + 18)], fill=land)
    draw.polygon([(878, y + 60), (922, y + 58), (934, y + 74), (900, y + 80),
                  (884, y + 70)], fill=land)
    pins = [(1, "Brussels", 505, y + 18), (2, "Cairo", 542, y + 46),
            (3, "Kuwait", 592, y + 44), (4, "Wellington", 906, y + 70),
            (5, "Pyongyang", 800, y + 20), (6, "Kyiv", 546, y + 10),
            (7, "Jazan", 568, y + 62), (8, "Washington", 190, y + 26)]
    for n, name, px, py in pins:
        draw.ellipse([px - 8, py - 8, px + 8, py + 8], fill=CRIMSON,
                     outline=(255, 255, 255), width=1)
        s = str(n)
        draw.text((px - draw.textlength(s, font=sans(9, True)) / 2, py - 6), s,
                  font=sans(9, True), fill=(255, 255, 255))
    labels = [(1, "BRUSSELS", 505, y + 18, -1), (3, "KUWAIT", 592, y + 44, 1),
              (4, "WELLINGTON", 906, y + 70, -1), (8, "WASHINGTON", 190, y + 26, -1)]
    for _n, name, px, py, side in labels:
        lf = sans(8, True)
        lw = draw.textlength(name, font=lf)
        lx = px - lw - 12 if side < 0 else px + 12
        draw.text((lx, py - 5), name, font=lf, fill=INK)
    return y + 86

def briefs(draw, y):
    colw = (W - 2 * MX - 3 * 10) // 4
    rows = 9
    rh = 18
    for idx, (head, src, region) in enumerate(BRIEFS):
        c, r = divmod(idx, rows)
        x = MX + c * (colw + 10)
        yy = y + r * rh
        num = str(idx + 16)
        draw.text((x, yy), num, font=sans(9, True), fill=CRIMSON)
        nx = x + 22
        sf = sans(8, True)
        sw = draw.textlength(src, font=sf)
        avail = colw - 22 - sw - 6
        hf, head = fit_line(head, sans, 10, avail, draw, floor=8)
        draw.text((nx, yy), head, font=hf, fill=INK)
        hw = draw.textlength(head, font=hf)
        draw.text((nx + hw + 4, yy + 1), src, font=sf,
                  fill=REGION_COLOUR[region])
    return y + rows * rh

def footer(draw, y):
    draw.line([MX, y, W - MX, y], fill=RULE, width=1)
    f = sans(8)
    t = "DATE CHECK — FRIDAY 27 NOVEMBER 2026  ·  EVERY STORY SOURCED  ·  THE 27TH"
    draw.text(((W - draw.textlength(t, font=f)) / 2, y + 5), t, font=f, fill=STEEL)

def render():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    masthead(d)
    y = 124
    y = subhead(d, y)
    y = stats_strip(d, y + 6)
    y = region_and_timeline(d, y + 6)
    y = leads(d, y + 6)
    y = section_head(d, y + 6, "THE PICTURES — 12 STORIES IN PICTURES")
    y = pics_grid(d, y)
    y = section_head(d, y + 6, "WHERE IT HAPPENED — 8 PLACES ON THE MAP")
    y = world_map(d, y)
    y = section_head(d, y + 6, "ALSO ON FRIDAY 27 NOVEMBER — 35 MORE STORIES")
    y = briefs(d, y)
    footer(d, y + 6)
    return img

if __name__ == "__main__":
    out = os.path.join(HERE, "entry.png")
    render().save(out, "PNG", optimize=True)
    print("wrote", out, os.path.getsize(out), "bytes")
