"""Extract active Magus trigger programs, unit settings and lineage evidence."""
from collections import Counter
from datetime import datetime
from itertools import combinations
from pathlib import Path
import json
import struct
import sys
from zoneinfo import ZoneInfo

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'skills/starcraft-map-analyzer/scripts'))
from analyze_map import MapReader, analyze_chk, clean_text

ROOT = Path.home() / 'LLM/battery_pack/mtg-magus-lineage'
DATA = ROOT / 'data'
PRESENTATION = {7, 8, 9, 10, 12, 17, 18, 19, 20, 21, 28, 29, 30, 31,
                32, 33, 34, 35, 36, 37, 40, 41, 47}
# Used operands, adapted from the project's cat-mouse-cpu-lineage normalizer.
CONDITION_FIELDS = {
    1:'nq', 2:'pnuq', 3:'lpnuq', 4:'pnqr', 5:'pnuq', 6:'u',
    7:'lu', 8:'u', 9:'r', 10:'r', 11:'qr', 12:'nq', 13:'', 14:'pnq',
    15:'pnuq', 16:'u', 17:'lu', 18:'u', 19:'r', 20:'r', 21:'pnqr', 22:'', 23:'',
}
ACTION_FIELDS = {
    1:'', 2:'', 3:'', 4:'t', 5:'', 6:'', 11:'lpmuv', 13:'mv', 14:'tv', 15:'m',
    16:'lm', 22:'pu', 23:'lpuv', 24:'pu', 25:'lpuv', 26:'pmuv', 27:'pmuv',
    38:'lpmu', 39:'lpmuv', 42:'lpuv', 43:'lpuv', 44:'lpuv', 45:'pmuv',
    46:'lpmuv', 48:'lpmuv', 49:'lpmuv', 50:'lpmuv', 51:'lpmuv', 52:'lpmv',
    53:'lpmuv', 54:'', 55:'', 56:'', 57:'pu', 58:'', 59:'',
}

def chunk(reader, name):
    return reader.sections[name][-1][1] if reader.sections[name] else b''

def condition(raw):
    l, p, n, u, q, kind, r, flags, mask = struct.unpack('<IIIHBBBBH', bytes.fromhex(raw))
    return kind, dict(l=l,p=p,n=n,u=u,q=q,r=r), mask

def action(raw):
    l, s, w, t, p, m, u, kind, v, flags, _, mask = struct.unpack('<IIIIIIHBBBBH', bytes.fromhex(raw))
    return kind, dict(l=l,s=s,w=w,t=t,p=p,m=m,u=u,v=v), mask

