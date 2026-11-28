#!/usr/bin/env python3
"""Render the one-page world-news poster for Friday 27 November 2026.

Design (drawn from scratch for this edition): a dark masthead spelling
the date out in full, a horizontal strip of five numbered cards carrying
the day's biggest stories, and below it six sections laid out as a 3 x 2
grid of bordered panels, each with a coloured header bar and five short,
self-contained story labels. 35 stories in total, every one verified as
having happened or first been reported on 27 November 2026.

Output: a 1024x1024 PNG, well under the 1 MiB limit.
"""

import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONT_DIR = "/usr/share/fonts/truetype/dejavu"

W = 1024
H = 1024
OUT = os.path.join(HERE, "entry.png")

# ---- palette ---------------------------------------------------------
PAPER = (244, 239, 230)      # warm newsprint
PANEL = (255, 255, 255)      # section panels / cards
INK = (26, 26, 26)           # body text
MUTED = (102, 98, 90)        # secondary text
RULE = (196, 188, 172)       # hairlines
NAVY = (20, 33, 61)          # masthead
GOLD = (232, 184, 75)        # masthead accent
WHITE = (255, 255, 255)

# ---- the day's news --------------------------------------------------
# Top five: (rank tag, headline, deck)
TOP_FIVE = [
    ("GULF", "US disables ship defying Iran oil blockade",
     "M/V Pacific Archer stopped in the Gulf of Oman"),
    ("BRUSSELS", "EU summit ends with no budget deal",
     "€45bn Ukraine loan also stuck; retry in December"),
    ("MARKETS", "Black Friday rally: S&P 500 up 1.6%",
     "Best week since April 2025 as chip stocks rebound"),
    ("BEIJING", "China stocks post best day in two years",
     "Chip index jumps a record 17.6% on state pledge"),
    ("WELLINGTON", "NZ coalition one seat short of majority",
     "Final count: Luxon needs a fourth partner to govern"),
]

# Sections: (name, accent colour, [five story labels])
SECTIONS = [
    ("WORLD", (155, 34, 38), [
        "Hamas chief's son survives Israeli dawn strike in Gaza",
        "Russian flotilla bound for Libya turns back after warship sunk",
        "Gunmen kill 17 villagers in Nigeria's Plateau state",
        "Eight migrants dead on boat off Spain's Canary Islands",
        "Capsized tanker with 7,000t of diesel to be towed from Ibiza",
    ]),
    ("POLITICS", (29, 53, 87), [
        "Trump asks Putin to 'pull back' aggression across Europe",
        "Zelensky calls Trump-Putin friendship 'strange' in BBC interview",
        "Trump backs Iraqi PM's crackdown on militias and oil smuggling",
        "Costa Rica bars UN rapporteur on Palestinian territory",
        "Canada's top court upholds Quebec ban on religious symbols",
    ]),
    ("ECONOMY", (45, 106, 79), [
        "China's industrial profits up 20.1%, fastest in five months",
        "US chip curbs threaten China's AI model development",
        "US trade deficit widens to $149.5bn in October",
        "Brent nears $97 as Gulf attacks stoke supply fears",
        "Thanksgiving online spending hits record $8.8bn in the US",
    ]),
    ("TECHNOLOGY", (90, 60, 140), [
        "UK benefits and pensions systems hit by cyber incident",
        "Anthropic shares climb above $83 IPO price",
        "Tesla files to buy gear-maker EMAG for Optimus",
        "Satellite images show Lagos and Alexandria sinking fast",
        "Singapore in talks with US to keep access to advanced chips",
    ]),
    ("CULTURE", (176, 92, 8), [
        "Prosecutors seek 25-year term for 'poison seller' Kenneth Law",
        "Catherine's emotional cancer documentary airs on the BBC",
        "Marching bands scramble after Thanksgiving parade shake-up",
        "Brazil hits back at Macron over 'doped' meat jibe",
        "Guinea-Bissau rulers delay return to civilian rule until 2028",
    ]),
    ("SPORT", (14, 116, 144), [
        "Man Utd extend captain Fernandes' deal until 2028",
        "England crush Australia in 3rd T20 at the Gabba; Overton 5-12",
        "Calvert-Lewin signs new Leeds deal until 2029",
        "Man City charges: rivals say owners should be forced to sell",
        "Sandpapergate probe widened to 2017-18 Ashes",
    ]),
]

FOOTER = ("Sources: Reuters  •  BBC  •  AP  •  Xinhua  •  The Guardian   —   "
          "All 35 stories verified as first reported on 27 November 2026")


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


F_DATE = font("DejaVuSerif-Bold.ttf", 47)
F_KICKER = font("DejaVuSans-Bold.ttf", 15)
F_SUB = font("DejaVuSans.ttf", 15)
F_STRIP_LABEL = font("DejaVuSans-Bold.ttf", 14)
F_CARD_TAG = font("DejaVuSans-Bold.ttf", 11)
F_CARD_TITLE = font("DejaVuSans-Bold.ttf", 16)
F_CARD_DECK = font("DejaVuSans.ttf", 12)
F_RANK = font("DejaVuSans-Bold.ttf", 26)
F_SEC = font("DejaVuSans-Bold.ttf", 16)
F_COUNT = font("DejaVuSans-Bold.ttf", 12)
F_ITEM = font("DejaVuSans.ttf", 15)
F_FOOT = font("DejaVuSans.ttf", 12)


