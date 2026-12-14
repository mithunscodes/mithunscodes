#!/usr/bin/env python3
"""Turns data/avatar.jpg into data/portrait.json, the character grid that
build.py draws. Needs Pillow; run it again only when the picture changes."""
import colorsys
import json
import pathlib

from PIL import Image, ImageEnhance, ImageFilter

ROOT = pathlib.Path(__file__).resolve().parent.parent
COLS, ROWS = 72, 60
RAMP = " .:-=+*#%@"

img = Image.open(ROOT / "data" / "avatar.jpg").convert("RGB")
img = ImageEnhance.Contrast(img).enhance(1.35).filter(ImageFilter.SMOOTH)
small = img.resize((COLS, ROWS), Image.LANCZOS)
cells = []
for y in range(ROWS):
    row = []
    for x in range(COLS):
        r, g, b = (v / 255 for v in small.getpixel((x, y)))
        h, s, v = colorsys.rgb_to_hsv(r, g, b)
        lum = 0.2126 * r + 0.7152 * g + 0.0722 * b
        # the halo is a thin ellipse, so it is placed from the full picture, not sampled
        ex = (x + 0.5) / COLS * 436 - 218
        ey = (y + 0.5) / ROWS * 436 - 77
        ring = (ex / 80) ** 2 + (ey / 18) ** 2
        gold = 0.72 < ring < 1.3
        skin = (h < 0.07 or h > 0.95) and s > 0.25 and v > 0.45
        if skin:
            lvl = min(len(RAMP) - 1, int(lum * len(RAMP)))
        else:  # inverted: the dark hair becomes the bright, dense part
            lvl = min(len(RAMP) - 1, int((1 - lum) ** 2.2 * len(RAMP)))
        # fade the clouds out toward the edges so the head stands alone
        d = (((x + 0.5) / COLS - 0.48) ** 2 + ((y + 0.5) / ROWS - 0.5) ** 2) ** 0.5
        fade = max(0.0, min(1.0, 1.35 - d * 2.6))
        lvl = int(lvl * fade) if not gold else lvl
        row.append([lvl, "g" if gold else ("s" if skin else "")])
    cells.append(row)
(ROOT / "data" / "portrait.json").write_text(json.dumps({"ramp": RAMP, "cells": cells}))
for row in cells:
    print("".join("O" if t == "g" else RAMP[l] for l, t in row))