def read(path):
    data = path.read_bytes()
    reader = MapReader(data, encoding='cp949' if path.stem == 'f3jj4rdd' else 'auto')
    info = json.loads(path.with_suffix('.map_info.json').read_text())
    times = json.loads(path.with_suffix('.timestamps.json').read_text())
    tz = ZoneInfo('America/New_York')
    timestamps = [t for t in times if t >= datetime(1998,1,1,tzinfo=tz).timestamp()]
    timestamp = min(timestamps)
    terrain_bytes = bytearray()
    for _, block in reader.sections[b'MTXM']:
        terrain_bytes[:len(block)] = block
    terrain = tuple(x[0] for x in struct.iter_unpack('<H', terrain_bytes))
    placed = Counter((u[1],u[2],u[3],u[7]) for u in struct.iter_unpack('<I6H4BIHHII',chunk(reader,b'UNIT')))
    stats, weapons, names = {}, [], {}
    for name, size in [(b'UNIx',130)] if reader.sections[b'UNIx'] else [(b'UNIS',100)]:
        for _, section in reader.sections[name]:
            if len(section) != 3648 + size * 4:
                continue
            for unit in range(228):
                if section[unit]:
                    continue
                names[unit] = reader.string(struct.unpack_from('<H',section,3192+unit*2)[0])['text']
                stats[unit] = [
                    struct.unpack_from('<I',section,228+unit*4)[0]/256,
                    struct.unpack_from('<H',section,1140+unit*2)[0],
                    section[1596+unit],
                    *[struct.unpack_from('<H',section,offset+unit*2)[0] for offset in (1824,2280,2736)],
                ]
            weapons = list(zip(struct.unpack_from(f'<{size}H',section,3648),
                               struct.unpack_from(f'<{size}H',section,3648+size*2)))
    locations = [(*r[:4],reader.string(r[4])['text'],r[5])
                 for r in struct.iter_unpack('<IIIIHH',chunk(reader,b'MRGN'))]
    props = chunk(reader,b'UPRP')
    raw = Counter(record for _, block in reader.sections[b'TRIG'] for record in
                  (block[i:i+2400] for i in range(0,len(block)-2399,2400)))
    triggers, _ = reader.records(b'TRIG')
    signatures = Counter()
    summaries = []
    for record in triggers:
        if record['disabled']:
            continue
        conditions = [condition(c['raw_hex']) for c in record['conditions'] if not c['disabled']]
        actions = [action(a['raw_hex']) for a in record['actions'] if not a['disabled']]
        summaries.append(dict(record=record['record'],owners=record['owner_selectors'],
                              conditions=conditions,actions=[(k,d,mask,reader.string(d['s'])['text'] if k in {7,9,12,41,47} else '') for k,d,mask in actions]))
        aliases = {}
        def operands(kind, values, mask, fields, is_action):
            result = []
            for key in fields.get(kind, values):
                value = values[key]
                is_location = key == 'l' or (is_action and key == 'm' and kind in {38,39,46})
                if is_location and value:
                    value = -1 if value == 64 else aliases.setdefault(value,len(aliases)+1)
                if is_action and key == 'm' and kind == 11:
                    value = props[(value-1)*20:value*20].hex() if 1 <= value <= 64 else value
                result.append(value)
            return kind, tuple(result), mask
        cond = tuple(operands(k,d,m,CONDITION_FIELDS,False) for k,d,m in conditions)
        act = tuple(operands(k,d,m,ACTION_FIELDS,True) for k,d,m in actions if k not in PRESENTATION)
        if any(k not in {3,4} for k,_,_ in act):
            signature = (tuple(record['owner_selectors']), cond, act, record['flags'] & 4)
            signatures[signature] += 1
            summaries[-1]['signature'] = repr(signature)
    base = analyze_chk(data,source=path.name,encoding=reader.encoding)
    return dict(map_id=path.stem, scenario=clean_text(info['scenario']), description=info['scenario_description'],
                hash=info['meta']['chkhash'], first_seen=datetime.fromtimestamp(timestamp,tz).strftime('%b %Y'),
                timestamp=timestamp, uploads=len({t%3600 for t in timestamps}),
                strings=[reader.string(i)['text'] for i in range(1,struct.unpack_from('<H',reader.string_data)[0]+1)],
                locations=locations, stats=stats, weapons=weapons, names=names, triggers=summaries,
                dimensions=[info['properties'][k] for k in ('width','height','tileset')],
                warnings=base['warnings'], terrain=terrain, placed=placed, raw=raw, signatures=signatures)

def main():
    maps = [read(path) for path in sorted(DATA.glob('*.chk'))]
    results = {}
    for row in maps:
        map_id = row['map_id']
        data = {k:v for k,v in row.items() if k not in {'placed','raw','signatures','terrain'}}
        (DATA / f'{map_id}.decoded.json').write_text(json.dumps(data,ensure_ascii=False,indent=1))
        results[map_id] = dict(scenario=row['scenario'],first_seen=row['first_seen'],timestamp=row['timestamp'],
                               uploads=row['uploads'],hash=row['hash'],warnings=row['warnings'],
                               terrain_size=len(row['terrain']),raw_triggers=row['raw'].total(),
                               gameplay_triggers=row['signatures'].total(),neighbors={})
    for a,b in combinations(maps,2):
        similarity = dict(raw=(a['raw']&b['raw']).total(),gameplay=(a['signatures']&b['signatures']).total(),
                          terrain=sum(x==y for x,y in zip(a['terrain'],b['terrain']))/len(a['terrain']) if a['dimensions']==b['dimensions'] and len(a['terrain'])==len(b['terrain']) and a['terrain'] else None,
                          placements=(a['placed']&b['placed']).total(), changed_units=sum(a['stats'].get(i)!=b['stats'].get(i) for i in a['stats'].keys()|b['stats'].keys()))
        results[a['map_id']]['neighbors'][b['map_id']] = similarity
        results[b['map_id']]['neighbors'][a['map_id']] = similarity
    (ROOT/'evidence.json').write_text(json.dumps(results,indent=2))

if __name__ == '__main__':
    main()
