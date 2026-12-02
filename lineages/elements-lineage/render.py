"""Draw the evidence-based Elements candidate phylogeny."""
from functools import cache
import json
from math import atan2, cos, dist, sin
from pathlib import Path
import sys

from PIL import Image, ImageDraw, ImageFont

WIDTH, HEIGHT, SCALE = 1510, 1228, 2
PAPER, INK, MUTED, RULE = '#eef0eb', '#192b2b', '#435655', '#c6cfca'
WHITE, GREEN, BLUE, GOLD = '#fcfdfa', '#24624e', '#285d76', '#86522c'
FONT_DIR = Path('/System/Library/Fonts/Supplemental')

evidence_path, image_path = map(Path, sys.argv[1:])
maps = json.loads(evidence_path.read_text())
image = Image.new('RGB', (WIDTH*SCALE, HEIGHT*SCALE), PAPER)
draw = ImageDraw.Draw(image)
shown = set()


@cache
def font(size, face='Arial.ttf'):
    return ImageFont.truetype(str(FONT_DIR / face), size*SCALE)


def scale(values):
    return tuple(round(value*SCALE) for value in values)


def text(x, y, value, size, color=INK, face='Arial.ttf'):
    draw.text(scale((x, y)), value, fill=color, font=font(size, face), anchor='lt')


def box(x, y, width, height, fill, outline=RULE, radius=12):
    draw.rounded_rectangle(scale((x, y, x+width, y+height)), radius=radius*SCALE,
                           fill=fill, outline=outline, width=SCALE)


def line(points, color, dashed=False, arrow=False):
    for a, b in zip(points, points[1:]):
        length = dist(a, b)
        if dashed:
            for start in range(0, round(length), 11):
                segment = [scale(x + (y-x)*offset/length for x, y in zip(a, b))
                           for offset in (start, min(start+6, length))]
                draw.line(segment, fill=color, width=2*SCALE)
        else:
            draw.line([scale(a), scale(b)], fill=color, width=2*SCALE, joint='curve')
    if arrow:
        a, b = points[-2:]
        theta = atan2(b[1]-a[1], b[0]-a[0])
        wings = [scale((b[0]-9*cos(theta+tilt), b[1]-9*sin(theta+tilt))) for tilt in (-0.6, 0.6)]
        draw.polygon([scale(b), *wings], fill=color)


def card(x, y, map_id, title, width=230, color=GREEN, title_size=18):
    assert map_id not in shown, map_id
    shown.add(map_id)
    box(x, y, width, 74, WHITE, color, 8)
    assert font(title_size, 'Arial Bold.ttf').getlength(title) <= (width-24)*SCALE, title
    row = maps[map_id]
    text(x+12, y+9, title, title_size, INK, 'Arial Bold.ttf')
    metadata = f"{row['date']}  ·  {row['uploads']} uploads"
    metadata_size = 12 if width < 180 else 14
    if width < 180:
        metadata = metadata.replace(" uploads", "")
    assert font(metadata_size, 'Arial Bold.ttf').getlength(metadata) <= (width-24)*SCALE, metadata
    text(x+12, y+33, metadata, metadata_size, color, 'Arial Bold.ttf')
    text(x+12, y+53, map_id, 13, MUTED)


def section(x, y, width, height, title, subtitle, color=BLUE):
    box(x, y, width, height, '#f7f9f5')
    text(x+22, y+15, title, 24, color, 'Arial Bold.ttf')
    text(x+22, y+47, subtitle, 15, MUTED)


def shared(a, b):
    return maps[a]['neighbors'][b]['shared']


def tiles(a, b):
    return f"{maps[a]['neighbors'][b]['terrain']:.0%}"


text(41, 26, 'STARCRAFT  /  USE MAP SETTINGS', 15, GREEN, 'Arial Bold.ttf')
text(40, 54, 'Elements version phylogeny', 53, INK, 'Georgia Bold.ttf')
text(42, 122, '25 SCMSCX candidates compared by terrain, trigger logic and in-map credits', 21, MUTED)
text(1234, 33, 'ARCHIVE FIRST SEEN', 14, GREEN, 'Arial Bold.ttf')
text(1233, 56, '1998–2007', 32, INK, 'Georgia Bold.ttf')

section(40, 165, 1430, 351, 'Alidos’s Elements RPG',
        f"The original and LW-GOLD share {tiles('hYb3qG7f', 'h6fggdVp')} of terrain tiles and {shared('hYb3qG7f', 'h6fggdVp')} gameplay trigger signatures.", GREEN)
cols = [64, 351, 638, 925, 1212]
for x in (cols[1], cols[3]):
    line([(x+230, 442), (x+287, 442)], GREEN)
for x in cols[1:3]:
    line([(x+230, 296), (x+287, 296)], GREEN)
