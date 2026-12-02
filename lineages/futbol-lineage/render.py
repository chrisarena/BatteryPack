"""Render the Fútbol gameplay lineage as a PNG."""
import math
from functools import cache
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

OUTPUT = Path.home() / 'LLM/battery_pack/futbol-lineage/futbol-phylogeny.png'
FONTS = Path('/System/Library/Fonts/Supplemental')
SCALE = 2
WIDTH, HEIGHT = 1530, 818
PAPER, INK, MUTED = '#f4f5ee', '#142d26', '#43564f'
CLASSIC, EUD, BRANCH = '#225e49', '#285780', '#765035'
image = Image.new('RGB', (WIDTH * SCALE, HEIGHT * SCALE), PAPER)
draw = ImageDraw.Draw(image)


@cache
def font(size, name):
    return ImageFont.truetype(str(FONTS / name), size * SCALE)


def at(point):
    return tuple(round(value * SCALE) for value in point)


def label(x, y, value, size, color=INK, face='Arial.ttf'):
    draw.text(at((x, y)), value, font=font(size, face), fill=color, anchor='lt')


def card(x, y, title, rows, gameplay, color, fill, height=146):
    w = 320
    draw.rounded_rectangle((*at((x, y)), *at((x + w, y + height))),
                           radius=13 * SCALE, fill=fill, outline=color, width=2 * SCALE)
    label(x + 16, y + 15, title, 24, color, 'Arial Bold.ttf')
    for index, row in enumerate(rows):
        label(x + 16, y + 51 + index * 21, row, 15, INK, 'Arial Bold.ttf')
    for index, line in enumerate(gameplay):
        label(x + 16, y + 57 + len(rows) * 21 + index * 21, line, 16, MUTED)


def connector(points, color, dashed=False, arrow=True):
    for a, b in zip(points, points[1:]):
        length = math.dist(a, b)
        if dashed:
            for start in range(0, int(length), 13):
                end = min(start + 7, length)
                segment = [at(tuple(x + (y - x) * d / length for x, y in zip(a, b)))
                           for d in (start, end)]
                draw.line(segment, fill=color, width=3 * SCALE)
        else:
            draw.line([at(a), at(b)], fill=color, width=3 * SCALE)
    if arrow:
        a, b = points[-2:]
        angle = math.atan2(b[1] - a[1], b[0] - a[0])
        wings = [at((b[0] - 10 * math.cos(angle + turn),
                     b[1] - 10 * math.sin(angle + turn))) for turn in (-0.58, 0.58)]
        draw.polygon([at(b), *wings], fill=color)


label(53, 29, 'Fútbol version phylogeny', 51, face='Georgia Bold.ttf')
label(55, 94, 'StarCraft: Brood War  /  Ten archived scenarios compared', 22, MUTED)
draw.line([at((55, 131)), at((1475, 131))], fill='#bfcbc0', width=SCALE)

label(55, 149, 'CLASSIC MAINLINE', 16, CLASSIC, 'Arial Bold.ttf')
label(55, 407, 'EUD MAINLINE', 16, EUD, 'Arial Bold.ttf')
label(55, 615, 'PATCH PORT AND SEQUEL', 16, BRANCH, 'Arial Bold.ttf')

connector([(375, 254), (422, 254)], CLASSIC)
connector([(582, 335), (582, 395)], EUD)
connector([(742, 469), (792, 469)], EUD)
connector([(1112, 469), (1162, 469)], EUD)
connector([(952, 541), (952, 610)], BRANCH)
connector([(1322, 541), (1322, 610)], BRANCH, dashed=True)

card(55, 175, 'Original Fútbol',
     ['638t5DRy   Jul 2006   ·   9 uploads',
      '3f5dj2kz     Jul 2006   ·   1 upload',
      '9Dzkp376   Jun 2007  ·   1 upload'],
     ['Shuttle-pass ruleset',
      'July copies differ in credit and terrain'], CLASSIC, '#fcfdf8', height=160)
card(422, 175, 'Fútbol 1.1',
     ['s39rYzxH   Jun 2007  ·   11 uploads',
      'byt9cV66    Jun 2010  ·   12 uploads'],
     ['Most circulated ruleset',
      'Same triggers in both copies'], CLASSIC, '#e0efe3', height=160)

card(422, 395, 'Fútbol 1.2 beta',
     ['prB4q38V   Apr 2008  ·   2 uploads'],
     ['Selection-based passes',
      'Players and keepers reach 9,999 HP'], EUD, '#f8fbff')
card(792, 395, 'Fútbol EUD 1.0',
     ['9rp2q9bt    May 2008  ·   8 uploads'],
     ['StarCraft patch 1.15.2',
      'First to 15 replaces the 5-minute option'], EUD, '#f8fbff')
card(1162, 395, 'Fútbol EUD 1.16.1',
     ['Hsrtb36z    May 2009  ·   12 uploads'],
     ['Strongest EUD release',
      'Randomized Shot Aimer handoff'], EUD, '#e2edf6')

card(792, 610, 'Fútbol EUD 1.16',
     ['2RB54qct   Nov 2012  ·   5 uploads'],
     ['Alternate patch port',
      'Adds five keeper-pass paths'], BRANCH, '#fffcf7')
card(1162, 610, 'Fútbol v2 1.16.1 beta',
     ['HkjqjBGT   Jun 2019   ·   2 uploads'],
     ['Right-click passing and curve shots',
      'Set pieces, halves, and shootouts'], BRANCH, '#fffcf7')

connector([(55, 673), (96, 673)], EUD, arrow=False)
label(110, 662, 'Close scenario relationship', 17, MUTED)
connector([(55, 709), (96, 709)], BRANCH, dashed=True, arrow=False)
label(110, 698, 'Sequel with uncertain immediate ancestry', 17, MUTED)
label(55, 781, 'Dates show first seen in SCMSCX’s timestamp heuristic. Uploads are deduplicated per exact map ID.', 16, MUTED)
image.save(OUTPUT, optimize=True)
