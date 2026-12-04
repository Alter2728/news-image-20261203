#!/usr/bin/env python3
"""Render the 3 December 2026 world-news front page to entry.png.

Deterministic PIL drawing: same bytes on every run. Stories verified
2026-12-04 from Reuters/BBC/AP reporting of 3 December 2026.
"""

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (250, 247, 240)
INK = (24, 24, 28)
MUTED = (96, 92, 84)
RULE = (24, 24, 28)
ACCENTS = [(178, 34, 34), (196, 110, 20), (38, 92, 150),
           (30, 120, 76), (122, 62, 150), (190, 60, 30)]

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


STORIES = [
    ("KYIV, UKRAINE", "Strike on Kyiv Mall Kills at Least 4",
     "Russian strike hits the Obolon shopping centre roof on a third day of attacks; Berlin summons Russia's envoy over embassy damage."),
    ("STRAIT OF HORMUZ", "Tanker Burns After Mine Hit",
     "IRGC says an oil tanker exploded and caught fire after striking a sea mine while leaving the strait."),
    ("NEPAL", "Nearly 4,000 Flood Missing Declared Dead",
     "Officials confirm the August flood missing are dead, lifting the disaster toll to 5,366."),
    ("ISRAEL", "Six MPs Break Ranks for Eisenkot",
     "Bennett's faction partners defect to negotiate directly with the PM-elect in his bid to unseat Netanyahu."),
    ("INDIA", "Upper House Passes Electoral Map Bills",
     "Rajya Sabha votes 177-65 to expand the legislature and redraw constituency boundaries."),
    ("CLIMATE", "Strongest El Nino on Record",
     "WMO confirms the strongest El Nino since the 1950s; November heat ran about 2C above pre-industrial levels."),
]


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    m = 44  # margin

    # Masthead
    d.text((W // 2, 30), "THE WORLD TODAY", font=font(SERIF_B, 62),
           fill=INK, anchor="ma")
    d.line([(m, 112), (W - m, 112)], fill=RULE, width=4)
    d.text((W // 2, 124), "Thursday, 3 December 2026  -  World News in One Page",
           font=font(SANS_B, 27), fill=INK, anchor="ma")
    d.line([(m, 166), (W - m, 166)], fill=RULE, width=2)

    # Lead story band
    d.text((m, 186), "KYIV UNDER FIRE AGAIN", font=font(SERIF_B, 44), fill=INK)
    lead = ("A Russian strike on a Kyiv shopping centre killed at least four people "
            "on Thursday morning, as attacks on the capital ran into a third straight day.")
    y = 242
    for ln in wrap(d, lead, font(SERIF, 26), W - 2 * m):
        d.text((m, y), ln, font=font(SERIF, 26), fill=(52, 50, 46))
        y += 34
    d.line([(m, y + 8), (W - m, y + 8)], fill=RULE, width=2)

    # Six-story grid, 2 columns x 3 rows
    top = y + 30
    col_w = (W - 2 * m - 28) // 2
    row_h = (H - top - 70) // 3
    for i, (kicker, head, body) in enumerate(STORIES):
        cx = m + (i % 2) * (col_w + 28)
        cy = top + (i // 2) * row_h
        acc = ACCENTS[i]
        d.rectangle([cx, cy, cx + 10, cy + 26], fill=acc)
        d.text((cx + 20, cy - 2), kicker, font=font(SANS_B, 21), fill=acc)
        hy = cy + 34
        for ln in wrap(d, head, font(SERIF_B, 27), col_w):
            d.text((cx, hy), ln, font=font(SERIF_B, 27), fill=INK)
            hy += 33
        for ln in wrap(d, body, font(SANS, 19), col_w):
            d.text((cx, hy + 4), ln, font=font(SANS, 19), fill=(52, 50, 46))
            hy += 25

    # Footer
    d.line([(m, H - 56), (W - m, H - 56)], fill=RULE, width=2)
    d.text((W // 2, H - 46), "3 December 2026  -  Kyiv - Hormuz - Nepal - Israel - India - Climate",
           font=font(SANS_B, 19), fill=MUTED, anchor="ma")

    img.save("entry.png", format="PNG", optimize=True)
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()
