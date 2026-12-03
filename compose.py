#!/usr/bin/env python3
"""Compose the 3 December 2026 world-news front page (1024x1024, JPEG in entry.png)."""
import os
from PIL import Image, ImageDraw, ImageFont, ImageOps

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(HERE, "assets")
W = H = 1024
PAPER = (247, 243, 234)
INK = (18, 18, 18)
RED = (158, 24, 24)
NAVY = (24, 48, 84)
GREY = (90, 88, 82)
RULE = (120, 115, 100)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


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


def fit_image(path, w, h):
    im = Image.open(path).convert("RGB")
    return ImageOps.fit(im, (w, h), Image.LANCZOS)


def draw_courthouse(d, x, y, w, h):
    """Simple flat courthouse illustration for the Supreme Court panel."""
    d.rectangle([x, y, x + w, y + h], fill=NAVY)
    # pediment
    d.polygon([(x + 30, y + 58), (x + w - 30, y + 58), (x + w // 2, y + 18)], fill=(232, 222, 200))
    # columns
    for i in range(5):
        cx = x + 55 + i * ((w - 110) // 4)
        d.rectangle([cx, y + 62, cx + 16, y + h - 22], fill=(232, 222, 200))
    d.rectangle([x + 30, y + h - 22, x + w - 30, y + h - 12], fill=(232, 222, 200))


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    m = 28  # margin
    x0, x1 = m, W - m

    # ---- Masthead ----
    d.text((W // 2, 34), "THE WORLD IN ONE DAY", font=font(SERIF_B, 56),
           fill=INK, anchor="ma")
    d.line([(x0, 96), (x1, 96)], fill=INK, width=3)
    d.line([(x0, 101), (x1, 101)], fill=INK, width=1)
    d.text((W // 2, 116), "THURSDAY 3 DECEMBER 2026", font=font(SANS_B, 30),
           fill=RED, anchor="ma")
    d.text((W // 2, 152), "The day's world news, in one page", font=font(SERIF, 20),
           fill=GREY, anchor="ma")
    d.line([(x0, 184), (x1, 184)], fill=RULE, width=2)

    # ---- Lead story: Ukraine ----
    ly = 196
    img.paste(fit_image(os.path.join(ASSETS, "media-generation-kyiv-strikes-0-2475c87f-a3f6-492b-a332-e4ec316c5da9.jpg"), 470, 220), (x0, ly))
    tx = x0 + 470 + 22
    tw = x1 - tx
    d.text((tx, ly + 2), "WAR IN UKRAINE", font=font(SANS_B, 20), fill=RED)
    hl = wrap(d, "Russian strikes kill at least 24 in Ukraine", font(SERIF_B, 38), tw)
    y = ly + 32
    for line in hl:
        d.text((tx, y), line, font=font(SERIF_B, 38), fill=INK)
        y += 46
    deck = wrap(d, "German embassy in Kyiv damaged as NATO allies split over shooting down Russian missiles.",
                font(SANS, 19), tw)
    for line in deck:
        d.text((tx, y), line, font=font(SANS, 19), fill=INK)
        y += 25
    y += 4
    body = wrap(d, "At least 24 people were killed across Ukraine in overnight drone and missile strikes, officials said.",
                font(SERIF, 17), tw)
    for line in body:
        d.text((tx, y), line, font=font(SERIF, 17), fill=GREY)
        y += 22
    d.line([(x0, ly + 236), (x1, ly + 236)], fill=RULE, width=2)

    # ---- Grid: 2 x 2 ----
    gy = ly + 250
    cw = (x1 - x0 - 20) // 2
    ch_img = 100
    row_h = 235
    cells = [
        ("beijing-summit", "ASIA", "Kim meets Xi in Beijing",
         "North Korea's leader ends his first state visit to China; closer ties pledged."),
        ("space-weapon", "DEFENCE", "Pentagon: China tested a space weapon",
         "US says Beijing is building weapons that threaten American security."),
        ("yen-slide", "MARKETS", "Yen breaks 160 to the dollar",
         "Japan and US finance chiefs hold urgent talks as the currency slides."),
        (None, "UNITED STATES", "Supreme Court split on assault-rifle bans",
         "Justices hear arguments on whether states may ban AR-15-style weapons."),
    ]
    files = {
        "beijing-summit": "media-generation-beijing-summit-0-a1131cda-dbc3-4f14-8dd9-a3ddfd6efe6d.jpg",
        "space-weapon": "media-generation-space-weapon-0-3f56738b-2497-44e5-a0e2-3a7ec5dbfc3b.jpg",
        "yen-slide": "media-generation-yen-slide-0-7c1a3950-d8d5-4728-97b7-1d271d0738c0.jpg",
    }
    for i, (key, kicker, head, deck) in enumerate(cells):
        cx = x0 + (i % 2) * (cw + 20)
        cy = gy + (i // 2) * row_h
        if key is None:
            draw_courthouse(d, cx, cy, cw, ch_img)
        else:
            img.paste(fit_image(os.path.join(ASSETS, files[key]), cw, ch_img), (cx, cy))
        yy = cy + ch_img + 6
        d.text((cx, yy), kicker, font=font(SANS_B, 15), fill=RED)
        yy += 19
        for line in wrap(d, head, font(SERIF_B, 21), cw):
            d.text((cx, yy), line, font=font(SERIF_B, 21), fill=INK)
            yy += 26
        for line in wrap(d, deck, font(SANS, 15), cw):
            d.text((cx, yy), line, font=font(SANS, 15), fill=GREY)
            yy += 20
    d.line([(x0, gy + row_h - 6), (x1, gy + row_h - 6)], fill=RULE, width=1)
    d.line([(x0, gy + 2 * row_h - 6), (x1, gy + 2 * row_h - 6)], fill=RULE, width=2)

    # ---- Briefs strip ----
    by = gy + 2 * row_h + 8
    bw = cw
    briefs = [
        ("TECH", "Nvidia chief faces Senate on China chips",
         "Jensen Huang testifies on claims export-controlled chips reached China."),
        ("SEOUL", "Court upholds ex-first lady's five-year term",
         "South Korea's top court confirms Kim Keon-hee's bribery sentence."),
    ]
    for i, (kicker, head, deck) in enumerate(briefs):
        bx = x0 + i * (bw + 20)
        d.text((bx, by), kicker + "  |  ", font=font(SANS_B, 15), fill=RED)
        d.text((bx + d.textlength(kicker + "  |  ", font=font(SANS_B, 15)), by),
               head, font=font(SANS_B, 15), fill=INK)
        yy = by + 22
        for line in wrap(d, deck, font(SANS, 15), bw):
            d.text((bx, yy), line, font=font(SANS, 15), fill=GREY)
            yy += 20

    # ---- Footer ----
    fy = by + 68
    d.line([(x0, fy), (x1, fy)], fill=RULE, width=1)
    d.text((W // 2, fy + 8), "Sources: BBC, Reuters, AFP, AP, SCMP, CNA  |  All events reported on 3 December 2026",
           font=font(SANS, 14), fill=GREY, anchor="ma")

    out = os.path.join(HERE, "entry.png")
    img.save(out, "JPEG", quality=88, optimize=True)
    print("saved", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
