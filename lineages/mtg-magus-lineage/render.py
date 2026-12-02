"""Render the inferred MTG Magus build relationships as a standalone PNG."""
from functools import cache
import json
import math
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path.home() / 'LLM/battery_pack/mtg-magus-lineage'
EVIDENCE = json.loads((ROOT / 'evidence.json').read_text())
FONTS = Path('/System/Library/Fonts/Supplemental')
SCALE = 2
WIDTH, HEIGHT = 1930, 1042
BG, INK, BODY = '#F7F5F0', '#1C2524', '#465753'
MAIN, SIDE, RULES, ARENA = '#176653', '#597269', '#735583', '#8C4D30'
W, H = 212, 103
image = Image.new('RGB', (WIDTH * SCALE, HEIGHT * SCALE), BG)
draw = ImageDraw.Draw(image)

# (column, row, title, map identifiers, short gameplay description)
nodes = {
    '75': (0, 2, '7.5', ['H2x4HsHk'], 'Five spells advertised'),
    '75G': (1, 2, '7.5G', ['gBjT2thj'], 'Jungle port'),
    '75s': (2, 1, '7.5s', ['y226VHHG'], 'sh0e anti-cheat'),
    '75v': (3, 1, '7.5v', ['3HVrxTRG'], 'Sacrifice and Wrath edits'),
    '75Han': (2, 0, '7.5G [Han]', ['f3jj4rdd'], 'Korean localization'),
    '83': (2, 2, '8.3', ['R92qxHTR'], 'Six Archangels per cast'),
    '85b': (3, 2, '8.5b', ['BkTRcbT5'], '20 bats per Plague cast'),
    '85s': (4, 1, '8.5s', ['kqkgR4fG'], 'Cheaper Lava Storm'),
    '88': (4, 2, '8.8', ['5z2D8V3h'], 'New Relentless Assault'),
    '91': (5, 2, '9.1', ['dG7VtThk'], 'Double Black Knights'),
    '92b': (6, 2, '9.2 Beta', ['ftT93BDt'], 'Plague and Rivalry rework'),
    '92c': (7, 2, '9.2c', ['9csrB47s'], 'Urza energy controls'),
    '85y': (4, 3, '8.5y', ['Hy2bfk74'], 'Shared spell casting'),
    '85y2': (5, 3, '8.5y variant', ['cY9dD42r'], '124-unit Assault'),
    '86': (6, 3, '8.5y / 8.6', ['G7fxxDrp', 'HB2jcb7R'], 'Same stored triggers'),
    '90R': (6, 4, '9.0R', ['t844pp43'], 'Related balance branch'),
    '94': (7, 4, '9.4', ['TGp6qYGt'], '32 Fallen Angels per cast'),
    '32': (1, 4, 'Arena 3.2', ['VjTG3DDr'], 'Six-color redesign'),
    '36': (2, 4, 'Arena 3.6F', ['bD83fxtG'], 'Lava Storm roster change'),
    '40': (3, 4, 'Arena 4.0F', ['yxq5BBjh'], 'Cost and wave rebalance'),
    '52': (4, 4, 'Arena V3E 5.2F', ['cz8rgGYB'], 'Brute Force and Pestilence'),
}
top = [144, 278, 437, 612, 795]

def point(x, y):
    return round(x*SCALE), round(y*SCALE)

@cache
def font(size, bold=False):
    return ImageFont.truetype(str(FONTS / ('Arial Bold.ttf' if bold else 'Arial.ttf')), size*SCALE)

def label(x, y, value, size, color=INK, bold=False):
    draw.text(point(x,y), value, font=font(size,bold), fill=color, anchor='lt')

def box(x, y, w, h, fill, stroke=None, radius=12):
    draw.rounded_rectangle((*point(x,y),*point(x+w,y+h)), radius=radius*SCALE,
                           fill=fill, outline=stroke, width=2*SCALE)

def position(key):
    column, row, *_ = nodes[key]
    return 38 + 235*column, top[row]

def anchor(key, edge):
    x,y = position(key)
    return {'l':(x,y+H/2),'r':(x+W,y+H/2),'t':(x+W/2,y),'b':(x+W/2,y+H)}[edge]

