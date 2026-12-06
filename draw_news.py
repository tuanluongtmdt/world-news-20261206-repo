#!/usr/bin/env python3
"""Draw the 6 December 2026 world-news poster (1024x1024 PNG).

Fresh artwork drawn with Pillow in this session. Stories are the day's
news as reported on Sunday 6 December 2026, each with its source.
"""
import textwrap

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = "entry.png"

BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SERIF_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"

BG = (13, 27, 42)          # deep navy
HEADER_BG = (10, 20, 33)
PANEL = (245, 244, 238)    # warm paper
PANEL_ALT = (235, 233, 224)
INK = (18, 24, 33)
MUTED = (74, 82, 95)
ACCENT = (198, 40, 40)     # red masthead accent
GOLD = (212, 160, 32)

# (tag, tag colour, headline, summary, source)
STORIES = [
    ("USA  |  POLITICS", (27, 94, 164),
     "Democrats clinch 258 House seats",
     "Their largest US House majority since 1992, sealed on Sunday",
     "Source: Associated Press"),
    ("PAKISTAN  |  SECURITY", (146, 32, 32),
     "Eight killed in attack on mine camp",
     "Militants storm Barrick's Reko Diq copper-gold site in Balochistan",
     "Source: Reuters"),
    ("ISRAEL  |  POLITICS", (31, 105, 74),
     "Netanyahu-Eisenkot unity talks fail",
     "Opposition coalition deadline arrives with no government deal",
     "Source: We Being News / Argus"),
    ("CHINA  |  DISASTER", (122, 74, 16),
     "Tunnel fire kills 26 on expressway",
     "Truck blaze in the Jikeng tunnel in Fujian traps drivers overnight",
     "Source: Xinhua / state media"),
    ("UKRAINE  |  WAR", (88, 48, 130),
     "MI6: 600,000+ Russian troops killed",
     "Spy chief tells Doha Forum 1.6m Russian casualties in the war so far",
     "Source: Associated Press"),
]


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word-wrap to pixel width; returns list of lines."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    # ---- Masthead -------------------------------------------------------
    d.rectangle([0, 0, W, 150], fill=HEADER_BG)
    d.rectangle([0, 150, W, 156], fill=ACCENT)
    d.text((48, 26), "THE WORLD IN ONE IMAGE",
           font=font(SERIF_BOLD, 52), fill=(250, 248, 240))
    d.text((48, 96), "SUNDAY  6  DECEMBER  2026",
           font=font(BOLD, 34), fill=GOLD)
    # small globe emblem, top right
    cx, cy, r = 940, 78, 46
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=GOLD, width=4)
    d.ellipse([cx - r, cy - 12, cx + r, cy + 12], outline=GOLD, width=2)
    d.line([cx, cy - r, cx, cy + r], fill=GOLD, width=2)
    d.line([cx - r, cy, cx + r, cy], fill=GOLD, width=2)

    # ---- Story panels ---------------------------------------------------
    top, gap, ph = 176, 14, 148
    for i, (tag, colour, head, summ, src) in enumerate(STORIES):
        y = top + i * (ph + gap)
        fill = PANEL if i % 2 == 0 else PANEL_ALT
        d.rectangle([28, y, W - 28, y + ph], fill=fill)
        d.rectangle([28, y, 40, y + ph], fill=colour)  # colour bar
        # tag chip
        chip = font(BOLD, 20)
        tw = d.textlength(tag, font=chip)
        d.rectangle([58, y + 14, 58 + tw + 20, y + 42], fill=colour)
        d.text((68, y + 16), tag, font=chip, fill=(255, 255, 255))
        # headline (wrapped, max 2 lines)
        hf = font(BOLD, 33)
        lines = wrap(d, head, hf, W - 28 - 58 - 24)
        hy = y + 50
        for ln in lines[:2]:
            d.text((58, hy), ln, font=hf, fill=INK)
            hy += 38
        # summary
        sf = font(REG, 24)
        sy = y + 50 + 38 * len(lines[:2]) + 2
        for ln in wrap(d, summ, sf, W - 28 - 58 - 24)[:1]:
            d.text((58, sy), ln, font=sf, fill=MUTED)
        # source, bottom right of panel
        rf = font(REG, 19)
        sw = d.textlength(src, font=rf)
        d.text((W - 28 - 16 - sw, y + ph - 30), src, font=rf, fill=(110, 116, 128))

    # ---- Footer ---------------------------------------------------------
    fy = top + 5 * (ph + gap) - 2
    d.text((48, fy), "Five stories from around the world  |  Compiled from the day's reporting",
           font=font(REG, 20), fill=(176, 186, 198))

    img.save(OUT, "PNG", optimize=True)
    print("wrote", OUT, img.size)


if __name__ == "__main__":
    draw()
