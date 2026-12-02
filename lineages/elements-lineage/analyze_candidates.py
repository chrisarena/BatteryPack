"""Compare archived Elements candidates using terrain and gameplay triggers."""
from collections import Counter
from datetime import datetime
from itertools import combinations
import json
from pathlib import Path
import struct
import sys
from zoneinfo import ZoneInfo

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'mtg-magus-lineage'))
from compare import MapReader, ACTION_FIELDS, CONDITION_FIELDS, PRESENTATION, action, condition, chunk, clean_text

TZ = ZoneInfo('America/New_York')
CUTOFF = datetime(1998, 1, 1, tzinfo=TZ).timestamp()


def read(data, map_id, candidate):
    path = data / f'{map_id}.chk'
    info = json.loads((data / f'{map_id}.map_info.json').read_text())
    reader = MapReader(path.read_bytes())
    timestamps = json.loads((data / f'{map_id}.timestamps.json').read_text())
    timestamps = [t for t in timestamps if t >= CUTOFF]
    props = chunk(reader, b'UPRP')
    signatures = Counter()
    for record in reader.records(b'TRIG')[0]:
        if record['disabled']:
            continue
        locations = {}

        def normalize(parsed, fields, is_action):
            kind, operands, mask = parsed
            result = []
            for key in fields.get(kind, operands):
                value = operands[key]
                is_location = key == 'l' or (is_action and key == 'm' and kind in {38, 39, 46})
                if is_location and value:
                    value = -1 if value == 64 else locations.setdefault(value, len(locations) + 1)
                if is_action and key == 'm' and kind == 11 and 1 <= value <= 64:
                    value = props[(value - 1) * 20:value * 20].hex()
                result.append(value)
            return kind, tuple(result), mask

        conditions = tuple(normalize(condition(c['raw_hex']), CONDITION_FIELDS, False)
                           for c in record['conditions'] if not c['disabled'])
        actions = tuple(normalize(action(a['raw_hex']), ACTION_FIELDS, True)
                        for a in record['actions'] if not a['disabled'] and a['type'] not in PRESENTATION)
        if any(kind not in {3, 4} for kind, _, _ in actions):
            signatures[(tuple(record['owner_selectors']), conditions, actions, record['flags'] & 4)] += 1
    terrain = bytearray()
    for _, part in reader.sections[b'MTXM']:
        terrain[:len(part)] = part
    tiles = tuple(tile for tile, in struct.iter_unpack('<H', terrain[:len(terrain) // 2 * 2]))
    units = chunk(reader, b'UNIT')
    placements = Counter((x, y, kind, owner)
                         for _, x, y, kind, _, _, _, owner, *_ in struct.iter_unpack('<I6H4BIHHII', units[:len(units) // 36 * 36]))
    raw = Counter(block[p:p + 2400] for _, block in reader.sections[b'TRIG']
                  for p in range(0, len(block) - 2399, 2400))
    dimensions = tuple(info['properties'][key] for key in ('width', 'height', 'tileset'))
    meta = dict(candidate, title=clean_text(info['scenario']),
                description=clean_text(info['scenario_description']), dimensions=dimensions,
                hash=info['meta']['chkhash'], trigger_count=signatures.total(),
                timestamp=min(timestamps, default=None), neighbors={})
    if timestamps:
        meta.update(date=datetime.fromtimestamp(min(timestamps), TZ).strftime('%b %Y'),
                    uploads=len({t % 3600 for t in timestamps}))
    return meta, tiles, placements, signatures, raw


def compare(data):
    candidates = json.loads((data / 'candidates.json').read_text())
    maps = {map_id: read(data, map_id, row) for map_id, row in candidates.items()}
    for left, right in combinations(maps, 2):
        a, tiles_a, placements_a, triggers_a, raw_a = maps[left]
        b, tiles_b, placements_b, triggers_b, raw_b = maps[right]
        common = (triggers_a & triggers_b).total()
        comparable = a['dimensions'] == b['dimensions'] and len(tiles_a) == len(tiles_b) and tiles_a
        similarity = dict(shared=common, exact=(raw_a & raw_b).total(),
                          trigger_overlap=common / (triggers_a | triggers_b).total() if triggers_a or triggers_b else None,
                          terrain=sum(x == y for x, y in zip(tiles_a, tiles_b)) / len(tiles_a) if comparable else None,
                          placements=(placements_a & placements_b).total())
        a['neighbors'][right] = b['neighbors'][left] = similarity
    return {map_id: result[0] for map_id, result in maps.items()}


if __name__ == '__main__':
    source, output = map(Path, sys.argv[1:])
    output.write_text(json.dumps(compare(source), indent=2))
