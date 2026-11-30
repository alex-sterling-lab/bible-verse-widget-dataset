#!/usr/bin/env python3
"""Estimate whether text fits an iPhone widget family (MIT).

Greedy word wrap with real font metrics, plus the "shrink down to min_scale"
behaviour SwiftUI's minimumScaleFactor gives. An estimate, not a device render.

Usage:
  python check_fit.py --font Literata-Regular.ttf --text "Some verse"
  python check_fit.py --font Literata-Regular.ttf --json ../data/verses-web.json
"""
import argparse
import json
from PIL import ImageFont

LINE_HEIGHT = 1.30
SAFETY = 0.92   # headroom for font differences
SCALE = 4       # measure at 4x for stable hinting

# w, h: widget size in pt. pad: our padding. reserved: height kept for the reference line.
FAMILIES = {
    "small":  dict(w=155, h=155, pad=12, reserved=19, size=13, lines=7, min_scale=0.85),
    "medium": dict(w=329, h=155, pad=12, reserved=19, size=14, lines=7, min_scale=0.85),
    "lock":   dict(w=172, h=76,  pad=0,  reserved=0,  size=12, lines=5, min_scale=0.92),
}
_fonts = {}


def font_at(path, px):
    px = max(1, round(px))
    if (path, px) not in _fonts:
        _fonts[(path, px)] = ImageFont.truetype(path, px)
    return _fonts[(path, px)]


def lines_needed(text, font, max_width):
    count, cur = 1, ""
    for word in text.split():
        probe = f"{cur} {word}".strip()
        if font.getlength(probe) <= max_width or not cur:
            cur = probe
        else:
            count += 1
            cur = word
    return count


def fits(text, family, font_path):
    g = FAMILIES[family]
    width = (g["w"] - 2 * g["pad"]) * SAFETY
    height = g["h"] - 2 * g["pad"] - g["reserved"]
    steps = 12
    for i in range(steps + 1):
        size = g["size"] * (1 - (1 - g["min_scale"]) * i / steps)
        n = lines_needed(text, font_at(font_path, size * SCALE), width * SCALE)
        if n <= g["lines"] and n * size * LINE_HEIGHT <= height:
            return True
    return False


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--font", required=True, help="path to a Literata .ttf")
    ap.add_argument("--text")
    ap.add_argument("--json", help="dataset file with a 'text' field per item")
    a = ap.parse_args()
    if a.text:
        print({f: fits(a.text, f, a.font) for f in FAMILIES})
    if a.json:
        items = json.load(open(a.json, encoding="utf-8"))
        for f in FAMILIES:
            ok = sum(fits(v["text"], f, a.font) for v in items)
            print(f"{f}: {ok}/{len(items)} fit")


if __name__ == "__main__":
    main()
