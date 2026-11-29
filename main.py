#!/usr/bin/env python3
"""news-image-20261128: draw one 1024x1024 PNG summing up world news of
Saturday 28 November 2026. Deterministic: no network, no clock, no random.
Writes /output/entry.png (falls back to ./entry.png when /output is absent).
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (244, 239, 226)
INK = (24, 26, 32)
RED = (178, 34, 44)
BLUE = (28, 74, 140)
TEAL = (18, 110, 108)
GOLD = (196, 138, 24)
GREEN = (38, 122, 62)
PURPLE = (96, 58, 140)
BROWN = (146, 84, 32)
GREY = (96, 98, 104)
LIGHT = (255, 252, 244)

FONT_DIRS = [
    "/usr/share/fonts/truetype/dejavu/",
    "/usr/share/fonts/truetype/liberation/",
]


def font(name, size):
    for d in FONT_DIRS:
        p = os.path.join(d, name)
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def panel(draw, box, color, tag, headline, body):
    x0, y0, x1, y1 = box
    draw.rounded_rectangle(box, radius=14, fill=LIGHT, outline=color, width=4)
    draw.rounded_rectangle([x0, y0, x1, y0 + 34], radius=14, fill=color)
    draw.rectangle([x0, y0 + 20, x1, y0 + 34], fill=color)
    f_tag = font("DejaVuSans-Bold.ttf", 20)
    draw.text((x0 + 12, y0 + 6), tag, font=f_tag, fill=(255, 255, 255))
    f_h = font("DejaVuSans-Bold.ttf", 25)
    y = y0 + 44
    for line in wrap(draw, headline, f_h, x1 - x0 - 24):
        draw.text((x0 + 12, y), line, font=f_h, fill=INK)
        y += 30
    f_b = font("DejaVuSans.ttf", 19)
    for line in wrap(draw, body, f_b, x1 - x0 - 24):
        draw.text((x0 + 12, y), line, font=f_b, fill=(60, 62, 70))
        y += 24


def pin(draw, x, y, color):
    draw.ellipse([x - 9, y - 9, x + 9, y + 9], fill=color, outline=(255, 255, 255), width=3)
    draw.polygon([(x - 6, y + 6), (x + 6, y + 6), (x, y + 20)], fill=color)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # Masthead
    d.rectangle([0, 0, W, 118], fill=INK)
    d.text((512, 10), "THE WORLD IN ONE DAY", font=font("DejaVuSerif-Bold.ttf", 46),
           fill=(255, 255, 255), anchor="ma")
    d.text((512, 66), "SATURDAY  ·  28 NOVEMBER 2026  ·  WORLD NEWS",
           font=font("DejaVuSans-Bold.ttf", 24), fill=(255, 209, 102), anchor="ma")
    d.rectangle([0, 118, W, 126], fill=RED)

    # Stylised world map band (continents as simple land blobs)
    d.rectangle([24, 140, 1000, 372], fill=(206, 224, 238))
    land = (150, 184, 140)
    d.polygon([(60, 190), (250, 165), (330, 210), (290, 290), (170, 300), (80, 260)], fill=land)      # N America
    d.polygon([(250, 300), (320, 300), (330, 355), (280, 368), (255, 340)], fill=land)                    # S America
    d.polygon([(440, 175), (560, 165), (590, 215), (520, 235), (450, 220)], fill=land)                    # Europe
    d.polygon([(470, 240), (580, 240), (600, 330), (530, 360), (480, 310)], fill=land)                    # Africa
    d.polygon([(600, 170), (830, 160), (900, 220), (850, 290), (700, 280), (620, 230)], fill=land)         # Asia
    d.polygon([(820, 300), (930, 295), (950, 345), (860, 360), (825, 335)], fill=land)                    # Australia
    pin(d, 540, 195, RED)     # Ukraine
    pin(d, 855, 250, BLUE)    # Taiwan
    pin(d, 585, 262, PURPLE)  # Gaza / Middle East
    pin(d, 560, 315, BROWN)   # Kenya
    pin(d, 285, 330, TEAL)    # Peru
    pin(d, 880, 330, GREEN)   # Australia
    f_lab = font("DejaVuSans-Bold.ttf", 15)
    for (lx, ly, name, col) in [
        (540, 168, "KYIV", RED), (855, 222, "TAIPEI", BLUE),
        (620, 252, "GAZA", PURPLE), (600, 312, "NAIROBI", BROWN),
        (285, 305, "LIMA", TEAL), (880, 300, "MELBOURNE", GREEN),
    ]:
        d.text((lx, ly), name, font=f_lab, fill=col, anchor="ma")
    d.text((512, 346), "One Saturday, every continent — war, votes, floods and markets",
           font=font("DejaVuSans-Bold.ttf", 20), fill=INK, anchor="ma")

    # Six story panels
    panel(d, [24, 386, 332, 596], RED, "UKRAINE · WAR",
          "Drone war rages on",
          "Kyiv questions Trump–Putin “friendship” as winter strikes continue.")
    panel(d, [356, 386, 668, 596], BLUE, "TAIWAN · VOTES",
          "Island votes under pressure",
          "Local elections held as Chinese jets circle; nuclear future on the ballot.")
    panel(d, [692, 386, 1000, 596], PURPLE, "GAZA · AID",
          "Strike kills aid staff",
          "Two Médecins Sans Frontières workers killed outside a Gaza City clinic.")
    panel(d, [24, 610, 332, 820], BROWN, "KENYA · COURT",
          "Cult leader guilty again",
          "Paul Mackenzie convicted over 123 more followers starved to death.")
    panel(d, [356, 610, 668, 820], TEAL, "PERU · DISASTER",
          "Crash and floods",
          "Army helicopter crash kills 8 rescuers; El Niño rains flood cities.")
    panel(d, [692, 610, 1000, 820], GREEN, "MARKETS · MONEY",
          "Stocks rebound, gold jumps",
          "Nasdaq +2.3%, gold +3.8%, oil slips as investors calm down.")

    # Bottom ticker
    d.rectangle([0, 836, W, 1024], fill=INK)
    d.text((512, 848), "ALSO TODAY", font=font("DejaVuSans-Bold.ttf", 22),
           fill=(255, 209, 102), anchor="ma")
    ticker = [
        "Riyadh intercepts Houthi missile  ·  Afghan depot blast kills 7 students",
        "Victoria conservatives win landslide  ·  Italy reaches Davis Cup final",
        "Argentina bans printing money for government  ·  Germany passes record budget",
    ]
    y = 884
    for line in ticker:
        d.text((512, y), line, font=font("DejaVuSans.ttf", 22),
               fill=(255, 255, 255), anchor="ma")
        y += 34
    d.text((512, 990), "28.11.2026 — the day the world kept moving",
           font=font("DejaVuSans-Bold.ttf", 20), fill=(180, 184, 194), anchor="ma")

    out = "/output/entry.png"
    try:
        os.makedirs("/output", exist_ok=True)
    except OSError:
        out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, "PNG", optimize=True)
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