line([(294, 369), (322, 369), (322, 296), (351, 296)], GREEN)
line([(294, 369), (322, 369), (322, 442), (351, 442)], GREEN)
line([(1155, 415), (1182, 415), (1182, 342), (1212, 342)], GREEN)
card(cols[0], 332, 'hYb3qG7f', 'Elements RPG v1.3')
text(351, 236, 'LW4 AND KHADGAR1 v6.0', 13, GREEN, 'Arial Bold.ttf')
card(cols[1], 259, '9VDd7yst', 'Elements RPG LW4')
card(cols[2], 259, '4byp7z39', 'Elements RPG v6.0')
card(cols[3], 259, 'BVdVb24r', 'Elements RPG v6.0')
text(1213, 245, 'v6.0 editions share all', 15, MUTED)
text(1213, 264, '182 gameplay signatures.', 15, MUTED)
text(1213, 283, 'Unit and tech data differ.', 15, MUTED)
text(351, 382, 'LW-GOLD AND LUNAWOLF EDITS', 13, GREEN, 'Arial Bold.ttf')
card(cols[1], 405, 'h6fggdVp', 'LW-GOLD')
card(cols[2], 405, 's294k9hg', 'LW-GOLD SUX')
card(cols[3], 405, 'Gz7f27rD', 'LW-Final')
card(cols[4], 405, 'TR23djbc', 'LW-Final')
card(cols[4], 305, 'ydBbdb5H', 'LW-ModFinal')
# The earliest LW-Final also matches the unedited Gold build directly.
line([(465, 479), (465, 493), (1040, 493), (1040, 479)], GREEN)
text(610, 497, 'LW-GOLD and the Dec 2000 LW-Final share 191 signatures', 12, MUTED)

section(40, 536, 702, 173, 'Elements VI · Nuclear Winter',
        'Shares 95% terrain and 179 gameplay signatures. The briefing credits Alidos’s idea.')
line([(363, 656), (413, 656)], BLUE, arrow=True)
card(62, 619, 'kz7G75dh', 'Nuclear Winter v1.13', 301, BLUE)
card(413, 619, 'ggG8RVfG', 'Nuclear Winter fix', 305, BLUE)

section(768, 536, 702, 173, 'Kamikaze’s Elements Defence',
        'Anti-Air editions share 173 gameplay signatures. Sunken shares 82% of terrain.')
line([(986, 656), (1008, 656)], BLUE, arrow=True)
line([(1213, 656), (1235, 656)], BLUE)
card(790, 619, 'ytbH9dVb', 'Anti-Air Defence', 196, BLUE)
card(1008, 619, 'T7Tx6BH5', 'Anti-Air Final', 205, BLUE)
card(1235, 619, 'B6Tg9TdG', 'Sunken Defence', 211, BLUE)

section(40, 727, 702, 173, 'Krystal Elements RPG',
        'UnholySpecies’s editions share 81% terrain and 201 gameplay signatures.')
line([(363, 846), (413, 846)], BLUE)
card(62, 809, '6crHb6z9', 'Krystal Elements v2', 301, BLUE)
card(413, 809, 'xsBVHf22', 'Krystal Elements v5', 305, BLUE)

section(768, 727, 702, 173, 'Named sequels',
        '2001’s intro names 2000. Both Dark Elements maps credit BlackRecluse.', GOLD)
line([(930, 846), (955, 846)], GOLD, dashed=True, arrow=True)
line([(1287, 846), (1301, 846)], GOLD, dashed=True, arrow=True)
card(790, 809, 'cRqjxs9V', 'Elements 2000', 140, GOLD, 16)
card(955, 809, '5qbdHV2g', 'Elements 2001', 140, GOLD, 16)
card(1120, 809, 'r9kzV2Y4', 'Dark Elements Final', 167, GOLD, 14)
card(1301, 809, 'cjfsj3s3', 'Dark Elements II', 145, GOLD, 15)

section(40, 918, 1430, 173, 'Other candidates',
        'No close scenario match among these candidates. Desert Storm and Flux also feature the Overmind.', MUTED)
other = [('V7hfhj86', 'Matrix Elements'), ('TYhppf4D', 'Elements: Desert Storm'),
         ('GdH6R4V4', 'Elements Flux'), ('BYz8qT73', 'Collective of the 4 Elements'),
         ('bkthyzcs', 'The Tag Elements')]
for index, (map_id, title) in enumerate(other):
    card(62 + index*279, 1000, map_id, title, 268, MUTED)

line([(42, 1126), (86, 1126)], GREEN)
text(95, 1117, 'Shared scenario content', 15, MUTED)
line([(316, 1126), (360, 1126)], GOLD, dashed=True, arrow=True)
text(369, 1117, 'Sequel evidence from the map text', 15, MUTED)
line([(665, 1126), (709, 1126)], BLUE, arrow=True)
text(718, 1117, 'Revision identified in map text', 15, MUTED)
text(42, 1153, 'Dates use SCMSCX’s first-seen timestamp heuristic. Numbers beside dates are timestamp-deduplicated upload counts for each map ID.', 15, MUTED)
text(42, 1179, 'Solid links show content similarity. Positions group related editions. Exact parent builds and original release dates remain uncertain.', 15, MUTED)

assert shown == maps.keys(), (maps.keys() - shown, shown - maps.keys())
image.save(image_path, optimize=True)
