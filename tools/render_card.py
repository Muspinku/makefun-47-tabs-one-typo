#!/usr/bin/env python3
"""Render the entry as three shareable card images (screenshots/).

Reads the exact ENTRY string from main.ts, so a card can never drift
from what the program writes to /output/entry.txt. Standard library +
Pillow only. Run from the build dir: python3 tools/render_card.py
"""
import os
import re
import textwrap

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

with open(os.path.join(HERE, "main.ts"), encoding="utf-8") as f:
    m = re.search(r'const ENTRY = "(.*?)";', f.read())
ENTRY = m.group(1)

WIDTH, HEIGHT = 1200, 630
PALETTES = [
    ("shot-1-card-dark.png", (18, 20, 28), (30, 33, 48), (255, 201, 60), (240, 240, 235), (160, 163, 178)),
    ("shot-2-card-cream.png", (244, 238, 226), (255, 252, 245), (176, 92, 32), (38, 34, 28), (120, 112, 98)),
    ("shot-3-card-red.png", (64, 12, 16), (96, 20, 24), (255, 214, 90), (250, 240, 230), (214, 164, 150)),
]


def font(size, bold=False):
    for path in (
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold
        else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    ):
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def main():
    serif = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
    body_font = ImageFont.truetype(serif, 42) if os.path.exists(serif) else font(42)
    for name, bg, card, accent, text, muted in PALETTES:
        img = Image.new("RGB", (WIDTH, HEIGHT), bg)
        draw = ImageDraw.Draw(img)
        draw.rounded_rectangle([36, 36, WIDTH - 36, HEIGHT - 36], radius=28, fill=card)
        draw.rounded_rectangle([36, 36, WIDTH - 36, HEIGHT - 36], radius=28, outline=accent, width=3)
        draw.text((84, 78), "47 TABS, ONE TYPO  ·  make.fun", font=font(30, bold=True), fill=accent)
        lines = textwrap.wrap(ENTRY, width=40)
        y = 168
        for line in lines:
            draw.text((84, y), line, font=body_font, fill=text)
            y += 60
        draw.text((84, HEIGHT - 118),
                  f"{len(ENTRY)} characters  ·  one line  ·  @muspinku",
                  font=font(28), fill=muted)
        out = os.path.join(HERE, "screenshots", name)
        img.save(out)
        print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
