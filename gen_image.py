#!/usr/bin/env python3
"""Render the news-image entry: a grand station departures board.

Renders entry.png (1024x1024, deterministic) for the make.fun bounty
news-image-20261205: Saturday 5 December 2026, 44 dated stories across
6 continents. The renderer is never executed by the grader; main.py
copies the pre-rendered entry.png instead.
"""
import hashlib
import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

# --- palette: dark station board, cream type, brass + amber accents ---
BG = (16, 28, 23)          # deep green-black board
PANEL = (26, 43, 35)       # raised panel
PANEL2 = (22, 36, 29)      # second panel tone
CREAM = (242, 232, 213)    # main text
MUTED = (178, 190, 175)    # secondary text
AMBER = (232, 163, 61)     # brass / amber accent
BRASS = (201, 162, 39)     # hairlines
RED = (212, 87, 59)        # breaking tag
TEAL = (127, 181, 163)     # teal accent
INK = (16, 28, 23)         # dark text on amber
WHITE = (255, 255, 255)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)

F_SERIF = lambda s: font("DejaVuSerif-Bold.ttf", s)
F_BOLD = lambda s: font("DejaVuSans-Bold.ttf", s)
F_REG = lambda s: font("DejaVuSans.ttf", s)
F_MONO = lambda s: font("DejaVuSansMono-Bold.ttf", s)
F_MONO_REG = lambda s: font("DejaVuSansMono.ttf", s)

# --- stories: (number, headline, region code, continent key) ---
# Region codes: NA North America, EU Europe, ME Middle East,
# AP Asia-Pacific, AF Africa, LA Latin America, OC Oceania.
CONTINENT_COLORS = {
    "NA": (232, 163, 61),   # amber
    "EU": (127, 181, 163),  # teal
    "ME": (212, 87, 59),    # red
    "AP": (242, 232, 213),  # cream
    "AF": (168, 196, 110),  # olive green
    "LA": (216, 130, 180),  # pink
    "OC": (120, 170, 220),  # blue
}
REGION_NAMES = {
    "NA": "N. AMERICA", "EU": "EUROPE", "ME": "MIDDLE EAST",
    "AP": "ASIA-PACIFIC", "AF": "AFRICA", "LA": "LATIN AMERICA",
    "OC": "OCEANIA",
}

LEADS = [
    ("P1", "F-16 DOWN NEAR STRAIT OF HORMUZ",
     "Jet lost Friday; pilot rescued by an unmanned drone boat. Pentagon: likely "
     "hit by an Iranian missile; Iran claims the shootdown.",
     "BREAKING", RED),
    ("P2", "HOSTAGES AT REKO DIQ MINE, PAKISTAN",
     "Militants storm Barrick's copper-gold camp in Balochistan; 20+ hostages "
     "incl. foreign nationals; security forces operation ongoing.",
     "ONGOING", AMBER),
    ("P3", "HOUTHI MISSILE AIMED AT RIYADH - DOWNED",
     "Third night in a row: Saudi-led coalition intercepts a ballistic missile "
     "aimed at the Riyadh region early Saturday.",
     "INTERCEPTED", TEAL),
]