def wrap(draw, text, fnt, width):
    """Greedy word wrap; returns a list of lines that fit `width`."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = word if not cur else cur + " " + word
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_masthead(draw):
    draw.rectangle([0, 0, W, 118], fill=NAVY)
    draw.rectangle([0, 118, W, 122], fill=GOLD)
    draw.text((24, 14), "THE WORLD IN ONE PAGE  •  WORLD NEWS DIGEST",
              font=F_KICKER, fill=GOLD)
    draw.text((24, 38), "Friday 27 November 2026", font=F_DATE, fill=WHITE)
    badge = "35 STORIES"
    bw = draw.textlength(badge, font=F_KICKER) + 28
    draw.rounded_rectangle([W - 24 - bw, 46, W - 24, 84], radius=6,
                           outline=GOLD, width=2)
    draw.text((W - 24 - bw + 14, 56), badge, font=F_KICKER, fill=GOLD)
    draw.text((24, 92), "35 verified stories  •  6 sections  •  every story first "
              "reported on this day", font=F_SUB, fill=(205, 210, 222))


def draw_top_five(draw):
    y0 = 138
    draw.text((24, y0), "THE DAY'S BIG FIVE", font=F_STRIP_LABEL, fill=INK)
    draw.line([24, y0 + 24, W - 24, y0 + 24], fill=RULE, width=1)
    top = y0 + 34
    card_w = 188
    gap = 10
    card_h = 148
    for i, (tag, title, deck) in enumerate(TOP_FIVE):
        x = 24 + i * (card_w + gap)
        draw.rounded_rectangle([x, top, x + card_w, top + card_h], radius=8,
                               fill=PANEL, outline=RULE, width=1)
        # rank disc
        cx, cy, r = x + 24, top + 26, 17
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=NAVY)
        draw.text((cx - 6 if i < 9 else cx - 11, cy - 13), str(i + 1),
                  font=F_RANK, fill=WHITE)
        draw.text((x + 48, top + 17), tag, font=F_CARD_TAG, fill=(155, 34, 38))
        lines = wrap(draw, title, F_CARD_TITLE, card_w - 24)
        ly = top + 52
        for line in lines[:3]:
            draw.text((x + 12, ly), line, font=F_CARD_TITLE, fill=INK)
            ly += 20
        dlines = wrap(draw, deck, F_CARD_DECK, card_w - 24)
        for line in dlines[:2]:
            draw.text((x + 12, ly + 4), line, font=F_CARD_DECK, fill=MUTED)
            ly += 15
    return top + card_h


def draw_sections(draw, y0):
    gap = 12
    panel_w = (W - 48 - 2 * gap) // 3
    panel_h = 324
    for idx, (name, accent, items) in enumerate(SECTIONS):
        col, row = idx % 3, idx // 3
        x = 24 + col * (panel_w + gap)
        y = y0 + row * (panel_h + gap)
        draw.rounded_rectangle([x, y, x + panel_w, y + panel_h], radius=8,
                               fill=PANEL, outline=RULE, width=1)
        # header bar
        draw.rounded_rectangle([x, y, x + panel_w, y + 36], radius=8, fill=accent)
        draw.rectangle([x, y + 24, x + panel_w, y + 36], fill=accent)
        draw.text((x + 12, y + 9), name, font=F_SEC, fill=WHITE)
        count = "5 STORIES"
        cw = draw.textlength(count, font=F_COUNT)
        draw.text((x + panel_w - 12 - cw, y + 11), count,
                  font=F_COUNT, fill=(255, 255, 255))
        # items
        iy = y + 50
        for item in items:
            draw.rectangle([x + 12, iy + 6, x + 19, iy + 13], fill=accent)
            lines = wrap(draw, item, F_ITEM, panel_w - 40)
            ly = iy
            for line in lines[:2]:
                draw.text((x + 26, ly), line, font=F_ITEM, fill=INK)
                ly += 20
            iy = ly + 12
    return y0 + 2 * panel_h + gap


def draw_footer(draw, y):
    draw.line([24, y, W - 24, y], fill=RULE, width=1)
    fw = draw.textlength(FOOTER, font=F_FOOT)
    draw.text(((W - fw) / 2, y + 8), FOOTER, font=F_FOOT, fill=MUTED)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)
    draw_masthead(draw)
    grid_top = draw_top_five(draw)
    grid_bottom = draw_sections(draw, grid_top + 16)
    draw_footer(draw, grid_bottom + 2)
    img.save(OUT, "PNG", optimize=True)
    print(f"wrote {OUT} ({os.path.getsize(OUT)} bytes)")


if __name__ == "__main__":
    main()
