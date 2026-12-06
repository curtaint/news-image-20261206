#!/usr/bin/env python3
"""Draw the front page for 6 December 2026 as a 1024x1024 PNG.

Everything is drawn with PIL shapes and real rendered text; no generated
imagery, no network, no randomness, no clock. Running this script twice
produces byte-identical output.
"""

import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

W, H = 1024, 1024
PAPER = (248, 244, 236)
INK = (17, 17, 17)
RED = (176, 30, 30)
NAVY = (31, 58, 95)
GREY = (90, 90, 88)
LIGHT_GREY = (120, 118, 112)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
SERIF_B = os.path.join(FONT_DIR, "DejaVuSerif-Bold.ttf")
SANS_B = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")
SANS = os.path.join(FONT_DIR, "DejaVuSans.ttf")


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap to a pixel width; returns a list of lines."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = word if not cur else cur + " " + word
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_centered(draw, cx, y, text, fnt, fill=INK):
    w = draw.textlength(text, font=fnt)
    draw.text((cx - w / 2, y), text, font=fnt, fill=fill)


def draw_illustration(draw, x0, y0, x1, y1):
    """Hand-drawn scene: a jet down over the strait, parachute, drone boat."""
    # Sky: pale vertical gradient.
    top = (201, 214, 228)
    bot = (233, 226, 210)
    horizon = y0 + int((y1 - y0) * 0.52)
    for yy in range(y0, horizon):
        t = (yy - y0) / max(1, horizon - y0)
        c = tuple(int(top[i] + (bot[i] - top[i]) * t) for i in range(3))
        draw.line([(x0, yy), (x1, yy)], fill=c)
    # Sun.
    draw.ellipse([x1 - 130, y0 + 14, x1 - 78, y0 + 66], fill=(242, 217, 140),
                 outline=(214, 180, 96), width=2)
    # Distant headlands framing the strait.
    draw.polygon([(x0, horizon), (x0 + 150, horizon - 46), (x0 + 300, horizon),
                  (x0, horizon)], fill=(96, 104, 116))
    draw.polygon([(x1, horizon), (x1 - 170, horizon - 58), (x1 - 330, horizon),
                  (x1, horizon)], fill=(84, 94, 108))
    # Sea.
    draw.rectangle([x0, horizon, x1, y1], fill=NAVY)
    for i, wy in enumerate(range(horizon + 14, y1 - 6, 16)):
        xoff = 40 + (i % 3) * 90
        draw.line([(x0 + xoff, wy), (x0 + xoff + 120, wy)], fill=(62, 92, 126),
                  width=2)
    # Smoke trail.
    trail = [(x0 + 250, y0 + 64), (x0 + 210, y0 + 56), (x0 + 170, y0 + 66),
             (x0 + 130, y0 + 60), (x0 + 96, y0 + 68)]
    draw.line(trail, fill=(168, 168, 164), width=6, joint="curve")
    # Jet silhouette in side profile, nose down-right as it falls.
    # Fuselage.
    draw.polygon([(x0 + 252, y0 + 58), (x0 + 420, y0 + 74), (x0 + 432, y0 + 80),
                  (x0 + 420, y0 + 86), (x0 + 252, y0 + 72)], fill=(24, 24, 28))
    # Tail fin.
    draw.polygon([(x0 + 258, y0 + 60), (x0 + 276, y0 + 30), (x0 + 292, y0 + 58)],
                 fill=(24, 24, 28))
    # Swept main wing.
    draw.polygon([(x0 + 320, y0 + 66), (x0 + 372, y0 + 104), (x0 + 390, y0 + 100),
                  (x0 + 348, y0 + 68)], fill=(24, 24, 28))
    # Cockpit bump.
    draw.ellipse([x0 + 372, y0 + 66, x0 + 396, y0 + 76], fill=(24, 24, 28))
    # Parachute canopy with red and white panels.
    px, py = x0 + 560, y0 + 26
    draw.chord([px - 52, py - 34, px + 52, py + 34], 180, 360, fill=(248, 248, 246))
    draw.pieslice([px - 52, py - 34, px + 52, py + 34], 180, 240, fill=RED)
    draw.pieslice([px - 52, py - 34, px + 52, py + 34], 300, 360, fill=RED)
    draw.arc([px - 52, py - 34, px + 52, py + 34], 180, 360, fill=INK, width=2)
    for dx in (-40, -14, 14, 40):
        draw.line([(px + dx, py + 6), (px + dx // 3, py + 62)], fill=INK, width=2)
    # Pilot under the canopy.
    draw.ellipse([px - 5, py + 62, px + 5, py + 72], fill=INK)
    draw.line([(px, py + 72), (px, py + 86)], fill=INK, width=4)
    # Drone boat on the water.
    bx, by = x0 + 700, horizon + 30
    draw.polygon([(bx, by), (bx + 96, by), (bx + 82, by + 18), (bx + 12, by + 18)],
                 fill=(200, 200, 196))
    draw.rectangle([bx + 18, by - 2, bx + 78, by + 2], fill=(232, 110, 40))
    draw.line([(bx + 48, by), (bx + 48, by - 26)], fill=INK, width=3)
    draw.ellipse([bx + 44, by - 32, bx + 52, by - 24], fill=RED)
    draw.line([(bx - 26, by + 24), (bx - 4, by + 24)], fill=(190, 205, 220),
              width=2)
    draw.line([(bx + 100, by + 26), (bx + 128, by + 26)], fill=(190, 205, 220),
              width=2)


def draw_story(draw, x, y, w, kicker, title, body, icon):
    """One cell of the 2x2 grid: kicker, title (max 2 lines), body (2 lines)."""
    f_kick = font(SANS_B, 16)
    f_title = font(SERIF_B, 21)
    f_body = font(SANS, 18)
    draw.rectangle([x, y + 2, x + 5, y + 118], fill=RED)
    draw.text((x + 16, y), kicker, font=f_kick, fill=RED)
    # Small pictogram in a navy square, top right of the cell.
    ix, iy = x + w - 46, y
    draw.rectangle([ix, iy, ix + 46, iy + 46], fill=NAVY)
    icon(draw, ix, iy)
    title_lines = wrap(draw, title, f_title, w - 62)
    ty = y + 22
    for line in title_lines[:1]:
        draw.text((x + 16, ty), line, font=f_title, fill=INK)
        ty += 28
    by = ty + 4
    for line in wrap(draw, body, f_body, w - 16)[:3]:
        draw.text((x + 16, by), line, font=f_body, fill=INK)
        by += 22


def icon_gavel(d, x, y):
    d.line([(x + 12, y + 34), (x + 34, y + 12)], fill=(248, 244, 236), width=5)
    d.rectangle([x + 10, y + 30, x + 22, y + 38], fill=(232, 110, 40))
    d.rectangle([x + 26, y + 12, x + 38, y + 20], fill=(232, 110, 40))


def icon_flame(d, x, y):
    d.polygon([(x + 23, y + 6), (x + 34, y + 22), (x + 30, y + 34),
               (x + 23, y + 40), (x + 14, y + 32), (x + 12, y + 20)],
              fill=(232, 110, 40))
    d.ellipse([x + 18, y + 26, x + 28, y + 38], fill=(248, 244, 236))


def icon_mountain(d, x, y):
    d.polygon([(x + 6, y + 38), (x + 20, y + 12), (x + 30, y + 28),
               (x + 36, y + 18), (x + 42, y + 38)], fill=(248, 244, 236))
    d.polygon([(x + 17, y + 17), (x + 23, y + 12), (x + 26, y + 18)],
              fill=(232, 110, 40))


def icon_missile(d, x, y):
    d.polygon([(x + 23, y + 6), (x + 30, y + 20), (x + 30, y + 32),
               (x + 16, y + 32), (x + 16, y + 20)], fill=(248, 244, 236))
    d.polygon([(x + 16, y + 32), (x + 23, y + 40), (x + 30, y + 32)],
              fill=(232, 110, 40))


def main():
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)
    cx = W // 2

    # --- Masthead ---
    draw_centered(draw, cx, 14, "THE WORLD TODAY", font(SERIF_B, 66))
    # Date line with flanking rules.
    f_date = font(SANS_B, 23)
    date = "SUNDAY  ·  6 DECEMBER 2026"
    dw = draw.textlength(date, font=f_date)
    draw.line([(52, 116), (cx - dw / 2 - 18, 116)], fill=INK, width=2)
    draw.line([(cx + dw / 2 + 18, 116), (W - 52, 116)], fill=INK, width=2)
    draw.text((cx - dw / 2, 103), date, font=f_date, fill=INK)
    # Double rule.
    draw.line([(48, 138), (W - 48, 138)], fill=INK, width=3)
    draw.line([(48, 143), (W - 48, 143)], fill=INK, width=1)

    # --- Headline ---
    draw_centered(draw, cx, 158, "U.S.–IRAN WAR  —  STRAIT OF HORMUZ",
                  font(SANS_B, 20), fill=RED)
    f_head = font(SERIF_B, 76)
    draw_centered(draw, cx, 186, "F-16 DOWN OVER", f_head)
    draw_centered(draw, cx, 262, "HORMUZ", f_head)
    f_deck = font(SANS, 23)
    draw_centered(draw, cx, 352,
                  "Pilot rescued by an uncrewed drone boat after the jet",
                  f_deck)
    draw_centered(draw, cx, 380,
                  "went down near the vital oil waterway. Cause still unclear.",
                  f_deck)

    # --- Illustration (420-570) and caption ---
    draw_illustration(draw, 48, 420, 976, 570)
    draw_centered(draw, cx, 576,
                  "An F-16 went down over the Strait of Hormuz; a drone boat picked up the pilot. — Illustration",
                  font(SANS, 15), fill=GREY)

    # --- Rule above the grid ---
    draw.line([(48, 602), (W - 48, 602)], fill=INK, width=2)

    # --- 2x2 story grid: rows at 616 and 760 ---
    col_w = 452
    draw_story(
        draw, 48, 616, col_w, "UNITED STATES",
        "FORT HOOD KILLER EXECUTED",
        "Nidal Hasan, who killed 13 at Fort Hood in 2009, was executed by "
        "firing squad after the Supreme Court rejected his final appeal.",
        icon_gavel)
    draw_story(
        draw, 524, 616, col_w, "CHINA",
        "TUNNEL FIRE KILLS 26",
        "A truck fire in a Fujian tunnel trapped a bus behind it; 26 people "
        "died — the world's deadliest road tunnel fire in years.",
        icon_flame)
    draw.line([(48, 744), (W - 48, 744)], fill=LIGHT_GREY, width=1)
    draw_story(
        draw, 48, 758, col_w, "PAKISTAN",
        "MINE SIEGE: 8 DEAD",
        "Gunmen stormed Barrick's Reko Diq mine, killing eight, including "
        "an Australian and two South Africans, and taking 30 hostages.",
        icon_mountain)
    draw_story(
        draw, 524, 758, col_w, "MIDDLE EAST",
        "MISSILE AT RIYADH DOWNED",
        "Saudi defences shot down a Houthi missile and drone headed for "
        "Riyadh; the Houthis threatened the tower and Aramco HQ.",
        icon_missile)

    # --- ALSO TODAY black bar (888-974) ---
    bar_y = 888
    draw.rectangle([48, bar_y, 976, bar_y + 86], fill=INK)
    draw.text((64, bar_y + 8), "ALSO TODAY", font=font(SANS_B, 21),
              fill=(232, 110, 40))
    f_also = font(SANS, 18)
    also_left = [
        "MI6: 600,000+ Russian troops killed in Ukraine",
        "Trump defends foreign policy at Reagan Library",
    ]
    also_right = [
        "Brazil's Lula, 81, has cancerous lesion removed",
        "Gaza flooding raises health risks in tent camps",
    ]
    ay = bar_y + 38
    for i, item in enumerate(also_left):
        draw.text((64, ay + i * 22), "▪  " + item, font=f_also,
                  fill=(248, 244, 236))
    for i, item in enumerate(also_right):
        draw.text((524, ay + i * 22), "▪  " + item, font=f_also,
                  fill=(248, 244, 236))

    # --- Footer ---
    draw_centered(draw, cx, 992,
                  "SUNDAY · 6 DECEMBER 2026   —   THE WORLD TODAY   —   Sources: AP · Reuters · CNN · Al Jazeera · AFP",
                  font(SANS, 14), fill=GREY)

    img.save(OUT, format="PNG")
    print("wrote", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