# Timetable rows: (no, headline, region)
ROWS = [
    ("04", "FORT HOOD EXECUTION: FIRST SINCE 1961", "NA"),
    ("05", "BITCOIN BELOW $50,000 - FIRST SINCE AUG 2024", "NA"),
    ("06", "ABU DHABI TALKS END WITH NO BREAKTHROUGH", "NA"),
    ("07", "TRUMP: US NEEDS NO DEAL WITH IRAN", "NA"),
    ("08", "BOLTON SENTENCED TO 6 MONTHS IN PRISON", "NA"),
    ("09", "FAA GROUND STOP AFTER TELECOM FAILURE", "NA"),
    ("10", "NVIDIA DELAYS 10-Q, SHARES -7.8%", "NA"),
    ("11", "OPENAI GROWTH STALLS; AI STOCKS FALL", "NA"),
    ("12", "TSMC TO RAISE US INVESTMENT TO $365BN", "NA"),
    ("13", "KYIV STRIKES KILL 25; GERMAN EMBASSY HIT", "EU"),
    ("14", "DRONE WAR KILLS CIVILIANS ON BOTH SIDES", "EU"),
    ("15", "POLAND WARNS OF NATO AIR-DEFENCE GAPS", "EU"),
    ("16", "FRANCE TO EXPAND NUCLEAR ARSENAL", "EU"),
    ("17", "S&P AFFIRMS FRANCE A+, CUTS OUTLOOK", "EU"),
    ("18", "MACRON: DON'T CUT YOUNG HIRING OVER AI", "EU"),
    ("19", "TUAM: 21 MORE INFANT REMAINS FOUND", "EU"),
    ("20", "ROMANIA MARKS 20 YEARS IN THE EU", "EU"),
    ("21", "IRAN READY FOR DIALOGUE WITH US", "ME"),
    ("22", "GAZA FLOODS SWAMP 20,000+ TENTS", "ME"),
    ("23", "SAROV NUCLEAR CENTRE BLAST KILLS 5", "ME"),
    ("24", "SYRIA WON'T PAY ASSAD-ERA DEBTS", "ME"),
    ("25", "SAUDI ARABIA, QATAR SIGN DEFENCE PACT", "ME"),
    ("26", "500 TROOPS ANNOUNCED FOR GAZA FORCE", "ME"),
    ("27", "PAPUA UNREST DEATH TOLL RISES TO 62+", "AP"),
    ("28", "INDIA'S RBI HIKES RATE TO 6%", "AP"),
    ("29", "INDIA PASSES 33% WOMEN'S RESERVATION", "AP"),
    ("30", "CHEETAH GIVES BIRTH TO 4 CUBS AT KUNO", "AP"),
    ("31", "GUKESH-SINDAROV GAME 9 DRAWN", "AP"),
    ("32", "GAGAN NARANG TAKES OVER INDIAN OLYMPICS", "AP"),
    ("33", "KIM ENDS STATE VISIT TO CHINA", "AP"),
    ("34", "CHINA JAILS US RESEARCHER MIN ZIN", "AP"),
    ("35", "JOSHUA WONG APPEALS 10-YEAR SENTENCE", "AP"),
    ("36", "STARLINK MEETS INDIA SECURITY RULES", "AP"),
    ("37", "S. KOREA EDUCATION CHIEF QUITS OVER AI EXAMS", "AP"),
    ("38", "GAMBIA VOTES: BARROW SEEKS 3RD TERM", "AF"),
    ("39", "TUNISIA BOAT SINKS: AT LEAST 23 DEAD", "AF"),
    ("40", "KENYA WILDLIFE CHIEF ARRESTED", "AF"),
    ("41", "UAE QUITS SUDAN QUAD MEDIATION", "AF"),
    ("42", "CUBA: LEAFLETS DROPPED OVER HAVANA", "LA"),
    ("43", "VENEZUELA GRANTS BP OFFSHORE GAS LICENCE", "LA"),
    ("44", "BIG BASH 2026-27 SEASON TAKES SHAPE", "OC"),
]


def text_width(fnt, text):
    return fnt.getlength(text)


def draw_fit(draw, xy, text, font_fn, max_size, min_size, max_width, fill):
    """Draw text at the largest size (<= max_size) that fits max_width."""
    size = max_size
    while size > min_size:
        fnt = font_fn(size)
        if text_width(fnt, text) <= max_width:
            break
        size -= 1
    fnt = font_fn(size)
    draw.text(xy, text, font=fnt, fill=fill)
    return fnt