def connector(points, color, inferred=False):
    for a,b in zip(points, points[1:]):
        length = math.dist(a,b)
        if not length:
            continue
        if inferred:
            for offset in range(0, int(length), 13):
                start = tuple(x+(y-x)*offset/length for x,y in zip(a,b))
                stop = tuple(x+(y-x)*min(offset+7,length)/length for x,y in zip(a,b))
                draw.line([point(*start),point(*stop)], fill=color, width=3*SCALE)
        else:
            draw.line([point(*a),point(*b)], fill=color, width=3*SCALE)
    a,b = points[-2:]
    angle = math.atan2(b[1]-a[1],b[0]-a[0])
    tip = (b[0]+2*math.cos(angle),b[1]+2*math.sin(angle))
    wings = [(b[0]-9*math.cos(angle+d),b[1]-9*math.sin(angle+d)) for d in (-.63,.63)]
    draw.polygon([point(*tip),*(point(*wing) for wing in wings)], fill=color)

def across(a, b, color, inferred=False):
    connector([anchor(a,'r'),anchor(b,'l')],color,inferred)

def step(a, b, via, color, inferred=False, upward=False):
    start=anchor(a,'t' if upward else 'b')
    end=anchor(b,'b' if upward else 't')
    connector([start,(start[0],via),(end[0],via),end],color,inferred)

label(38,29,'MTG Magus version phylogeny',48,bold=True)
label(40,88,'22 archived maps  •  Gameplay relationships reconstructed from scenario files',23,BODY)
label(39,408,'MAGUS EDITION V2 MAINLINE',18,MAIN,True)
label(1106,581,'SHARED-SPELL BRANCH',17,RULES,True)
label(274,704,'MAGUS ARENA V3 / V3E',17,ARENA,True)
label(1572,765,'9.0R / 9.4 BALANCE BRANCH',17,RULES,True)

for a,b,dashed in [
    ('75','75G',True),('75G','83',True),('83','85b',False),('85b','88',True),
    ('88','91',True),('91','92b',False),('92b','92c',False),
]:
    across(a,b,MAIN,dashed)

step('75G','75s',406,SIDE,upward=True)
across('75s','75v',SIDE)
a,b=anchor('75G','t'),anchor('75Han','l')
connector([a,(a[0],b[1]),b],SIDE)
step('85b','85s',396,SIDE,upward=True)
step('85b','85y',557,RULES)
across('85y','85y2',RULES,True)
across('85y2','86',RULES)
a,b=anchor('86','b'),anchor('90R','t')
connector([a,b],RULES,True)
across('90R','94',RULES)
step('75','32',734,ARENA,True)
for a,b in [('32','36'),('36','40'),('40','52')]:
    across(a,b,ARENA,b=='52')

for key,(_,row,title,ids,note) in nodes.items():
    x,y=position(key)
    if row==2:
        color,fill=MAIN,'#E5F0E8'
    elif key in {'32','36','40','52'}:
        color,fill=ARENA,'#F4E9E0'
    elif row>=3:
        color,fill=RULES,'#F1EAF4'
    else:
        color,fill=SIDE,'#ECF0EB'
    featured=key in {'75s','83'}
    if featured:
        fill='#145B49' if key=='83' else '#475F54'
        color=fill
    text_color='white' if featured else INK
    detail_color='#E8F5EE' if featured else BODY
    box(x,y,W,H,fill,color)
    label(x+12,y+9,title,23,text_color,True)
    for index,map_id in enumerate(ids):
        version=EVIDENCE[map_id]
        if len(ids) == 1:
            label(x+12,y+41,f"{version['first_seen']}  ·  {version['uploads']} uploads",16,detail_color)
            label(x+12,y+63,map_id,14,detail_color)
        else:
            label(x+12,y+39+20*index,f"{map_id}  ·  {version['uploads']} uploads",15,detail_color)
    label(x+12,y+82,note,14,detail_color)

label(41,933,'Solid arrows show close continuity. Dashed arrows show likely connections with an unresolved intermediate or direction.',18,BODY)
label(41,964,'Dates and deduplicated upload counts refer to exact SCMSCX IDs. Both 8.5y / 8.6 files were first seen Apr 2009.',18,BODY)
label(41,995,'8.3 leads the mainline sample with 41 uploads. The sh0e 7.5s edit leads the full sample with 51.',18,MAIN,True)
image.save(ROOT / 'mtg-magus-phylogeny.png', optimize=True)