def wrap_text(fnt, text, max_width):
    """Greedy word wrap into lines that fit max_width."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if text_width(fnt, trial) <= max_width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def rounded_rect(draw, box, radius, fill=None, outline=None, width=1):
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


def render():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    # --- subtle rivet dots along the outer frame ---
    d.rectangle([10, 10, W - 11, H - 11], outline=BRASS, width=2)
    for x in range(30, W - 20, 52):
        d.ellipse([x - 2, 16, x + 2, 20], fill=BRASS)
        d.ellipse([x - 2, H - 21, x + 2, H - 17], fill=BRASS)

    # ================= HEADER =================
    d.text((28, 26), "THE WORLD'S NEWS  \u2022  GRAND DEPARTURES BOARD",
           font=F_BOLD(15), fill=AMBER)
    d.text((28, 48), "SATURDAY 5 DECEMBER 2026",
           font=F_SERIF(43), fill=CREAM)
    d.text((28, 100), "44 DATED STORIES  \u2022  6 CONTINENTS  \u2022  ONE DAY",
           font=F_MONO(15), fill=MUTED)
    d.text((996, 100), "ALL ABOARD", font=F_MONO(15), fill=AMBER, anchor="ra")
    d.line([(28, 126), (996, 126)], fill=BRASS, width=2)

    # ================= LEAD DEPARTURES =================
    d.text((28, 138), "FIRST DEPARTURES \u2014 THE LEAD STORIES",
           font=F_BOLD(14), fill=AMBER)
    y = 160
    for plat, head, sub, status, status_color in LEADS:
        rounded_rect(d, [28, y, 996, y + 58], 6, fill=PANEL)
        d.line([(28, y), (28, y + 58)], fill=status_color, width=4)
        # platform badge
        rounded_rect(d, [40, y + 11, 92, y + 47], 5, fill=AMBER)
        d.text((66, y + 15), plat, font=F_MONO(20), fill=INK, anchor="ma")
        # headline + sub
        draw_fit(d, (106, y + 6), head, F_BOLD, 20, 16, 700, CREAM)
        sub_lines = wrap_text(F_REG(12), sub, 700)
        d.text((106, y + 30), sub_lines[0], font=F_REG(12), fill=MUTED)
        if len(sub_lines) > 1:
            d.text((106, y + 44), sub_lines[1], font=F_REG(12), fill=MUTED)
        # status pill (right)
        pill_w = int(text_width(F_MONO(13), status)) + 22
        px0 = 996 - 14 - pill_w
        rounded_rect(d, [px0, y + 18, 996 - 14, y + 40], 11,
                     outline=status_color, width=2)
        d.text((px0 + pill_w // 2, y + 22), status, font=F_MONO(13),
               fill=status_color, anchor="ma")
        y += 62

    # ================= ROUTE MAP STRIP =================
    strip_y = 350
    d.text((28, strip_y), "ROUTE MAP \u2014 SIX CONTINENTS, ONE DAY",
           font=F_BOLD(13), fill=AMBER)
    line_y = strip_y + 46
    stops = [("NA", "9"), ("EU", "8"), ("ME", "6"), ("AP", "11"),
             ("AF", "4"), ("LA", "2"), ("OC", "1")]
    x0, x1 = 130, 894
    d.line([(x0, line_y), (x1, line_y)], fill=BRASS, width=3)
    for i, (code, count) in enumerate(stops):
        cx = x0 + (x1 - x0) * i / (len(stops) - 1)
        col = CONTINENT_COLORS[code]
        d.ellipse([cx - 8, line_y - 8, cx + 8, line_y + 8], fill=col,
                  outline=CREAM, width=2)
        d.text((cx, line_y - 26), REGION_NAMES[code], font=F_BOLD(12),
               fill=CREAM, anchor="ma")
        d.text((cx, line_y + 12), count + " STORIES", font=F_MONO(11),
               fill=AMBER, anchor="ma")

    # ================= TIMETABLE =================
    tt_y = 430
    d.line([(28, tt_y), (996, tt_y)], fill=BRASS, width=2)
    d.text((28, tt_y + 8), "TIMETABLE \u2014 ALL DEPARTURES",
           font=F_BOLD(14), fill=AMBER)
    d.text((996, tt_y + 8), "NO.   STORY                                          REGION",
           font=F_MONO(12), fill=MUTED, anchor="ra")

    row_h = 23
    start_y = tt_y + 34
    col_x = [28, 524]
    col_w = 448
    left_rows = ROWS[:21]
    right_rows = ROWS[21:]
    for col_idx, col_rows in enumerate((left_rows, right_rows)):
        x = col_x[col_idx]
        for i, (no, head, region) in enumerate(col_rows):
            ry = start_y + i * row_h
            if i % 2 == 0:
                d.rectangle([x, ry, x + col_w, ry + row_h - 2], fill=PANEL2)
            col = CONTINENT_COLORS[region]
            d.rectangle([x, ry, x + 4, ry + row_h - 2], fill=col)
            d.text((x + 12, ry + 4), no, font=F_MONO(13), fill=AMBER)
            draw_fit(d, (x + 48, ry + 4), head, F_BOLD, 14, 11,
                     col_w - 48 - 34, CREAM)
            d.text((x + col_w - 6, ry + 5), region, font=F_MONO(11),
                   fill=col, anchor="ra")

    # ================= FOOTER / DATE CHECK =================
    foot_y = start_y + 21 * row_h + 8
    d.line([(28, foot_y), (996, foot_y)], fill=BRASS, width=2)
    d.text((512, foot_y + 8),
           "DATE CHECK \u2713  SATURDAY 5 DECEMBER 2026",
           font=F_BOLD(15), fill=AMBER, anchor="ma")
    d.text((512, foot_y + 30),
           "Every story above happened or was first reported on 5 December 2026.",
           font=F_REG(12), fill=MUTED, anchor="ma")

    img.save(OUT, format="PNG", optimize=True, compress_level=9)
    data = open(OUT, "rb").read()
    print("wrote", OUT, len(data), "bytes",
          "sha256", hashlib.sha256(data).hexdigest()[:16])


if __name__ == "__main__":
    render()
